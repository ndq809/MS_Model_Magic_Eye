"""
Phase 3 Dataset — pre-computed visual embeddings + classification labels
                   + target text embeddings.

Reuses Phase 1 label encoding. Adds text embedding alignment via metadata.
"""

import json
from pathlib import Path
from typing import Dict, List, Tuple

import torch
from torch.utils.data import Dataset, DataLoader, random_split

from .taxonomy import TaxonomyInfo


class Phase3Dataset(Dataset):
    """
    Each sample provides:
      - visual_emb     : [768]  pre-computed visual embedding
      - text_emb       : [768]  target text embedding (ground truth)
      - label_<head>   : scalar  single-label index
      - multi_<head>   : [C]    multi-label binary vector
    """

    def __init__(
        self,
        visual_embeddings: torch.Tensor,
        text_embeddings: torch.Tensor,
        single_labels: Dict[str, torch.Tensor],
        multi_labels: Dict[str, torch.Tensor],
    ):
        self.visual_embeddings = visual_embeddings
        self.text_embeddings = text_embeddings
        self.single_labels = single_labels
        self.multi_labels = multi_labels

    def __len__(self) -> int:
        return self.visual_embeddings.shape[0]

    def __getitem__(self, idx: int) -> Dict[str, torch.Tensor]:
        sample = {
            "visual_emb": self.visual_embeddings[idx],
            "text_emb": self.text_embeddings[idx],
        }
        for name, t in self.single_labels.items():
            sample[f"label_{name}"] = t[idx]
        for name, t in self.multi_labels.items():
            sample[f"multi_{name}"] = t[idx]
        return sample


def prepare_phase3_data(
    items: List[dict],
    taxonomy: TaxonomyInfo,
    visual_embeddings_path: Path,
    text_embeddings_path: Path,
    text_metadata_path: Path,
) -> Phase3Dataset:
    """
    Load visual embeddings, text embeddings, and labels.
    Align all three sources by image_id.
    """
    print("Preparing Phase 3 data …")

    # --- Load visual embeddings (dict: image_link → tensor) ---
    visual_embs = torch.load(str(visual_embeddings_path), map_location="cpu")
    print(f"  Loaded {len(visual_embs)} visual embeddings")

    # --- Load text embeddings (tensor [N, 768]) + metadata ---
    text_emb_tensor = torch.load(str(text_embeddings_path), map_location="cpu")
    with open(str(text_metadata_path), "r", encoding="utf-8") as f:
        text_meta = json.load(f)
    text_image_ids = text_meta["image_ids"]
    print(f"  Loaded {text_emb_tensor.shape[0]} text embeddings (dim={text_emb_tensor.shape[1]})")

    # Build text embedding lookup: image_id (str) → row index
    text_id_to_row = {str(img_id): i for i, img_id in enumerate(text_image_ids)}

    # --- Align: keep items that have both visual emb AND text emb AND valid labels ---
    required_fields = ("gender", "category", "sub_category", "type")

    valid_vis_embs: List[torch.Tensor] = []
    valid_txt_embs: List[torch.Tensor] = []
    valid_positions: List[int] = []
    skipped_no_vis = 0
    skipped_no_txt = 0
    skipped_no_label = 0

    for i, item in enumerate(items):
        # Check visual embedding
        key = item["image_link"]
        if key not in visual_embs:
            skipped_no_vis += 1
            continue

        # Check text embedding
        img_id = str(item["image_id"])
        if img_id not in text_id_to_row:
            skipped_no_txt += 1
            continue

        # Check required single-label fields
        if not all(
            item[f] and item[f] in getattr(taxonomy, f"{f}_map")
            for f in required_fields
        ):
            skipped_no_label += 1
            continue

        valid_vis_embs.append(visual_embs[key])
        valid_txt_embs.append(text_emb_tensor[text_id_to_row[img_id]])
        valid_positions.append(i)

    del visual_embs, text_emb_tensor, text_id_to_row

    print(
        f"  Aligned: {len(valid_positions)} | "
        f"skipped(no vis): {skipped_no_vis} | "
        f"skipped(no txt): {skipped_no_txt} | "
        f"skipped(no label): {skipped_no_label}"
    )

    visual_embeddings = torch.stack(valid_vis_embs)
    text_embeddings = torch.stack(valid_txt_embs)
    del valid_vis_embs, valid_txt_embs
    N = len(valid_positions)

    # --- Single-label tensors ---
    single_labels: Dict[str, torch.Tensor] = {}
    for name in required_fields:
        label_map = getattr(taxonomy, f"{name}_map")
        tensor = torch.empty(N, dtype=torch.long)
        for j, pos in enumerate(valid_positions):
            tensor[j] = label_map[items[pos][name]]
        single_labels[name] = tensor

    # --- Multi-label tensors ---
    multi_label_fields = [
        ("color", taxonomy.color_map),
        ("neck", taxonomy.neck_map),
        ("sleeve", taxonomy.sleeve_map),
        ("pattern", taxonomy.pattern_map),
    ]
    multi_labels: Dict[str, torch.Tensor] = {}
    for name, label_map in multi_label_fields:
        n_cls = len(label_map)
        tensor = torch.zeros(N, n_cls)
        for j, pos in enumerate(valid_positions):
            for v in items[pos][name]:
                if v in label_map:
                    tensor[j, label_map[v]] = 1.0
        multi_labels[name] = tensor

    dataset = Phase3Dataset(visual_embeddings, text_embeddings, single_labels, multi_labels)
    print(f"  Dataset ready: {len(dataset)} samples")
    return dataset


def create_phase3_dataloaders(
    dataset: Phase3Dataset,
    val_split: float = 0.1,
    batch_size: int = 512,
    seed: int = 42,
    num_workers: int = 0,
) -> Tuple[DataLoader, DataLoader]:
    n_val = int(len(dataset) * val_split)
    n_train = len(dataset) - n_val

    gen = torch.Generator().manual_seed(seed)
    train_ds, val_ds = random_split(dataset, [n_train, n_val], generator=gen)

    pw = num_workers > 0
    train_loader = DataLoader(
        train_ds,
        batch_size=batch_size,
        shuffle=True,
        num_workers=num_workers,
        pin_memory=True,
        persistent_workers=pw,
    )
    val_loader = DataLoader(
        val_ds,
        batch_size=batch_size,
        shuffle=False,
        num_workers=num_workers,
        pin_memory=True,
        persistent_workers=pw,
    )

    print(f"  Train: {n_train} | Val: {n_val}")
    return train_loader, val_loader
