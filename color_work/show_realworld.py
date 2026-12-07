"""Contact sheet of real-world predictions from color_work/results/final_eval.json.

    python color_work/show_realworld.py [set]   # white_bg (default) | never | always | auto | ensemble
→ color_work/results/realworld_<set>.jpg  (red label = miss)
white_bg shows the production-like images (cut-out on a flat (241,241,240) background + bear).
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

name = sys.argv[1] if len(sys.argv) > 1 else "white_bg"
key = name if name == "white_bg" else f"bg={name}"
res = json.loads(Path("color_work/results/final_eval.json").read_text(encoding="utf-8"))
rows = res["realworld"][key]["rows"]
W, cols = 170, 8
nrows = (len(rows) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, nrows * (W + 30)), (255, 255, 255))
d = ImageDraw.Draw(sheet)
for i, r in enumerate(rows):
    path = r["path"]
    bg = (255, 255, 255)
    if name == "white_bg" and "bear_tank" not in path:
        path, bg = f"color_eval/nobg/{Path(path).stem}.png", (241, 241, 240)
    im = Image.open(path)
    if im.mode == "RGBA":
        canvas = Image.new("RGB", im.size, bg)
        canvas.paste(im, mask=im.split()[3])
        im = canvas
    im = im.convert("RGB")
    im.thumbnail((W, W))
    x, y = (i % cols) * W, (i // cols) * (W + 30)
    sheet.paste(im, (x, y))
    txt = ", ".join(f"{c['color']} {c['confidence']:.0f}" for c in r["pred"])
    d.text((x + 2, y + W + 1), Path(r["path"]).stem[:22], fill=(0, 0, 0))
    d.text((x + 2, y + W + 14), txt[:30], fill=(0, 120, 0) if r["ok"] else (220, 0, 0))
out = Path(f"color_work/results/realworld_{name}.jpg")
sheet.save(out, quality=90)
print(out, res["realworld"][key]["acc"])
