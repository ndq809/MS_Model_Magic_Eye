"""Monitor Phase 2 training iter 2 until completion."""
import time
import re

for i in range(600):
    time.sleep(60)
    with open('LOG.md', 'r', encoding='utf-8') as f:
        content = f.read()
    idx = content.rfind('## Training Session — Phase 2')
    if idx < 0:
        continue
    section = content[idx:]
    if '5e-06' not in section:
        continue

    finished = 'Early stopping' in section or 'Training complete' in section
    epochs = re.findall(r'### Epoch (\d+)', section)

    if finished:
        print(f'TRAINING FINISHED ({len(epochs)} epochs)')
        break

    if epochs and i % 10 == 0:
        last_epoch = int(epochs[-1])
        vals = re.findall(r'val=([\d.]+)', section)
        if vals:
            best = min(float(v) for v in vals)
            latest = float(vals[-1])
            print(f'[{i}min] E{last_epoch}, val_raw={latest:.4f}, best={best:.4f}')
