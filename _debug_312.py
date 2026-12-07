import torch, torch.nn.functional as F
from pathlib import Path
from PIL import Image
from torchvision import transforms as T
from transformers import AutoImageProcessor
from magic_eye.config import Phase2Config
from magic_eye.model_phase2 import MagicEyePhase2
from magic_eye.taxonomy import build_taxonomy

device = torch.device("cuda")
taxonomy, _ = build_taxonomy(Path("anchor_items.json"), Path("MS_Model.xlsx"))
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

img_proc = AutoImageProcessor.from_pretrained("google/siglip-base-patch16-224")
transform = T.Compose([
    T.Resize((224, 224), interpolation=T.InterpolationMode.BICUBIC),
    T.ToTensor(),
    T.Normalize(img_proc.image_mean, img_proc.image_std),
])
color_r = {v: k for k, v in taxonomy.color_map.items()}

with torch.no_grad():
    img = Image.open("wardrobe_sample/IMG_0312.JPG").convert("RGB")
    pixel = transform(img).unsqueeze(0).to(device)
    vision_out = model.backbone(pixel_values=pixel)
    emb = F.normalize(vision_out.pooler_output, p=2, dim=-1)
    preds = model.classifier(emb)
    color_probs = torch.sigmoid(preds["color"])[0].cpu()
    top = color_probs.argsort(descending=True)[:10]

    print("All color probabilities for IMG_0312.JPG:")
    for idx in top:
        i = idx.item()
        p = color_probs[i].item()
        marker = " <<<" if p > 0.5 else (" (fallback)" if p > 0.15 else "")
        print(f"  {color_r[i]:20s} = {p:.4f}{marker}")

    orange_idx = taxonomy.color_map["orange"]
    print(f"\n  orange index = {orange_idx}")
    print(f"  orange prob  = {color_probs[orange_idx].item():.6f}")
