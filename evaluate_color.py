"""
Evaluate ColorNet and tune its presence thresholds.

    python evaluate_color.py                       # tune on val, report test + real-world
    python evaluate_color.py --skip-tune           # keep existing thresholds.json

1. val split  → per-colour presence thresholds (extra colours after the dominant
                one) → checkpoints/color/thresholds.json
2. test split → dominant accuracy, macro recall, colour-set precision/recall/F1
3. real-world photos (color_eval/realworld_gt.json, hand-labelled):
   white_bg = production-like (cut-outs on a flat (241,241,240) background + the bear image),
   then the original phone photos with every background mode: never / always (rembg) / auto / ensemble
Results → color_work/results/final_eval.json
"""

import argparse
import json
import sys
import time
from collections import Counter
from pathlib import Path

import torch
from PIL import Image

sys.path.insert(0, ".")
sys.path.insert(0, "color_work")

from magic_eye.color_predictor import ColorPredictor


def load_split(split, limit=0):
    """Records of one split; with *limit* a fixed random sample (the index is
    ordered by image id, so a prefix would be a biased subset)."""
    import random
    d = json.loads(Path("color_work/color_index.json").read_text(encoding="utf-8"))
    recs = [r for r in d["records"] if r["split"] == split]
    if limit and limit < len(recs):
        recs = random.Random(0).sample(recs, limit)
    return recs


def tune_thresholds(dom, pres, recs, colors, beta=0.7, min_pos=25):
    """Per colour: threshold maximising F-beta (beta<1 favours precision) of
    'colour c is one of the garment colours' among images whose dominant
    prediction is not c. Detail colours (secondary) are ignored."""
    c2i = {c: i for i, c in enumerate(colors)}
    top = dom.argmax(-1)
    out = {}
    grid = [x / 100 for x in range(20, 96, 2)]
    for c in colors:
        k = c2i[c]
        keep = [j for j, r in enumerate(recs) if top[j] != k and c not in r.get("secondary", [])]
        y = torch.tensor([1 if c in recs[j]["primary"] else 0 for j in keep], dtype=torch.bool)
        p = pres[keep, k]
        if y.sum() < min_pos:
            out[c] = 0.8
            continue
        best, best_t = -1, 0.5
        for t in grid:
            pred = p >= t
            tp = (pred & y).sum().item()
            fp = (pred & ~y).sum().item()
            fn = (~pred & y).sum().item()
            prec = tp / max(1, tp + fp)
            rec = tp / max(1, tp + fn)
            f = (1 + beta ** 2) * prec * rec / max(1e-9, beta ** 2 * prec + rec)
            if f > best:
                best, best_t = f, t
        out[c] = max(0.35, best_t)
    return out


def set_metrics(pred_lists, recs):
    tp = fp = fn = 0
    exact = 0
    for pl, r in zip(pred_lists, recs):
        P = {x["color"] for x in pl}
        G = set(r["primary"])
        ign = set(r.get("secondary", []))
        tp += len(P & G)
        fp += len(P - G - ign)
        fn += len(G - P)
        exact += P - ign == G
    prec = tp / max(1, tp + fp)
    rec = tp / max(1, tp + fn)
    return {"set_precision": round(prec, 4), "set_recall": round(rec, 4),
            "set_f1": round(2 * prec * rec / max(1e-9, prec + rec), 4),
            "set_exact": round(exact / len(recs), 4)}


def dominant_metrics(dom, recs, colors):
    top = dom.argmax(-1).tolist()
    ok = inprim = 0
    tot, hit = Counter(), Counter()
    conf = Counter()
    for t, r in zip(top, recs):
        g = r["primary"][0]
        pred = colors[t]
        tot[g] += 1
        if pred == g:
            ok += 1
            hit[g] += 1
        else:
            conf[(g, pred)] += 1
        inprim += pred in r["primary"]
    per = {c: round(hit[c] / tot[c], 3) for c in colors if tot[c]}
    return {"n": len(recs), "dom_acc": round(ok / len(recs), 4), "dom_in_primary": round(inprim / len(recs), 4),
            "macro_recall": round(sum(per.values()) / len(per), 4), "per_class_recall": per,
            "top_confusions": [f"{g}->{p}:{k}" for (g, p), k in conf.most_common(20)]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checkpoint", default="checkpoints/color/best.pt")
    ap.add_argument("--skip-tune", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--device", default=None)
    ap.add_argument("--out", default="color_work/results/final_eval.json")
    ap.add_argument("--skip-test", action="store_true", help="only the real-world photos")
    args = ap.parse_args()
    res = {"checkpoint": args.checkpoint}

    dev = torch.device(args.device) if args.device else None
    pred = ColorPredictor(args.checkpoint, bg_mode="never", device=dev)
    colors = pred.colors
    thr_path = Path(args.checkpoint).with_name("thresholds.json")

    if not args.skip_tune:
        val = load_split("val", args.limit)
        t = time.time()
        pv = pred.predict_proba([r["path"] for r in val], batch_size=64)
        print(f"val inference {time.time() - t:.0f}s")
        thr = tune_thresholds(pv["dominant"], pv["presence"], val, colors)
        thr_path.write_text(json.dumps({"presence": thr, "min_extra_confidence": 0.0,
                                        "_doc": "per-colour sigmoid thresholds for extra (non-dominant) colours, "
                                                "tuned on the val split by evaluate_color.py (F-beta 0.7)"},
                                       indent=1), encoding="utf-8")
        print("thresholds:", thr)
        pred = ColorPredictor(args.checkpoint, bg_mode="never", device=dev)
        res["val_dominant"] = dominant_metrics(pv["dominant"], val, colors)

    if not args.skip_test:
        test = load_split("test", args.limit)
        pt = pred.predict_proba([r["path"] for r in test], batch_size=64)
        res["test_dominant"] = dominant_metrics(pt["dominant"], test, colors)
        lists = [pred.decode(d, p) for d, p in zip(pt["dominant"], pt["presence"])]
        res["test_set"] = set_metrics(lists, test)
        print("TEST", {k: v for k, v in res["test_dominant"].items() if k not in ("per_class_recall", "top_confusions")},
              res["test_set"])

    gt = json.loads(Path("color_eval/realworld_gt.json").read_text(encoding="utf-8"))["items"]
    res["realworld"] = {}

    def score(name, items):
        pr = pred.predict_proba(items, batch_size=8)
        rows, ok, acc_prob = [], 0, 0.0
        for g, d, p in zip(gt, pr["dominant"], pr["presence"]):
            o = pred.decode(d, p)
            hit = o[0]["color"] in g["accept"]
            ok += hit
            # continuous, less noisy than hit/miss on 47 images:
            # probability mass the dominant head puts on acceptable colours
            ap_ = float(sum(d[colors.index(a)] for a in g["accept"]))
            acc_prob += ap_
            rows.append({"path": g["path"], "accept": g["accept"], "pred": o, "ok": hit,
                         "accept_prob": round(ap_, 3)})
        res["realworld"][name] = {"acc": round(ok / len(gt), 4),
                                  "mean_accept_prob": round(acc_prob / len(gt), 4), "rows": rows}
        print(f"REAL-WORLD {name}: {ok}/{len(gt)} = {ok / len(gt):.3f}  mean P(correct)={acc_prob / len(gt):.3f}  misses:",
              [(Path(r['path']).stem, r['accept'][0], r['pred'][0]['color']) for r in rows if not r["ok"]])

    # production-like first: garment on a flat off-white background (= color_eval/bear_tank.png);
    # the wardrobe photos are cut out (color_eval/nobg, rembg u2net) and put on (241,241,240)
    pred.bg_mode = "auto"
    white = []
    for g in gt:
        if "bear_tank" in g["path"]:
            white.append(Image.open(g["path"]).convert("RGB"))
        else:
            im = Image.open(f"color_eval/nobg/{Path(g['path']).stem}.png").convert("RGBA")
            canvas = Image.new("RGB", im.size, (241, 241, 240))
            canvas.paste(im, mask=im.split()[3])
            white.append(canvas)
    score("white_bg", white)
    # the original phone photos (bed sheet / floor) with every background mode
    for mode in ("never", "always", "auto", "ensemble"):
        pred.bg_mode = mode
        score(f"bg={mode}", [g["path"] for g in gt])

    Path("color_work/results").mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
