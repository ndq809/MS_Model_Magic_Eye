"""Quick analysis of Phase 2 training results."""
import re
from pathlib import Path

# Phase 1 baseline
p1 = {
    'val_raw_sum': 1.6796, 'gap': 0.7104,
    'cat': 99.8, 'gen': 95.4, 'sub': 93.9, 'typ': 88.6,
    'color_f1': 0.697, 'neck_f1': 0.822, 'sleeve_f1': 0.929, 'pattern_f1': 0.574,
}

# Read LOG.md
content = Path('LOG.md').read_text(encoding='utf-8')
idx = content.rfind('## Training Session — Phase 2')
section = content[idx:]

# Parse epochs
epochs = []
for m in re.finditer(
    r'### Epoch (\d+).*?\n\n'
    r'\*\*(\d+)s\*\* \| LR bb=([\d.]+) head=([\d.]+) '
    r'\| raw_sum: train=([\d.]+) val=([\d.]+) \| gap=([-\d.]+)\n\n'
    r'\*\*Accuracy\*\*: gender=([\d.]+)% \| category=([\d.]+)% \| sub_category=([\d.]+)% \| type=([\d.]+)%\n\n'
    r'\*\*F1\*\*: color=([\d.]+) \| neck=([\d.]+) \| sleeve=([\d.]+) \| pattern=([\d.]+)',
    section
):
    epochs.append({
        'e': int(m.group(1)),
        'time': int(m.group(2)),
        'bb_lr': float(m.group(3)),
        'head_lr': float(m.group(4)),
        'train_raw': float(m.group(5)),
        'val_raw': float(m.group(6)),
        'gap': float(m.group(7)),
        'gen': float(m.group(8)),
        'cat': float(m.group(9)),
        'sub': float(m.group(10)),
        'typ': float(m.group(11)),
        'color': float(m.group(12)),
        'neck': float(m.group(13)),
        'sleeve': float(m.group(14)),
        'pattern': float(m.group(15)),
    })

print('=' * 80)
print(f'PHASE 2 ANALYSIS — {len(epochs)} Epochs')
print('=' * 80)

print('\n## 1. val_raw_sum Trend (lower=better)')
print(f'  Phase 1 baseline: {p1["val_raw_sum"]:.4f}')
best_val = min(e['val_raw'] for e in epochs)
for e in epochs:
    delta = e['val_raw'] - p1['val_raw_sum']
    tag = ' ★BEST' if e['val_raw'] == best_val else ''
    print(f'  E{e["e"]:2d}: {e["val_raw"]:.4f} (Δ={delta:+.4f} vs P1){tag}')
print(f'\n  Best P2={best_val:.4f} vs P1={p1["val_raw_sum"]:.4f}'
      f' → {"WORSE" if best_val > p1["val_raw_sum"] else "BETTER"}'
      f' by {abs(best_val - p1["val_raw_sum"]):.4f}')

print('\n## 2. Train-Val Gap')
for e in epochs:
    s = 'GOOD(underfitting)' if e['gap'] < 0 else 'OK' if e['gap'] < 0.3 else 'CONCERN'
    print(f'  E{e["e"]:2d}: gap={e["gap"]:+.4f} [{s}]')

print('\n## 3. val_raw_sum Changes Between Epochs')
for i in range(1, len(epochs)):
    d = epochs[i]['val_raw'] - epochs[i - 1]['val_raw']
    print(f'  E{epochs[i-1]["e"]}→E{epochs[i]["e"]}: {d:+.4f}'
          f' {"↑WORSE" if d > 0 else "↓BETTER"}')

# Find best epoch
best_ep = min(epochs, key=lambda e: e['val_raw'])
print(f'\n## 4. Best Epoch: E{best_ep["e"]}')

print(f'\n## 5. Accuracy Comparison (P2 best E{best_ep["e"]} vs P1)')
for name, k in [('gender', 'gen'), ('category', 'cat'),
                ('sub_category', 'sub'), ('type', 'typ')]:
    p1v = p1[k]
    p2v = best_ep[k]
    d = p2v - p1v
    s = 'UP' if d > 0.3 else 'DOWN' if d < -0.3 else 'SAME'
    print(f'  {name:15s}: P1={p1v:.1f}% → P2={p2v:.1f}% (Δ={d:+.1f}%) [{s}]')

print(f'\n## 6. F1 Comparison (P2 best E{best_ep["e"]} vs P1)')
for name in ['color', 'neck', 'sleeve', 'pattern']:
    p1v = p1[f'{name}_f1']
    p2v = best_ep[name]
    d = p2v - p1v
    s = 'UP' if d > 0.01 else 'DOWN' if d < -0.01 else 'SAME'
    print(f'  {name:8s}: P1={p1v:.3f} → P2={p2v:.3f} (Δ={d:+.3f}) [{s}]')

print('\n## 7. Anomaly Detection')
anomalies = []

# Val divergence after best epoch
if len(epochs) >= 4:
    last3 = epochs[-3:]
    if all(last3[i]['val_raw'] > best_val + 0.02 for i in range(3)):
        anomalies.append(
            f'DIVERGENCE: val_raw > best+0.02 for last 3 epochs '
            f'(best={best_val:.4f}, last={epochs[-1]["val_raw"]:.4f})'
        )

# Not beating Phase 1
if best_val > p1['val_raw_sum']:
    anomalies.append(f'NOT_BETTER: P2 best ({best_val:.4f}) > P1 ({p1["val_raw_sum"]:.4f})')

# Warmup shock
if len(epochs) >= 3:
    warmup_end = 3  # config.warmup_epochs
    if epochs[warmup_end - 1]['val_raw'] > epochs[warmup_end - 2]['val_raw']:
        anomalies.append(
            f'WARMUP_SHOCK: val degrades at E{warmup_end} vs E{warmup_end-1} '
            f'({epochs[warmup_end-1]["val_raw"]:.4f} vs {epochs[warmup_end-2]["val_raw"]:.4f})'
        )

# Key heads degrading
if best_ep['typ'] < p1['typ'] - 1.0:
    anomalies.append(f'TYPE_DROP: {p1["typ"]}% → {best_ep["typ"]}%')

if best_ep['pattern'] < p1['pattern_f1'] - 0.02:
    anomalies.append(f'PATTERN_DROP: {p1["pattern_f1"]:.3f} → {best_ep["pattern"]:.3f}')

# Overfitting
for e in epochs:
    if e['gap'] > 0.5:
        anomalies.append(f'OVERFITTING at E{e["e"]}: gap={e["gap"]:.4f}')
        break

# LR analysis
if len(epochs) >= 3:
    bb_lr_e3 = epochs[2]['bb_lr']
    if bb_lr_e3 >= 2e-5:
        anomalies.append(f'HIGH_BB_LR: backbone LR={bb_lr_e3:.1e} at full rate may be too aggressive')

if not anomalies:
    print('  ✅ No anomalies detected')
else:
    for a in anomalies:
        print(f'  ⚠ {a}')

print('\n## 8. Diagnosis & Recommendations')
if any('WARMUP_SHOCK' in a for a in anomalies) or any('HIGH_BB_LR' in a for a in anomalies):
    print('  CAUSE: LR too high after warmup ends. Backbone lr=2e-5 causes feature drift.')
    print('  FIX 1: backbone_lr 2e-5 → 5e-6 (4x reduction)')
    print('  FIX 2: head_lr 1e-4 → 3e-5 (3x reduction, heads already well-trained)')
    print('  FIX 3: warmup_epochs 3 → 5 (smoother ramp)')
    print('  FIX 4: train_subset 30K → 50K (better gradient estimates)')
