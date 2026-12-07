import torch

ckpt = torch.load("checkpoints/phase2/best.pt", map_location="cpu")
m = ckpt["metrics"]
print(f"Best checkpoint: epoch {ckpt['epoch']}")
print(f"val_raw_sum: {m.get('val_raw_sum', '?')}")
for k, v in sorted(m.items()):
    if k.startswith("val_"):
        print(f"  {k}: {v:.4f}" if isinstance(v, float) else f"  {k}: {v}")
print(f"log_vars: {ckpt['loss_fn_state_dict']['log_vars'].tolist()}")

# Check multi-label F1s
for k, v in sorted(m.items()):
    if "f1" in k.lower() or "acc" in k.lower():
        print(f"  {k}: {v:.4f}" if isinstance(v, float) else f"  {k}: {v}")
