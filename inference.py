"""
Magic Eye Inference Pipeline
============================
Scans a folder of images and produces wardrobe_index.json with:
  • 8 attribute classifications (gender, category, sub_category, type, color, neck, sleeve, pattern)
    - colour comes from the dedicated ColorNet (checkpoints/color/best.pt, see
      magic_eye/color_model.py): ordered list, dominant garment colour first.
      Falls back to the Phase 2 colour head when that checkpoint is missing
      or --legacy-color is given.
  • visual_embedding (768-dim) from SigLIP backbone
  • text_embedding  (768-dim) from Phase 3 generator
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List

import torch
import torch.nn.functional as F
from PIL import Image
from torchvision import transforms as T
from tqdm import tqdm

from magic_eye.config import Phase2Config, Phase3Config
from magic_eye.model_phase2 import MagicEyePhase2
from magic_eye.model_phase3 import TextEmbeddingGenerator
from magic_eye.taxonomy import TaxonomyInfo, build_taxonomy
from magic_eye.color_predictor import ColorPredictor


# ---------------------------------------------------------------------------
# Image helpers
# ---------------------------------------------------------------------------

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tiff", ".tif"}

# Background color for alpha-compositing transparent images (white)
ALPHA_BACKGROUND_COLOR = (255, 255, 255)


def scan_images(folder: Path) -> List[Path]:
    """Return sorted list of image files in *folder* (non-recursive)."""
    return sorted(
        p for p in folder.iterdir()
        if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS
    )


def load_image_rgb(path: Path) -> Image.Image:
    """Load image and convert to RGB, compositing onto white if transparent.

    Without this, RGBA images with transparent backgrounds get black (0,0,0)
    for transparent pixels after .convert('RGB'), which makes dark/black
    clothing indistinguishable from the background.
    """
    img = Image.open(path)
    if img.mode == "RGBA":
        background = Image.new("RGB", img.size, ALPHA_BACKGROUND_COLOR)
        background.paste(img, mask=img.split()[3])  # paste using alpha as mask
        return background
    return img.convert("RGB")


def build_val_transform(image_mean, image_std, image_size: int = 224):
    return T.Compose([
        T.Resize((image_size, image_size),
                 interpolation=T.InterpolationMode.BICUBIC),
        T.ToTensor(),
        T.Normalize(image_mean, image_std),
    ])


# ---------------------------------------------------------------------------
# Reverse label maps  (index → string)
# ---------------------------------------------------------------------------

def invert_map(m: Dict[str, int]) -> Dict[int, str]:
    return {v: k for k, v in m.items()}


# ---------------------------------------------------------------------------
# Decode model outputs → human-readable labels
# ---------------------------------------------------------------------------

def decode_single_label(logits: torch.Tensor, idx2label: Dict[int, str]) -> List[str]:
    """Argmax per sample, return list of label strings."""
    indices = logits.argmax(dim=-1).cpu().tolist()
    return [idx2label[i] for i in indices]


def decode_multi_label(
    logits: torch.Tensor,
    idx2label: Dict[int, str],
    threshold: float = 0.5,
    fallback_min: float = 0.15,
    per_class_thresholds: torch.Tensor | None = None,
    return_confidence: bool = False,
) -> List[List]:
    """Sigmoid + threshold per sample, return list of label-string lists.

    If *per_class_thresholds* is provided (tensor of shape [C]), each class
    uses its own optimal threshold instead of the global *threshold*.

    If *return_confidence* is True, return list of dicts with label + confidence
    instead of plain strings, e.g. [{"color": "black", "confidence": 93.7}, ...].

    Fallback: if nothing passes the threshold, pick the top-1 class when its
    probability >= *fallback_min*.
    """
    probs = torch.sigmoid(logits).cpu()
    results: List[List] = []
    for row in probs:
        if per_class_thresholds is not None:
            active = (row > per_class_thresholds).nonzero(as_tuple=True)[0].tolist()
        else:
            active = (row > threshold).nonzero(as_tuple=True)[0].tolist()
        if not active:
            top_val, top_idx = row.max(dim=0)
            if top_val.item() >= fallback_min:
                active = [top_idx.item()]
        # Sort by probability descending
        active.sort(key=lambda i: row[i].item(), reverse=True)
        if return_confidence:
            results.append([
                {"color": idx2label[i], "confidence": round(row[i].item() * 100, 1)}
                for i in active
            ])
        else:
            results.append([idx2label[i] for i in active])
    return results


def load_per_class_thresholds(
    path: Path,
    head_name: str,
    label_map: Dict[str, int],
) -> torch.Tensor | None:
    """Load per-class thresholds from JSON, return tensor of shape [C] or None."""
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    if head_name not in data:
        return None
    head_thresholds = data[head_name]
    n_classes = len(label_map)
    t = torch.full((n_classes,), 0.5)
    for label, idx in label_map.items():
        if label in head_thresholds:
            t[idx] = head_thresholds[label]
    return t


# ---------------------------------------------------------------------------
# Build description text from predicted attributes
# ---------------------------------------------------------------------------

def build_description(
    type_: str,
    gender: str,
    category: str,
    sub_category: str,
    color: List[dict],
    neck: List[str],
    sleeve: List[str],
    pattern: List[str],
) -> str:
    """Generate a concise natural-language description from predicted attributes.

    Follows the style of input_description in anchor_items.json, e.g.:
      "short sleeve printed t-shirt in black and white. crewneck collar."
    """
    parts: List[str] = []

    # 1. Sleeve (e.g. "short sleeve", "long sleeve")
    if sleeve:
        parts.append(" ".join(sleeve))

    # 2. Pattern (e.g. "printed", "striped")
    if pattern:
        parts.append(" ".join(pattern))

    # 3. Type (e.g. "t-shirts", "jeans")
    parts.append(type_)

    # 4. Color (e.g. "in black and white")
    color_names = [c["color"] if isinstance(c, dict) else c for c in color]
    if color_names:
        if len(color_names) == 1:
            parts.append(f"in {color_names[0]}")
        elif len(color_names) == 2:
            parts.append(f"in {color_names[0]} and {color_names[1]}")
        else:
            parts.append("in " + ", ".join(color_names[:-1]) + f", and {color_names[-1]}")

    main_phrase = " ".join(parts) + "."

    # 5. Neck (e.g. "crewneck collar.")
    sentences = [main_phrase]
    if neck:
        sentences.append(" ".join(neck) + ".")

    # 6. Gender + category context (e.g. "men's clothing.")
    sentences.append(f"{gender}'s {category}.")

    return " ".join(sentences)


# ---------------------------------------------------------------------------
# Prepare Phase 3 inputs from Phase 2 predictions
# ---------------------------------------------------------------------------

def colors_to_multihot(
    color_lists: List[List[dict]],
    taxonomy: TaxonomyInfo,
    device: torch.device,
) -> torch.Tensor:
    """ColorNet output → multi-hot over the Phase 2/3 colour vocabulary.
    Phase 3 was trained on the legacy palette, which has no 'cream'
    (off-white was folded into white there)."""
    legacy_alias = {"cream": "white"}
    t = torch.zeros(len(color_lists), taxonomy.num_colors, device=device)
    for i, cols in enumerate(color_lists):
        for c in cols:
            name = c["color"] if isinstance(c, dict) else c
            name = name if name in taxonomy.color_map else legacy_alias.get(name, name)
            if name in taxonomy.color_map:
                t[i, taxonomy.color_map[name]] = 1.0
    return t


def predictions_to_phase3_inputs(
    preds: dict,
    taxonomy: TaxonomyInfo,
    device: torch.device,
    color_override: torch.Tensor | None = None,
) -> dict:
    """Convert Phase 2 logits to index tensors for Phase 3 forward."""
    # Single-label: argmax → long tensor
    gender = preds["gender"].argmax(dim=-1)          # [B]
    category = preds["category"].argmax(dim=-1)
    sub_category = preds["sub_category"].argmax(dim=-1)
    type_idx = preds["type"].argmax(dim=-1)

    # Multi-label: sigmoid → binary
    if color_override is not None:
        color = color_override
    else:
        color = (torch.sigmoid(preds["color"]) > 0.5).float()
    neck = (torch.sigmoid(preds["neck"]) > 0.5).float()
    sleeve = (torch.sigmoid(preds["sleeve"]) > 0.5).float()
    pattern = (torch.sigmoid(preds["pattern"]) > 0.5).float()

    return dict(
        gender=gender,
        category=category,
        sub_category=sub_category,
        type_idx=type_idx,
        color=color,
        neck=neck,
        sleeve=sleeve,
        pattern=pattern,
    )


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

@torch.no_grad()
def run_inference(
    image_folder: Path,
    output_path: Path,
    phase2_checkpoint: str = "checkpoints/phase2/best.pt",
    phase3_checkpoint: str = "checkpoints/phase3/best.pt",
    anchor_json: str = "anchor_items.json",
    excel_path: str = "MS_Model.xlsx",
    backbone_name: str = "google/siglip-base-patch16-224",
    batch_size: int = 16,
    multi_label_threshold: float = 0.5,
    thresholds_json: str = "multi_label_thresholds.json",
    device: torch.device | None = None,
    color_checkpoint: str = "checkpoints/color/best.pt",
    color_bg: str = "auto",
    legacy_color: bool = False,
):
    if device is None:
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device: {device}")

    # ---- 1. Scan images ----
    images = scan_images(image_folder)
    if not images:
        print(f"No images found in {image_folder}")
        return
    print(f"Found {len(images)} images in {image_folder}")

    # ---- 2. Build taxonomy ----
    taxonomy, _ = build_taxonomy(Path(anchor_json), Path(excel_path))

    # ---- 3. Load Phase 2 model ----
    print("Loading Phase 2 model …")
    phase2_cfg = Phase2Config()
    model_p2 = MagicEyePhase2(
        taxonomy=taxonomy,
        backbone_name=backbone_name,
        embedding_dim=phase2_cfg.embedding_dim,
        hidden_dim=phase2_cfg.hidden_dim,
        hard_head_hidden_dim=phase2_cfg.hard_head_hidden_dim,
        dropout=phase2_cfg.dropout,
        unfreeze_layers=phase2_cfg.unfreeze_layers,
    )
    ckpt_p2 = torch.load(phase2_checkpoint, map_location="cpu")
    model_p2.load_state_dict(ckpt_p2["model_state_dict"])
    model_p2.to(device).eval()
    print(f"  Phase 2 loaded (epoch {ckpt_p2['epoch']}, "
          f"val_raw={ckpt_p2.get('best_val_raw', '?')})")

    # ---- 4. Load Phase 3 model ----
    print("Loading Phase 3 model …")
    phase3_cfg = Phase3Config()
    model_p3 = TextEmbeddingGenerator(
        taxonomy=taxonomy,
        embedding_dim=phase3_cfg.embedding_dim,
        attr_dim=phase3_cfg.attr_embedding_dim,
        hidden_dim=phase3_cfg.hidden_dim,
        num_hidden_layers=phase3_cfg.num_hidden_layers,
        dropout=phase3_cfg.dropout,
    )
    ckpt_p3 = torch.load(phase3_checkpoint, map_location="cpu")
    model_p3.load_state_dict(ckpt_p3["model_state_dict"])
    model_p3.to(device).eval()
    print(f"  Phase 3 loaded (epoch {ckpt_p3['epoch']}, "
          f"val_loss={ckpt_p3.get('best_val_loss', '?'):.4f})")

    # ---- 4b. Colour model ----
    color_predictor = None
    if not legacy_color and Path(color_checkpoint).exists():
        print(f"Loading ColorNet from {color_checkpoint} (background mode: {color_bg}) …")
        color_predictor = ColorPredictor(color_checkpoint, device=device, bg_mode=color_bg)
    else:
        print("ColorNet not used — colour from the Phase 2 head (legacy)")

    # ---- 5. Image preprocessing ----
    from transformers import AutoImageProcessor
    img_proc = AutoImageProcessor.from_pretrained(backbone_name)
    transform = build_val_transform(img_proc.image_mean, img_proc.image_std, 224)
    print(f"  Preprocessing: mean={img_proc.image_mean}, std={img_proc.image_std}")

    # ---- 6. Reverse label maps ----
    gender_r = invert_map(taxonomy.gender_map)
    category_r = invert_map(taxonomy.category_map)
    sub_category_r = invert_map(taxonomy.sub_category_map)
    type_r = invert_map(taxonomy.type_map)
    color_r = invert_map(taxonomy.color_map)
    neck_r = invert_map(taxonomy.neck_map)
    sleeve_r = invert_map(taxonomy.sleeve_map)
    pattern_r = invert_map(taxonomy.pattern_map)

    # ---- 7. Load per-class thresholds (if available) ----
    thresholds_path = Path(thresholds_json)
    pct_color = load_per_class_thresholds(thresholds_path, "color", taxonomy.color_map)
    pct_neck = load_per_class_thresholds(thresholds_path, "neck", taxonomy.neck_map)
    pct_sleeve = load_per_class_thresholds(thresholds_path, "sleeve", taxonomy.sleeve_map)
    pct_pattern = load_per_class_thresholds(thresholds_path, "pattern", taxonomy.pattern_map)
    if pct_color is not None:
        print(f"Using per-class thresholds from {thresholds_path}")
    else:
        print(f"No per-class thresholds found, using fixed threshold={multi_label_threshold}")

    # ---- 8. Process images in batches ----
    # (anchor_text_embs loading removed — original_text is now
    #  generated from predicted attributes via build_description)
    results: List[dict] = []
    image_id = 1

    for batch_start in tqdm(range(0, len(images), batch_size), desc="Inference"):
        batch_paths = images[batch_start: batch_start + batch_size]

        # Load & transform images
        pixel_batch = []
        valid_paths = []
        for p in batch_paths:
            try:
                img = load_image_rgb(p)
                pixel_batch.append(transform(img))
                valid_paths.append(p)
            except Exception as e:
                print(f"  ⚠ Skipping {p.name}: {e}")

        if not pixel_batch:
            continue

        pixel_values = torch.stack(pixel_batch).to(device)  # [B, 3, 224, 224]

        # --- Phase 2: backbone → embedding + classification ---
        vision_output = model_p2.backbone(pixel_values=pixel_values)
        visual_emb = vision_output.pooler_output               # [B, 768]
        visual_emb = F.normalize(visual_emb, p=2, dim=-1)

        preds = model_p2.classifier(visual_emb)

        # --- Decode labels ---
        genders = decode_single_label(preds["gender"], gender_r)
        categories = decode_single_label(preds["category"], category_r)
        sub_categories = decode_single_label(preds["sub_category"], sub_category_r)
        types = decode_single_label(preds["type"], type_r)
        if color_predictor is not None:
            colors = color_predictor.predict(valid_paths)
            color_override = colors_to_multihot(colors, taxonomy, device)
        else:
            colors = decode_multi_label(preds["color"], color_r, multi_label_threshold, per_class_thresholds=pct_color, return_confidence=True)
            color_override = None
        necks = decode_multi_label(preds["neck"], neck_r, multi_label_threshold, per_class_thresholds=pct_neck)
        sleeves = decode_multi_label(preds["sleeve"], sleeve_r, multi_label_threshold, per_class_thresholds=pct_sleeve)
        patterns = decode_multi_label(preds["pattern"], pattern_r, multi_label_threshold, per_class_thresholds=pct_pattern)

        # --- Phase 3: generate text embeddings ---
        p3_inputs = predictions_to_phase3_inputs(preds, taxonomy, device, color_override=color_override)
        text_emb = model_p3(
            visual_emb=visual_emb,
            **p3_inputs,
        )  # [B, 768]

        # --- Collect results ---
        visual_emb_cpu = visual_emb.cpu()
        text_emb_cpu = text_emb.cpu()

        for i, path in enumerate(valid_paths):
            results.append({
                "image_id": image_id,
                "image_name": path.name,
                "original_text": build_description(
                    type_=types[i],
                    gender=genders[i],
                    category=categories[i],
                    sub_category=sub_categories[i],
                    color=colors[i],
                    neck=necks[i],
                    sleeve=sleeves[i],
                    pattern=patterns[i],
                ),
                "type": types[i],
                "gender": genders[i],
                "category": categories[i],
                "sub_category": sub_categories[i],
                "color": colors[i],
                "neck": necks[i],
                "sleeve": sleeves[i],
                "pattern": patterns[i],
                "visual_embedding": visual_emb_cpu[i].tolist(),
                "text_embedding": text_emb_cpu[i].tolist(),
            })
            image_id += 1

    # ---- 9. Write output ----
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False)
    print(f"\n✓ Wrote {len(results)} items to {output_path}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Magic Eye — Inference Pipeline",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("image_folder", type=str,
                        help="Path to folder containing wardrobe images")
    parser.add_argument("-o", "--output", type=str, default=None,
                        help="Output path for wardrobe_index.json "
                             "(default: <image_folder>/wardrobe_index.json)")
    parser.add_argument("--phase2-checkpoint", type=str,
                        default="checkpoints/phase2/best.pt")
    parser.add_argument("--phase3-checkpoint", type=str,
                        default="checkpoints/phase3/best.pt")
    parser.add_argument("--anchor-json", type=str, default="anchor_items.json")
    parser.add_argument("--excel-path", type=str, default="MS_Model.xlsx")
    parser.add_argument("--backbone", type=str,
                        default="google/siglip-base-patch16-224")
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--threshold", type=float, default=0.5,
                        help="Multi-label sigmoid threshold (fallback if no per-class thresholds)")
    parser.add_argument("--thresholds-json", type=str, default="multi_label_thresholds.json",
                        help="Per-class threshold JSON from tune_thresholds.py")
    parser.add_argument("--cpu", action="store_true",
                        help="Force CPU inference")
    parser.add_argument("--color-checkpoint", type=str, default="checkpoints/color/best.pt",
                        help="ColorNet checkpoint (dedicated colour model)")
    parser.add_argument("--color-bg", type=str, default="auto",
                        choices=["auto", "always", "never", "ensemble"],
                        help="Background handling for colour: auto = plain background → photo as is, "
                             "otherwise average of the photo and its rembg cut-out (ensemble)")
    parser.add_argument("--legacy-color", action="store_true",
                        help="Use the old Phase 2 colour head instead of ColorNet")
    args = parser.parse_args()

    image_folder = Path(args.image_folder)
    if not image_folder.is_dir():
        print(f"Error: {image_folder} is not a directory")
        sys.exit(1)

    output = Path(args.output) if args.output else image_folder / "wardrobe_index.json"
    device = torch.device("cpu") if args.cpu else None

    run_inference(
        image_folder=image_folder,
        output_path=output,
        phase2_checkpoint=args.phase2_checkpoint,
        phase3_checkpoint=args.phase3_checkpoint,
        anchor_json=args.anchor_json,
        excel_path=args.excel_path,
        backbone_name=args.backbone,
        batch_size=args.batch_size,
        multi_label_threshold=args.threshold,
        thresholds_json=args.thresholds_json,
        device=device,
        color_checkpoint=args.color_checkpoint,
        color_bg=args.color_bg,
        legacy_color=args.legacy_color,
    )


if __name__ == "__main__":
    main()
