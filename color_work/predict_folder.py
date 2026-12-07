"""Run the production ColorPredictor on every image of a folder; JSON + numbered contact sheets.

    python color_work/predict_folder.py <folder> --name <tag> [--checkpoint checkpoints/color/best.pt]
→ color_work/results/folder_<tag>.json
  color_work/results/folder_<tag>_<page>.jpg   (48 images per sheet, numbered)
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, ".")
from magic_eye.color_data import flat_background, load_rgb, plain_background_mask  # noqa: E402
from magic_eye.color_predictor import ColorPredictor  # noqa: E402

EXT = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def bg_info(path):
    a = np.asarray(load_rgb(path))
    bg, _ = flat_background(a)
    if bg is not None:
        return f"flat {tuple(int(x) for x in bg)}"
    small = np.asarray(Image.fromarray(a).resize((224, 224), Image.BILINEAR))
    return "plain" if plain_background_mask(small) is not None else "busy → +rembg"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--name", required=True)
    ap.add_argument("--checkpoint", default="checkpoints/color/best.pt")
    ap.add_argument("--per-sheet", type=int, default=48)
    args = ap.parse_args()
    paths = sorted(str(p) for p in Path(args.folder).iterdir() if p.suffix.lower() in EXT)
    pred = ColorPredictor(args.checkpoint)
    t0 = time.time()
    pr = pred.predict_proba(paths, batch_size=8)
    secs = time.time() - t0
    rows = []
    for i, (p, d, q) in enumerate(zip(paths, pr["dominant"], pr["presence"])):
        top3 = d.argsort(descending=True)[:3].tolist()
        rows.append({"n": i + 1, "path": p, "colors": pred.decode(d, q), "bg": bg_info(p),
                     "dominant_top3": [(pred.colors[k], round(float(d[k]) * 100, 1)) for k in top3]})
    out = Path(f"color_work/results/folder_{args.name}.json")
    out.write_text(json.dumps({"folder": args.folder, "checkpoint": args.checkpoint, "secs": round(secs),
                               "items": rows}, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{len(paths)} images, {secs:.0f}s → {out}")

    W, cols, H = 200, 8, 34
    for page in range(0, len(rows), args.per_sheet):
        chunk = rows[page:page + args.per_sheet]
        nr = (len(chunk) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * W, nr * (W + H)), (255, 255, 255))
        dr = ImageDraw.Draw(sheet)
        for j, r in enumerate(chunk):
            im = load_rgb(r["path"])
            im.thumbnail((W - 4, W - 4))
            x, y = (j % cols) * W, (j // cols) * (W + H)
            sheet.paste(im, (x + (W - im.width) // 2, y + (W - im.height) // 2))
            dr.rectangle([x, y, x + W - 1, y + W - 1], outline=(200, 200, 200))
            dr.text((x + 3, y + 3), f"#{r['n']}", fill=(255, 0, 0))
            txt = ", ".join(f"{c['color']} {c['confidence']:.0f}" for c in r["colors"])
            dr.text((x + 3, y + W + 2), txt[:34], fill=(0, 0, 0))
            dr.text((x + 3, y + W + 17), r["bg"][:34], fill=(120, 120, 120))
        f = Path(f"color_work/results/folder_{args.name}_{page // args.per_sheet + 1}.jpg")
        sheet.save(f, quality=88)
        print(f)


if __name__ == "__main__":
    main()
