"""Validate label consolidation."""
from pathlib import Path
from collections import Counter
from magic_eye.taxonomy import build_taxonomy

taxonomy, items = build_taxonomy(Path("anchor_items.json"), Path("MS_Model.xlsx"))

# Sample items
print("\n=== Sample items after consolidation ===")
for item in items[:5]:
    print(f"  id={item['image_id']}, color={item['color']}, "
          f"neck={item['neck']}, sleeve={item['sleeve']}, pattern={item['pattern']}")

# Label distributions
for field in ["color", "neck", "sleeve", "pattern"]:
    counter = Counter()
    n_empty = 0
    for item in items:
        vals = item[field]
        if not vals:
            n_empty += 1
        for v in vals:
            counter[v] += 1
    print(f"\n=== {field.upper()}: {len(counter)} classes ===")
    print(f"  Empty: {n_empty}/{len(items)} ({n_empty/len(items)*100:.1f}%)")
    for label, count in counter.most_common():
        pct = count / len(items) * 100
        print(f"  {label:20s} {count:7d} ({pct:5.2f}%)")

# Consolidated scores
print("\n=== Consolidated scores ===")
for name, scores in [("neck", taxonomy.neck_scores),
                     ("sleeve", taxonomy.sleeve_scores),
                     ("color", taxonomy.color_scores)]:
    print(f"\n  {name}_scores: {len(scores)} entries")
    for k, v in sorted(scores.items()):
        print(f"    {k:20s} = {v:+.2f}")
