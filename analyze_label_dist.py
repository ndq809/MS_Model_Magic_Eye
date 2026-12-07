"""Analyze anchor_items.json label frequency distributions for multi-label heads."""
import json
from collections import Counter
from pathlib import Path
from magic_eye.taxonomy import stream_anchor_items, extract_list_field, _str

items = list(stream_anchor_items(Path("anchor_items.json")))
print(f"Total items: {len(items)}")

for field_name in ["color", "neck", "sleeve", "pattern"]:
    counter = Counter()
    n_empty = 0
    n_total = 0
    for raw in items:
        vals = extract_list_field(raw, field_name)
        if not vals:
            n_empty += 1
        for v in vals:
            counter[v] += 1
        n_total += 1

    print(f"\n{'='*60}")
    print(f"  {field_name.upper()}: {len(counter)} unique values")
    print(f"  Items with labels: {n_total - n_empty} ({(n_total-n_empty)/n_total*100:.1f}%)")
    print(f"  Items empty: {n_empty} ({n_empty/n_total*100:.1f}%)")
    print(f"{'='*60}")

    # Show all labels sorted by frequency
    for i, (label, count) in enumerate(counter.most_common()):
        pct = count / n_total * 100
        bar = "#" * int(pct)
        freq_marker = ""
        if count < 100:
            freq_marker = " *** RARE (<100)"
        elif count < 500:
            freq_marker = " ** LOW (<500)"
        elif count < 1000:
            freq_marker = " * MODERATE (<1000)"
        print(f"  {i+1:3d}. {label:30s} {count:7d} ({pct:5.2f}%) {bar}{freq_marker}")

    # Cumulative coverage
    sorted_counts = [c for _, c in counter.most_common()]
    total_labels = sum(sorted_counts)
    cumul = 0
    for top_n in [5, 10, 15, 20, 30]:
        if top_n <= len(sorted_counts):
            cumul = sum(sorted_counts[:top_n])
            print(f"  Top-{top_n} covers {cumul/total_labels*100:.1f}% of all label occurrences")
