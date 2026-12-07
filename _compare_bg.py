"""Compare predictions between original and no-bg wardrobe_index.json"""
import json

with open(r"wardrobe_sample\wardrobe_index.json", "r", encoding="utf-8") as f:
    original = json.load(f)
with open(r"wardrobe_sample\uncensored\wardrobe_index.json", "r", encoding="utf-8") as f:
    nobg = json.load(f)

# Build lookup by base name (strip _nobg suffix)
def base_name(name):
    return name.replace("_nobg", "").rsplit(".", 1)[0]

orig_map = {base_name(item["image_name"]): item for item in original}
nobg_map = {base_name(item["image_name"]): item for item in nobg}

ATTRS = ["type", "gender", "category", "sub_category", "color", "neck", "sleeve", "pattern"]

# Show all items with differences
print("=" * 80)
print("COMPARISON: Original vs No-Background")
print("=" * 80)

for key in sorted(orig_map.keys()):
    if key not in nobg_map:
        continue
    o = orig_map[key]
    n = nobg_map[key]
    diffs = []
    for attr in ATTRS:
        if str(o[attr]) != str(n[attr]):
            diffs.append(attr)
    if diffs:
        print(f"\n--- {key} ---")
        for attr in ATTRS:
            changed = " <<<" if attr in diffs else ""
            print(f"  {attr:15s}  ORIG: {str(o[attr]):50s}  NOBG: {str(n[attr])}{changed}")

# Specifically show IMG_0283
print("\n" + "=" * 80)
print("DETAIL: IMG_0283")
print("=" * 80)
for key in ["IMG_0283"]:
    if key in orig_map:
        o = orig_map[key]
        print(f"\nORIGINAL ({o['image_name']}):")
        for attr in ATTRS:
            print(f"  {attr:15s}: {o[attr]}")
    if key in nobg_map:
        n = nobg_map[key]
        print(f"\nNO-BG ({n['image_name']}):")
        for attr in ATTRS:
            print(f"  {attr:15s}: {n[attr]}")
