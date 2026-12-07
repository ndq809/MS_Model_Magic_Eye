"""Compare 3 versions: original, nobg-black, nobg-whitebg for black items."""
import json

with open(r"wardrobe_sample\wardrobe_index.json", "r", encoding="utf-8") as f:
    original = json.load(f)
with open(r"wardrobe_sample\uncensored\wardrobe_index.json", "r", encoding="utf-8") as f:
    nobg_black = json.load(f)
with open(r"wardrobe_sample\uncensored\wardrobe_index_whitebg.json", "r", encoding="utf-8") as f:
    nobg_white = json.load(f)

def base_name(name):
    return name.replace("_nobg", "").rsplit(".", 1)[0]

orig_map = {base_name(item["image_name"]): item for item in original}
black_map = {base_name(item["image_name"]): item for item in nobg_black}
white_map = {base_name(item["image_name"]): item for item in nobg_white}

ATTRS = ["type", "gender", "category", "sub_category", "color", "neck", "sleeve", "pattern"]

# Focus on items that had black-related issues
black_items = ["IMG_0283", "IMG_0289", "IMG_0302", "IMG_0304", "IMG_0305", "IMG_0306", 
               "IMG_0307", "IMG_0313", "IMG_0315", "IMG_0316", "IMG_0317", "IMG_0318"]

print("=" * 100)
print("COMPARISON: Original vs NoBG-BlackBG vs NoBG-WhiteBG (black clothing)")
print("=" * 100)

for key in black_items:
    if key not in orig_map or key not in black_map or key not in white_map:
        continue
    o = orig_map[key]
    b = black_map[key]
    w = white_map[key]
    
    print(f"\n{'─'*100}")
    print(f"  {key}")
    print(f"{'─'*100}")
    for attr in ATTRS:
        ov = str(o[attr])
        bv = str(b[attr])
        wv = str(w[attr])
        # Mark improvements/regressions
        if attr == "color":
            print(f"  {attr:15s}")
            print(f"    ORIGINAL:  {ov}")
            print(f"    NOBG-BLK:  {bv}")
            print(f"    NOBG-WHT:  {wv}")
        elif ov != bv or ov != wv or bv != wv:
            print(f"  {attr:15s}  ORIG: {ov:30s}  BLK: {bv:30s}  WHT: {wv}")
