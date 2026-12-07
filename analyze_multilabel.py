"""Quick analysis of multi-label prediction confidence levels."""
import torch
import torch.nn.functional as F
from pathlib import Path
from magic_eye.config import Phase2Config
from magic_eye.model_phase2 import MagicEyePhase2
from magic_eye.taxonomy import build_taxonomy
from PIL import Image
from torchvision import transforms as T
from transformers import AutoImageProcessor

taxonomy, _ = build_taxonomy(Path("anchor_items.json"), Path("MS_Model.xlsx"))
cfg = Phase2Config()
model = MagicEyePhase2(
    taxonomy=taxonomy, backbone_name=cfg.backbone_name,
    embedding_dim=cfg.embedding_dim, hidden_dim=cfg.hidden_dim,
    hard_head_hidden_dim=cfg.hard_head_hidden_dim, dropout=cfg.dropout,
    unfreeze_layers=cfg.unfreeze_layers,
)
ckpt = torch.load("checkpoints/phase2/best.pt", map_location="cpu")
model.load_state_dict(ckpt["model_state_dict"])
model.eval()

proc = AutoImageProcessor.from_pretrained(cfg.backbone_name)
tf = T.Compose([
    T.Resize((224, 224), interpolation=T.InterpolationMode.BICUBIC),
    T.ToTensor(),
    T.Normalize(proc.image_mean, proc.image_std),
])

heads = ["color", "neck", "sleeve", "pattern"]
rev_maps = {}
for h in heads:
    rev_maps[h] = {v: k for k, v in getattr(taxonomy, f"{h}_map").items()}

# Analyze all wardrobe_sample images
import os
folder = Path("wardrobe_sample")
imgs = sorted(p for p in folder.iterdir() if p.suffix.lower() in {".jpg", ".jpeg", ".png"})

print(f"Analyzing {len(imgs)} images...\n")

# Aggregate stats
all_maxprobs = {h: [] for h in heads}

for img_path in imgs:
    img = Image.open(img_path).convert("RGB")
    px = tf(img).unsqueeze(0)
    with torch.no_grad():
        out = model.backbone(pixel_values=px)
        emb = F.normalize(out.pooler_output, p=2, dim=-1)
        preds = model.classifier(emb)

    print(f"--- {img_path.name} ---")
    for h in heads:
        logits = preds[h][0]
        probs = torch.sigmoid(logits)
        all_maxprobs[h].append(probs.max().item())
        top5_vals, top5_idx = probs.topk(5)
        above05 = int((probs > 0.5).sum())
        above03 = int((probs > 0.3).sum())
        labels_str = "  ".join(
            f"{rev_maps[h][i.item()][:15]}={v.item():.3f}"
            for v, i in zip(top5_vals, top5_idx)
        )
        print(f"  {h:8s} max={probs.max():.3f} >0.5={above05} >0.3={above03}  {labels_str}")
    print()

# Summary
print("\n=== SUMMARY: Max sigmoid prob across all images ===")
for h in heads:
    vals = all_maxprobs[h]
    import statistics
    avg = statistics.mean(vals)
    mn = min(vals)
    mx = max(vals)
    below05 = sum(1 for v in vals if v < 0.5)
    print(f"  {h:8s}: avg_max={avg:.3f}  min_max={mn:.3f}  max_max={mx:.3f}  below_0.5={below05}/{len(vals)}")

# Also check: how many classes in training data
print(f"\n=== CLASS COUNTS ===")
print(f"  color:   {taxonomy.num_colors} classes")
print(f"  neck:    {taxonomy.num_necks} classes")
print(f"  sleeve:  {taxonomy.num_sleeves} classes")
print(f"  pattern: {taxonomy.num_patterns} classes")
