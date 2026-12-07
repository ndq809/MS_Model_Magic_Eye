import argparse
import codecs
import json
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

import torch
from PIL import Image
from tqdm import tqdm
from transformers import AutoProcessor, SiglipModel

MODEL_NAME = "google/siglip-base-patch16-224"


def stream_anchor_items(anchor_json_path: Path) -> Iterable[dict]:
    with anchor_json_path.open("rb") as raw:
        start = raw.read(4)

    if start.startswith(codecs.BOM_UTF16_LE) or start.startswith(codecs.BOM_UTF16_BE):
        encoding = "utf-16"
    elif start.startswith(codecs.BOM_UTF8):
        encoding = "utf-8-sig"
    else:
        encoding = "utf-8"

    with anchor_json_path.open("r", encoding=encoding, errors="replace") as f:
        in_string = False
        escape = False
        depth = 0
        collecting = False
        obj_chars: List[str] = []

        while True:
            chunk = f.read(1024 * 1024)
            if not chunk:
                break

            for ch in chunk:
                if collecting:
                    obj_chars.append(ch)

                if in_string:
                    if escape:
                        escape = False
                    elif ch == "\\":
                        escape = True
                    elif ch == '"':
                        in_string = False
                    continue

                if ch == '"':
                    in_string = True
                    continue

                if ch == "{":
                    if depth == 0:
                        collecting = True
                        obj_chars = ["{"]
                    depth += 1
                    continue

                if ch == "}" and depth > 0:
                    depth -= 1
                    if depth == 0 and collecting:
                        obj_text = "".join(obj_chars)
                        collecting = False
                        obj_chars = []
                        try:
                            yield json.loads(obj_text)
                        except json.JSONDecodeError:
                            continue


def resolve_image_path(workspace: Path, raw_link: str) -> Optional[Path]:
    if not raw_link:
        return None

    normalized = raw_link.replace("\\", "/").strip()
    direct = workspace / normalized
    if direct.is_file():
        return direct

    # Existing data often stores image_link as images/<name> while files are under anchor_items/<name>.
    basename = Path(normalized).name
    fallback = workspace / "anchor_items" / basename
    if fallback.is_file():
        return fallback

    return None


def batched(seq: List, size: int):
    for i in range(0, len(seq), size):
        yield seq[i : i + size]


def l2_normalize(t: torch.Tensor) -> torch.Tensor:
    return torch.nn.functional.normalize(t, p=2, dim=-1)


def build_embeddings(
    workspace: Path,
    anchor_json: Path,
    visual_out_path: Path,
    text_out_path: Path,
    text_meta_out_path: Path,
    batch_size: int,
    max_items: Optional[int],
) -> None:
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")

    model = SiglipModel.from_pretrained(MODEL_NAME).to(device)
    processor = AutoProcessor.from_pretrained(MODEL_NAME)
    model.eval()

    visual_items: List[Tuple[str, Path]] = []
    text_items: List[Tuple[str, str]] = []
    missing_images = 0

    print("Scanning anchor_items.json...")
    for idx, item in enumerate(tqdm(stream_anchor_items(anchor_json), desc="scan", unit="item"), start=1):
        if max_items is not None and idx > max_items:
            break
        image_link = str(item.get("image_link", "")).strip()
        image_id = str(item.get("image_id", "")).strip()
        description = str(item.get("input_description", "")).strip()

        resolved = resolve_image_path(workspace, image_link)
        if resolved is not None:
            visual_items.append((image_link, resolved))
        else:
            missing_images += 1

        text_items.append((image_id, description))

    print(
        f"Scan done. visual_candidates={len(visual_items)} missing_images={missing_images} text_candidates={len(text_items)}"
    )

    visual_embeddings: Dict[str, torch.Tensor] = {}

    print("Building visual embeddings...")
    with torch.inference_mode():
        for batch in tqdm(batched(visual_items, batch_size), desc="visual", unit="batch"):
            links = [x[0] for x in batch]
            paths = [x[1] for x in batch]

            images = []
            valid_links = []
            for link, p in zip(links, paths):
                try:
                    with Image.open(p) as img:
                        images.append(img.convert("RGB"))
                        valid_links.append(link)
                except Exception:
                    continue

            if not images:
                continue

            inputs = processor(images=images, return_tensors="pt")
            inputs = {k: v.to(device) for k, v in inputs.items()}
            raw_feats = model.get_image_features(**inputs)
            feats = raw_feats if isinstance(raw_feats, torch.Tensor) else raw_feats.pooler_output
            feats = l2_normalize(feats).to("cpu", dtype=torch.float32)

            for link, emb in zip(valid_links, feats):
                visual_embeddings[link] = emb

    print(f"Visual embeddings built: {len(visual_embeddings)}")

    text_chunks: List[torch.Tensor] = []
    text_image_ids: List[str] = []

    print("Building text embeddings...")
    with torch.inference_mode():
        for batch in tqdm(batched(text_items, batch_size), desc="text", unit="batch"):
            ids = [x[0] for x in batch]
            texts = [x[1] for x in batch]

            inputs = processor(
                text=texts,
                return_tensors="pt",
                truncation=True,
                padding=True,
                max_length=64,
            )
            inputs = {k: v.to(device) for k, v in inputs.items()}
            raw_feats = model.get_text_features(**inputs)
            feats = raw_feats if isinstance(raw_feats, torch.Tensor) else raw_feats.pooler_output
            feats = l2_normalize(feats).to("cpu", dtype=torch.float32)

            text_chunks.append(feats)
            text_image_ids.extend(ids)

    text_embeddings = torch.cat(text_chunks, dim=0) if text_chunks else torch.empty((0, 768), dtype=torch.float32)

    visual_out_path.parent.mkdir(parents=True, exist_ok=True)
    print("Saving outputs...")
    torch.save(visual_embeddings, visual_out_path)
    torch.save(text_embeddings, text_out_path)

    text_meta = {
        "model_name": MODEL_NAME,
        "embedding_dim": 768,
        "num_items": len(text_image_ids),
        "source_text_field": "input_description",
        "source_image_field": "image_link",
        "image_ids": text_image_ids,
    }
    text_meta_out_path.write_text(json.dumps(text_meta, ensure_ascii=False, indent=2), encoding="utf-8")

    print("Done.")
    print(f"Saved visual embeddings: {visual_out_path} ({len(visual_embeddings)} items)")
    print(f"Saved text embeddings: {text_out_path} ({tuple(text_embeddings.shape)})")
    print(f"Saved text metadata: {text_meta_out_path}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Rebuild SigLIP visual/text embeddings from anchor_items.json")
    parser.add_argument("--workspace", type=Path, default=Path.cwd())
    parser.add_argument("--anchor-json", type=Path, default=Path("anchor_items.json"))
    parser.add_argument("--visual-out", type=Path, default=Path("embeddings_cache/visual_embeddings.pt"))
    parser.add_argument("--text-out", type=Path, default=Path("embeddings_cache/text_embeddings.pt"))
    parser.add_argument(
        "--text-meta-out",
        type=Path,
        default=Path("embeddings_cache/text_embeddings_metadata.json"),
    )
    parser.add_argument("--batch-size", type=int, default=64)
    parser.add_argument("--max-items", type=int, default=None)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    workspace = args.workspace.resolve()
    anchor_json = (workspace / args.anchor_json).resolve() if not args.anchor_json.is_absolute() else args.anchor_json
    visual_out = (workspace / args.visual_out).resolve() if not args.visual_out.is_absolute() else args.visual_out
    text_out = (workspace / args.text_out).resolve() if not args.text_out.is_absolute() else args.text_out
    text_meta_out = (
        (workspace / args.text_meta_out).resolve() if not args.text_meta_out.is_absolute() else args.text_meta_out
    )

    if not anchor_json.is_file():
        raise FileNotFoundError(f"anchor_items.json not found: {anchor_json}")

    build_embeddings(
        workspace=workspace,
        anchor_json=anchor_json,
        visual_out_path=visual_out,
        text_out_path=text_out,
        text_meta_out_path=text_meta_out,
        batch_size=args.batch_size,
        max_items=args.max_items,
    )


if __name__ == "__main__":
    main()
