"""Sample input_description formats from anchor_items.json"""
import re, json

text = open("anchor_items.json", "r", encoding="utf-8-sig").read()
text = re.sub(r",,", ",", text)
text = re.sub(r",\s*([}\]])", r"\1", text)
data = json.loads(text)

seen_types = set()
for item in data:
    desc = item.get("input_description", "")
    t = item.get("type", "")
    if desc and t not in seen_types and len(seen_types) < 20:
        seen_types.add(t)
        gender = item.get("gender", "")
        cat = item.get("category", "")
        sub = item.get("sub_category", "")
        color = item.get("color", [])
        neck = item.get("neck", [])
        sleeve = item.get("sleeve", [])
        pattern = item.get("pattern", [])
        print(f"TYPE: {t}")
        print(f"  gender={gender}, cat={cat}, sub={sub}")
        print(f"  color={color}, neck={neck}, sleeve={sleeve}, pattern={pattern}")
        print(f"  DESC: {desc[:250]}")
        print()
