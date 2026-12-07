import json, sys

with open('wardrobe_sample/wardrobe_index.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

targets = ("IMG_0312.JPG", "IMG_0285.JPG", "IMG_0283.JPG", "IMG_0280.JPG", "IMG_0304.JPG")
for x in data:
    if x["image_name"] in targets:
        print(f"{x['image_name']:16s} color={str(x['color']):30s} neck={x['neck']}  sleeve={x['sleeve']}  pattern={x['pattern']}")


print(f'Total items: {len(data)}')
print()
for item in data[:10]:
    iid = item["image_id"]
    name = item["image_name"]
    g = item["gender"]
    cat = item["category"]
    sub = item["sub_category"]
    typ = item["type"]
    col = item["color"]
    nk = item["neck"]
    sl = item["sleeve"]
    pat = item["pattern"]
    desc = item.get("original_text", "")
    vis_len = len(item.get("visual_embedding", []))
    txt_len = len(item.get("text_embedding", []))

    print(f"ID={iid} | {name}")
    print(f"  gender={g}, cat={cat}, sub={sub}, type={typ}")
    print(f"  color={col}, neck={nk}, sleeve={sl}, pattern={pat}")
    print(f"  nearest_desc: {desc[:150]}")
    print(f"  embedding dims: visual={vis_len}, text={txt_len}")
    print()
