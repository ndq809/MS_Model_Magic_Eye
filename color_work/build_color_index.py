"""Build the colour training index: image path + clean colour labels + split.

The train/val split reproduces Phase 2 exactly (same valid-item filter, same
torch.randperm seed 42) so that images the Phase 2 backbone was trained on
never land in colour val/test.  The Phase 2 val part is halved into
  * val  — model selection / threshold tuning
  * test — final numbers only

Output: color_work/color_index.json
"""
import json
import sys
from pathlib import Path

import torch

sys.path.insert(0, ".")
from magic_eye.taxonomy import build_taxonomy
from magic_eye.dataset_phase2 import resolve_image_path
from magic_eye.color_labels import clean_color_labels, CANONICAL_COLORS

OUT = Path("color_work/color_index.json")


def main():
    ws = Path(".")
    taxonomy, items = build_taxonomy(ws / "anchor_items.json", ws / "MS_Model.xlsx")

    # raw items (with full description + raw colour list), same order as `items`
    sys.path.insert(0, "color_work")
    from load_items import load_raw_items
    raw_items = load_raw_items()
    assert len(raw_items) == len(items), (len(raw_items), len(items))

    required = ("gender", "category", "sub_category", "type")
    valid_pos, paths = [], []
    for i, it in enumerate(items):
        p = resolve_image_path(ws, it.get("image_link", ""))
        if p is None:
            continue
        if not all(it[f] and it[f] in getattr(taxonomy, f"{f}_map") for f in required):
            continue
        valid_pos.append(i)
        paths.append(p)

    N = len(valid_pos)
    n_val = int(N * 0.1)
    n_train = N - n_val
    perm = torch.randperm(N, generator=torch.Generator().manual_seed(42)).tolist()
    split_of = {}
    for j in perm[:n_train]:
        split_of[j] = "train"
    for k, j in enumerate(perm[n_train:]):
        split_of[j] = "val" if k % 2 == 0 else "test"

    records = []
    n_none = 0
    for j, (pos, p) in enumerate(zip(valid_pos, paths)):
        raw = raw_items[pos]
        assert str(raw.get("image_link", "")).strip() == items[pos]["image_link"]
        lab = clean_color_labels(raw)
        if lab is None:
            n_none += 1
            continue
        records.append({
            "path": p.as_posix(),
            "primary": lab["primary"],
            "secondary": lab["secondary"],
            "method": lab["method"],
            "split": split_of[j],
            "category": items[pos]["category"],
            "type": items[pos]["type"],
        })

    from collections import Counter
    print("valid", N, "labelled", len(records), "no colour", n_none)
    print(Counter(r["split"] for r in records))
    OUT.write_text(json.dumps({"colors": CANONICAL_COLORS, "records": records}), encoding="utf-8")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
