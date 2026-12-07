import json

with open('wardrobe_sample/wardrobe_index.json', 'r') as f:
    curr = json.load(f)
with open('wardrobe_sample/wardrobe_index_predicted.json', 'r') as f:
    prev = json.load(f)

prev_map = {p['image_id']: p for p in prev}
diffs = 0
for c in curr:
    iid = c['image_id']
    if iid in prev_map:
        p = prev_map[iid]
        changes = []
        for field in ['gender', 'category', 'sub_category', 'type']:
            if c.get(field) != p.get(field):
                changes.append(field + ": " + str(p.get(field)) + " -> " + str(c.get(field)))
        if changes:
            diffs += 1
            name = c.get('image_name', str(iid))
            print(name + ": " + " | ".join(changes))
print("Total items with field changes: " + str(diffs) + "/" + str(len(curr)))
