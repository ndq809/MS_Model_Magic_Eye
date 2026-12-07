"""Debug color predictions for specific images."""
import torch
import torch.nn.functional as F
from pathlib import Path
from PIL import Image
from torchvision import transforms as T
from transformers import AutoImageProcessor

from magic_eye.config import Phase2Config
from magic_eye.model_phase2 import MagicEyePhase2
from magic_eye.taxonomy import build_taxonomy

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Build taxonomy
taxonomy, _ = build_taxonomy(Path("anchor_items.json"), Path("MS_Model.xlsx"))

# Load Phase 2
cfg = Phase2Config()
model = MagicEyePhase2(
    taxonomy=taxonomy, backbone_name="google/siglip-base-patch16-224",
    embedding_dim=cfg.embedding_dim, hidden_dim=cfg.hidden_dim,
    hard_head_hidden_dim=cfg.hard_head_hidden_dim, dropout=cfg.dropout,
    unfreeze_layers=cfg.unfreeze_layers,
)
ckpt = torch.load("checkpoints/phase2/best.pt", map_location="cpu")
model.load_state_dict(ckpt["model_state_dict"])
model.to(device).eval()

# Transform
img_proc = AutoImageProcessor.from_pretrained("google/siglip-base-patch16-224")
transform = T.Compose([
    T.Resize((224, 224), interpolation=T.InterpolationMode.BICUBIC),
    T.ToTensor(),
    T.Normalize(img_proc.image_mean, img_proc.image_std),
])

# Reverse maps
color_r = {v: k for k, v in taxonomy.color_map.items()}
neck_r = {v: k for k, v in taxonomy.neck_map.items()}
sleeve_r = {v: k for k, v in taxonomy.sleeve_map.items()}
pattern_r = {v: k for k, v in taxonomy.pattern_map.items()}

# Test specific images
test_images = ["IMG_0285.JPG", "IMG_0280.JPG", "IMG_0283.JPG", "IMG_0284.JPG", "IMG_0304.JPG"]
folder = Path("wardrobe_sample")

with torch.no_grad():
    for name in test_images:
        path = folder / name
        if not path.exists():
            print(f"  {name}: not found")
            continue

        img = Image.open(path).convert("RGB")
        pixel = transform(img).unsqueeze(0).to(device)

        vision_out = model.backbone(pixel_values=pixel)
        emb = F.normalize(vision_out.pooler_output, p=2, dim=-1)
        preds = model.classifier(emb)

        # Color probabilities
        color_probs = torch.sigmoid(preds["color"])[0].cpu()
        top_colors = color_probs.argsort(descending=True)[:5]

        print(f"\n=== {name} ===")
        print("  Top 5 color probabilities:")
        for idx in top_colors:
            i = idx.item()
            p = color_probs[i].item()
            label = color_r[i]
            marker = " <<<" if p > 0.5 else ""
            print(f"    {label:20s} = {p:.4f}{marker}")

        # Also show neck/sleeve/pattern
        for head_name, probs_key, rev_map in [
            ("neck", "neck", neck_r),
            ("sleeve", "sleeve", sleeve_r),
            ("pattern", "pattern", pattern_r),
        ]:
            head_probs = torch.sigmoid(preds[probs_key])[0].cpu()
            top = head_probs.argsort(descending=True)[:3]
            active = [(rev_map[i.item()], head_probs[i.item()].item()) for i in top]
            active_str = ", ".join(f"{n}={v:.3f}" for n, v in active)
            print(f"  Top 3 {head_name}: {active_str}")
