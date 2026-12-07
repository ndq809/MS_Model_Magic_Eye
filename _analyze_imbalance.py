"""Analyze color class imbalance and compute balancing weights."""
from pathlib import Path
from magic_eye.taxonomy import build_taxonomy
import math

taxonomy, items = build_taxonomy(Path("anchor_items.json"), Path("MS_Model.xlsx"))
total = len(items)

# Count positive samples for each color
color_pos = {c: 0 for c in taxonomy.color_map}
for item in items:
    colors = item.get("color", [])
    if isinstance(colors, list):
        for c in colors:
            if c in color_pos:
                color_pos[c] += 1
    elif isinstance(colors, str) and colors in color_pos:
        color_pos[colors] += 1

print(f"Total items: {total}")
print(f"Color classes: {len(taxonomy.color_map)}")
print()

header = f"{'Color':20s} {'Pos':>8s} {'Neg':>8s} {'Pos%':>7s} {'neg/pos':>8s} {'pos_wt':>8s} {'sqrt_wt':>8s} {'log_wt':>8s}"
print(header)
print("-" * len(header))

for c, idx in sorted(taxonomy.color_map.items(), key=lambda x: -color_pos[x[0]]):
    pos = color_pos[c]
    neg = total - pos
    pct = 100 * pos / total
    ratio = neg / pos if pos > 0 else float("inf")
    sqrt_wt = math.sqrt(ratio)         # Moderate balancing
    log_wt = math.log1p(ratio)          # Gentle balancing
    print(f"{c:20s} {pos:8d} {neg:8d} {pct:6.2f}% {ratio:8.1f} {ratio:8.2f} {sqrt_wt:8.2f} {log_wt:8.2f}")

# Group by severity
print("\n\n=== Imbalance Groups ===")
severe, moderate, mild = [], [], []
for c in taxonomy.color_map:
    pos = color_pos[c]
    ratio = (total - pos) / pos if pos > 0 else float("inf")
    if ratio > 100:    # < 1%
        severe.append((c, pos, ratio))
    elif ratio > 10:   # 1-10%
        moderate.append((c, pos, ratio))
    else:              # > 10%
        mild.append((c, pos, ratio))

print(f"\nMILD (>10% of data, ratio<10): {len(mild)} classes")
for c, pos, ratio in sorted(mild, key=lambda x: x[2]):
    print(f"  {c:20s}: {pos:7d} samples, ratio={ratio:.1f}")

print(f"\nMODERATE (1-10% of data, ratio 10-100): {len(moderate)} classes")
for c, pos, ratio in sorted(moderate, key=lambda x: x[2]):
    print(f"  {c:20s}: {pos:7d} samples, ratio={ratio:.1f}")

print(f"\nSEVERE (<1% of data, ratio>100): {len(severe)} classes")
for c, pos, ratio in sorted(severe, key=lambda x: x[2]):
    print(f"  {c:20s}: {pos:7d} samples, ratio={ratio:.1f}")

# Recommended pos_weight using effective number of samples (Class-Balanced Loss)
# or capped sqrt strategy
print("\n\n=== Recommended pos_weight (capped sqrt strategy) ===")
print("Formula: min(sqrt(neg/pos), cap=15)")
cap = 15.0
weights = {}
for c, idx in sorted(taxonomy.color_map.items(), key=lambda x: x[1]):
    pos = color_pos[c]
    neg = total - pos
    ratio = neg / pos if pos > 0 else cap
    w = min(math.sqrt(ratio), cap)
    weights[c] = w
    print(f"  [{idx:2d}] {c:20s}: pos_weight = {w:.2f}")

print("\nAs tensor (ordered by index):")
wlist = [weights[c] for c, idx in sorted(taxonomy.color_map.items(), key=lambda x: x[1])]
print(f"  torch.tensor({[round(w, 2) for w in wlist]})")
