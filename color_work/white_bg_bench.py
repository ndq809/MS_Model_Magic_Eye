"""Benchmark for the production domain: garment on a flat white / off-white background.

Production images look like color_eval/bear_tank.png — a clean product-style image
on a perfectly flat near-white background (241,241,240), not the pure 255 of the
SSENSE studio shots the model was trained on.

    python color_work/white_bg_bench.py --checkpoint checkpoints/color/best.pt [--limit 4000] [--tag v2]

Sets
  ssense/<bg>   random SSENSE test images, studio background (pure 255, border-connected)
                re-coloured to a flat colour: orig (255) | 241 (bear) | 232 (warmer, darker)
  rw/<bg>       the 46 hand-labelled wardrobe photos cut out with rembg (color_eval/nobg)
                composited on a flat background (255 | 241) + the bear image itself
Preprocessing
  raw           image as is
  whiten        flat background → 255 before the model (magic_eye.color_data.whiten_flat_background)
→ color_work/results/white_bg_<tag>.json
"""
import argparse
import json
import random
import sys
import time
from pathlib import Path

import numpy as np
import torch
from PIL import Image

sys.path.insert(0, ".")
from magic_eye.color_data import border_bright_background, whiten_flat_background  # noqa: E402
from magic_eye.color_model import build_color_net  # noqa: E402
from color_work.eval_lib import load_index, ssense_metrics  # noqa: E402

BG = {"orig": None, "241": (241, 241, 240), "232": (234, 232, 228)}


def recolor_studio_bg(img: Image.Image, color) -> Image.Image:
    if color is None:
        return img
    a = np.asarray(img).copy()
    m = border_bright_background(a, level=253)
    a[m] = color
    return Image.fromarray(a)


def on_flat(path, color) -> Image.Image:
    im = Image.open(path).convert("RGBA")
    canvas = Image.new("RGB", im.size, color)
    canvas.paste(im, mask=im.split()[3])
    return canvas


class DS(torch.utils.data.Dataset):
    def __init__(self, items, whiten):
        from torchvision import transforms as T
        self.items, self.whiten = items, whiten
        self.tf = T.Compose([T.ToTensor(), T.Normalize([0.5] * 3, [0.5] * 3)])

    def __len__(self):
        return len(self.items)

    def __getitem__(self, i):
        kind, path, color = self.items[i]
        if kind == "ssense":
            img = Image.open(path).convert("RGB").resize((224, 224), Image.BICUBIC)
            img = recolor_studio_bg(img, color)
        elif kind == "cut":
            img = on_flat(path, color)
        else:
            img = Image.open(path).convert("RGB")
        if self.whiten:
            img = whiten_flat_background(img)
        img = img.resize((224, 224), Image.BICUBIC)
        return self.tf(img)


@torch.no_grad()
def probs(model, dev, items, whiten, workers=4):
    dl = torch.utils.data.DataLoader(DS(items, whiten), batch_size=64, num_workers=workers)
    out = []
    for x in dl:
        x = x.to(dev)
        p = model(x)["dominant"].softmax(-1) + model(x.flip(-1))["dominant"].softmax(-1)
        out.append((p / 2).cpu())
    return torch.cat(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checkpoint", default="checkpoints/color/best.pt")
    ap.add_argument("--limit", type=int, default=4000)
    ap.add_argument("--tag", default="current")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    dev = torch.device("cuda")
    ck = torch.load(args.checkpoint, map_location="cpu")
    model = build_color_net(ck["config"], pretrained=False)
    model.load_state_dict(ck["model_state_dict"])
    model.to(dev).eval()
    colors = list(ck["config"]["colors"])

    recs = load_index("test")
    random.Random(0).shuffle(recs)
    recs = recs[: args.limit]
    gt = json.loads(Path("color_eval/realworld_gt.json").read_text(encoding="utf-8"))["items"]

    res = {"checkpoint": args.checkpoint}
    t0 = time.time()
    for whiten in (False, True):
        pre = "whiten" if whiten else "raw"
        for bg, color in BG.items():
            items = [("ssense", r["path"], color) for r in recs]
            p = probs(model, dev, items, whiten, args.workers)
            m = ssense_metrics(p, recs)
            res[f"ssense/{bg}/{pre}"] = {k: m[k] for k in ("dom_acc", "merged_dom_acc", "macro_recall", "top_confusions")}
            print(f"ssense bg={bg:4s} {pre:6s} dom_acc={m['dom_acc']:.4f} macro={m['macro_recall']:.4f} "
                  f"{m['top_confusions'][:5]}", flush=True)
        for bg in ("255", "241"):
            color = (255, 255, 255) if bg == "255" else (241, 241, 240)
            items = []
            for g in gt:
                if "bear_tank" in g["path"]:
                    items.append(("raw", g["path"], None))
                else:
                    items.append(("cut", f"color_eval/nobg/{Path(g['path']).stem}.png", color))
            p = probs(model, dev, items, whiten, workers=0)
            ok, pa, rows = 0, [], []
            for g, pr in zip(gt, p):
                top = colors[int(pr.argmax())]
                hit = top in g["accept"]
                ok += hit
                pa.append(float(sum(pr[colors.index(c)] for c in g["accept"])))
                rows.append((Path(g["path"]).stem, top, round(float(pr.max()), 3), round(pa[-1], 3), bool(hit)))
            res[f"rw/{bg}/{pre}"] = {"acc": round(ok / len(gt), 4), "mean_p": round(float(np.mean(pa)), 4), "rows": rows}
            miss = [(r[0], r[1], r[2]) for r in rows if not r[4]]
            bear = [r for r in rows if r[0] == "bear_tank"][0]
            print(f"rw     bg={bg:4s} {pre:6s} acc={ok}/{len(gt)}={ok / len(gt):.3f} meanP={np.mean(pa):.3f} "
                  f"bear={bear[1]} {bear[2]} misses={miss}", flush=True)
    res["secs"] = round(time.time() - t0)
    out = Path(f"color_work/results/white_bg_{args.tag}.json")
    out.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("→", out, f"{res['secs']}s")


if __name__ == "__main__":
    main()
