"""Score ColorPredictor variants on a hand-labelled folder (production-style images).

    python color_work/eval_folder_gt.py [--gt color_eval/stylist_wardrobe_gt.json] [--variants v3_multi,v3_flip,...]
→ prints accuracy / mean P(acceptable) / misses per variant; color_work/results/folder_gt_eval.json
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, ".")
from magic_eye.color_predictor import ColorPredictor  # noqa: E402

VARIANTS = {
    # name: (checkpoint, tta, whiten_bg, whiten_mode)
    "v3_multi_replace": ("checkpoints/color/best.pt", "multi", True, "replace"),   # production default
    "v3_multi_nowhiten": ("checkpoints/color/best.pt", "multi", False, "replace"),
    "v3_multi_gain": ("checkpoints/color/best.pt", "multi", True, "gain"),
    "v3_flip_replace": ("checkpoints/color/best.pt", "flip", True, "replace"),
    "v3_none_replace": ("checkpoints/color/best.pt", "none", True, "replace"),
    "v3_flip_nowhiten": ("checkpoints/color/best.pt", "flip", False, "replace"),
    "v3_flip_gain": ("checkpoints/color/best.pt", "flip", True, "gain"),
    "v2_flip_replace": ("checkpoints/color_v2/best.pt", "flip", True, "replace"),
    "v2_multi_replace": ("checkpoints/color_v2/best.pt", "multi", True, "replace"),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", default="color_eval/stylist_wardrobe_gt.json")
    ap.add_argument("--variants", default=",".join(VARIANTS))
    args = ap.parse_args()
    gt = json.loads(Path(args.gt).read_text(encoding="utf-8"))
    paths = [str(Path(gt["folder"]) / it["file"]) for it in gt["items"]]
    res = {}
    cache = {}
    for name in args.variants.split(","):
        ck, tta, wb, wm = VARIANTS[name]
        if ck not in cache:
            cache.clear()
            cache[ck] = ColorPredictor(ck, tta=tta)
        pred = cache[ck]
        pred.tta, pred.whiten_bg, pred.whiten_mode = tta, wb, wm
        pr = pred.predict_proba(paths, batch_size=8)
        ok, pa, miss = 0, 0.0, []
        for it, d in zip(gt["items"], pr["dominant"]):
            top = pred.colors[int(d.argmax())]
            hit = top in it["accept"]
            ok += hit
            pa += float(sum(d[pred.colors.index(c)] for c in it["accept"]))
            if not hit:
                miss.append((it["n"], it["accept"][0], top, round(float(d.max()) * 100, 1)))
        n = len(gt["items"])
        res[name] = {"acc": round(ok / n, 4), "mean_accept_prob": round(pa / n, 4), "misses": miss}
        print(f"{name:20s} {ok}/{n} = {ok / n:.3f}  meanP={pa / n:.3f}  misses={miss}", flush=True)
    Path("color_work/results/folder_gt_eval.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
