"""Compare 4 versions: original, nobg-black, nobg-white, nobg-green for ALL items."""
import json

with open(r"wardrobe_sample\wardrobe_index.json", "r", encoding="utf-8") as f:
    original = json.load(f)
with open(r"wardrobe_sample\uncensored\wardrobe_index.json", "r", encoding="utf-8") as f:
    nobg_black = json.load(f)
with open(r"wardrobe_sample\uncensored\wardrobe_index_whitebg.json", "r", encoding="utf-8") as f:
    nobg_white = json.load(f)
with open(r"wardrobe_sample\uncensored\wardrobe_index_greenbg.json", "r", encoding="utf-8") as f:
    nobg_green = json.load(f)

def base_name(name):
    return name.replace("_nobg", "").rsplit(".", 1)[0]

orig_map = {base_name(item["image_name"]): item for item in original}
black_map = {base_name(item["image_name"]): item for item in nobg_black}
white_map = {base_name(item["image_name"]): item for item in nobg_white}
green_map = {base_name(item["image_name"]): item for item in nobg_green}

ATTRS = ["type", "gender", "category", "sub_category", "color", "neck", "sleeve", "pattern"]

def fmt_color(c):
    """Format color list compactly."""
    if isinstance(c, list):
        parts = []
        for x in c:
            if isinstance(x, dict):
                parts.append(f"{x['color']}({x['confidence']}%)")
            else:
                parts.append(str(x))
        return ", ".join(parts) if parts else "[]"
    return str(c)

# ===================== FOCUSED: Black clothing items =====================
black_items = ["IMG_0283", "IMG_0289", "IMG_0302", "IMG_0305", "IMG_0306",
               "IMG_0307", "IMG_0313", "IMG_0315", "IMG_0317", "IMG_0318"]

print("=" * 110)
print("BLACK CLOTHING ITEMS — Color prediction comparison")
print("=" * 110)
print(f"{'Item':<12} {'ORIGINAL':^30} {'NoBG-BLACK':^30} {'NoBG-WHITE':^30} {'NoBG-GREEN':^30}")
print("-" * 132)

for key in black_items:
    if key not in orig_map or key not in green_map:
        continue
    o_c = fmt_color(orig_map[key]["color"])
    b_c = fmt_color(black_map[key]["color"])
    w_c = fmt_color(white_map[key]["color"])
    g_c = fmt_color(green_map[key]["color"])
    print(f"{key:<12} {o_c:<30} {b_c:<30} {w_c:<30} {g_c:<30}")

# ===================== ALL items: attribute-level diff =====================
print("\n\n" + "=" * 110)
print("ALL ITEMS — Attributes that differ between WHITE and GREEN bg")
print("=" * 110)

diff_count = 0
for key in sorted(orig_map.keys()):
    if key not in white_map or key not in green_map:
        continue
    w = white_map[key]
    g = green_map[key]
    diffs = []
    for attr in ATTRS:
        if str(w[attr]) != str(g[attr]):
            diffs.append(attr)
    if diffs:
        diff_count += 1
        print(f"\n  {key}:")
        for attr in diffs:
            wv = fmt_color(w[attr]) if attr in ("color",) else str(w[attr])
            gv = fmt_color(g[attr]) if attr in ("color",) else str(g[attr])
            ov = fmt_color(orig_map[key][attr]) if attr in ("color",) else str(orig_map[key][attr])
            print(f"    {attr:15s}  ORIG: {ov:<35s} WHT: {wv:<35s} GRN: {gv}")

print(f"\n  Total items with WHITE vs GREEN differences: {diff_count}/{len(white_map)}")

# ===================== Summary stats =====================
print("\n\n" + "=" * 110)
print("SUMMARY: How close is each bg version to ORIGINAL predictions?")
print("=" * 110)

def score_match(pred_map, label=""):
    """Count how many attributes match the original across all items."""
    total = 0
    match = 0
    for key in sorted(orig_map.keys()):
        if key not in pred_map:
            continue
        o = orig_map[key]
        p = pred_map[key]
        for attr in ATTRS:
            total += 1
            if str(o[attr]) == str(p[attr]):
                match += 1
    pct = 100 * match / total if total else 0
    print(f"  {label:20s}: {match}/{total} attributes match original ({pct:.1f}%)")

score_match(black_map, "NoBG-BLACK (default)")
score_match(white_map, "NoBG-WHITE")
score_match(green_map, "NoBG-GREEN (chroma)")
