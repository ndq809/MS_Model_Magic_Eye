"""
Phase 1 Dataset — pre-computed visual embeddings + classification labels.
"""

from pathlib import Path
from typing import Dict, List, Tuple

import torch
from torch.utils.data import Dataset, DataLoader, random_split

from .taxonomy import TaxonomyInfo


# ---------------------------------------------------------------------------
# Dataset
# ---------------------------------------------------------------------------

class Phase1Dataset(Dataset):
    """
    Each sample provides:
      - embedding         : [768]  visual embedding
      - label_<head>      : scalar  index for single-label heads
      - multi_<head>      : [C]    binary vector for multi-label heads
      - score_<name>      : scalar  auxiliary regression target
      - mask_<name>       : scalar  bool — True when score is valid
    """

    def __init__(
        self,
        embeddings: torch.Tensor,
        single_labels: Dict[str, torch.Tensor],
        multi_labels: Dict[str, torch.Tensor],
        aux_scores: Dict[str, torch.Tensor],
        score_masks: Dict[str, torch.Tensor],
    ):
        self.embeddings = embeddings
        self.single_labels = single_labels
        self.multi_labels = multi_labels
        self.aux_scores = aux_scores
        self.score_masks = score_masks

    def __len__(self) -> int:
        return self.embeddings.shape[0]

    def __getitem__(self, idx: int) -> Dict[str, torch.Tensor]:
        sample: Dict[str, torch.Tensor] = {"embedding": self.embeddings[idx]}
        for name, t in self.single_labels.items():
            sample[f"label_{name}"] = t[idx]
        for name, t in self.multi_labels.items():
            sample[f"multi_{name}"] = t[idx]
        for name, t in self.aux_scores.items():
            sample[f"score_{name}"] = t[idx]
        for name, t in self.score_masks.items():
            sample[f"mask_{name}"] = t[idx]
        return sample


# ---------------------------------------------------------------------------
# Data preparation
# ---------------------------------------------------------------------------

def prepare_phase1_data(
    items: List[dict],
    taxonomy: TaxonomyInfo,
    visual_embeddings_path: Path,
) -> Phase1Dataset:
    """Load visual embeddings, align with items, encode all targets."""
    print("Preparing Phase 1 data …")

    visual_embs = torch.load(str(visual_embeddings_path), map_location="cpu")
    print(f"  Loaded {len(visual_embs)} visual embeddings")

    # Align — keep only items whose image_link exists in embeddings
    aligned_idx: List[int] = []
    aligned_emb: List[torch.Tensor] = []
    skipped = 0

    for i, item in enumerate(items):
        key = item["image_link"]
        if key in visual_embs:
            aligned_idx.append(i)
            aligned_emb.append(visual_embs[key])
        else:
            skipped += 1

    del visual_embs

    # Filter out items missing required single-label fields
    required_fields = ("gender", "category", "sub_category", "type")
    valid_positions: List[int] = []
    valid_embs: List[torch.Tensor] = []
    dropped_labels = 0

    for pos, emb in zip(aligned_idx, aligned_emb):
        item = items[pos]
        if all(
            item[f] and item[f] in getattr(taxonomy, f"{f}_map")
            for f in required_fields
        ):
            valid_positions.append(pos)
            valid_embs.append(emb)
        else:
            dropped_labels += 1

    del aligned_idx, aligned_emb
    print(f"  Aligned: {len(valid_positions)} | skipped(no emb): {skipped} | dropped(missing label): {dropped_labels}")

    embeddings = torch.stack(valid_embs)
    del valid_embs
    N = len(valid_positions)

    # ---- Single-label tensors ----
    single_labels: Dict[str, torch.Tensor] = {}
    for name in required_fields:
        label_map = getattr(taxonomy, f"{name}_map")
        tensor = torch.empty(N, dtype=torch.long)
        for j, pos in enumerate(valid_positions):
            tensor[j] = label_map[items[pos][name]]
        single_labels[name] = tensor

    # ---- Multi-label tensors ----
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

    # ---- Auxiliary score tensors ----
    # All scores in Excel are [-5, 5]; normalize to [0, 1] for stable MSE
    def _norm(v: float) -> float:
        return (v + 5.0) / 10.0

    aux_scores: Dict[str, torch.Tensor] = {}
    score_masks: Dict[str, torch.Tensor] = {}

    # Type scores (T_type_score, W_type_score)
    type_t = torch.zeros(N)
    type_w = torch.zeros(N)
    type_mask = torch.zeros(N, dtype=torch.bool)
    for j, pos in enumerate(valid_positions):
        typ = items[pos]["type"]
        if typ in taxonomy.type_scores:
            ts, ws = taxonomy.type_scores[typ]
            type_t[j] = _norm(ts)
            type_w[j] = _norm(ws)
            type_mask[j] = True
    aux_scores["type_t"] = type_t
    aux_scores["type_w"] = type_w
    score_masks["type"] = type_mask

    # Neck coverage (mean of list)
    neck_cov = torch.zeros(N)
    neck_mask = torch.zeros(N, dtype=torch.bool)
    for j, pos in enumerate(valid_positions):
        vals = items[pos]["neck"]
        scores = [_norm(taxonomy.neck_scores[v]) for v in vals if v in taxonomy.neck_scores]
        if scores:
            neck_cov[j] = sum(scores) / len(scores)
            neck_mask[j] = True
    aux_scores["neck_coverage"] = neck_cov
    score_masks["neck"] = neck_mask

    # Sleeve coverage
    sleeve_cov = torch.zeros(N)
    sleeve_mask = torch.zeros(N, dtype=torch.bool)
    for j, pos in enumerate(valid_positions):
        vals = items[pos]["sleeve"]
        scores = [_norm(taxonomy.sleeve_scores[v]) for v in vals if v in taxonomy.sleeve_scores]
        if scores:
            sleeve_cov[j] = sum(scores) / len(scores)
            sleeve_mask[j] = True
    aux_scores["sleeve_coverage"] = sleeve_cov
    score_masks["sleeve"] = sleeve_mask

    # Color dirt score
    color_dirt = torch.zeros(N)
    color_mask = torch.zeros(N, dtype=torch.bool)
    for j, pos in enumerate(valid_positions):
        vals = items[pos]["color"]
        scores = [_norm(taxonomy.color_scores[v]) for v in vals if v in taxonomy.color_scores]
        if scores:
            color_dirt[j] = sum(scores) / len(scores)
            color_mask[j] = True
    aux_scores["color_dirt"] = color_dirt
    score_masks["color"] = color_mask

    print(
        f"  Score coverage: type={type_mask.sum().item()} neck={neck_mask.sum().item()} "
        f"sleeve={sleeve_mask.sum().item()} color={color_mask.sum().item()}"
    )

    dataset = Phase1Dataset(embeddings, single_labels, multi_labels, aux_scores, score_masks)
    print(f"  Dataset ready: {len(dataset)} samples")
    return dataset


# ---------------------------------------------------------------------------
# DataLoader factory
# ---------------------------------------------------------------------------

def create_phase1_dataloaders(
    dataset: Phase1Dataset,
    val_split: float = 0.1,
    batch_size: int = 512,
    seed: int = 42,
    num_workers: int = 0,
) -> Tuple[DataLoader, DataLoader]:
    n_val = int(len(dataset) * val_split)
    n_train = len(dataset) - n_val

    gen = torch.Generator().manual_seed(seed)
    train_ds, val_ds = random_split(dataset, [n_train, n_val], generator=gen)

    train_loader = DataLoader(
        train_ds,
        batch_size=batch_size,
        shuffle=True,
        num_workers=num_workers,
        pin_memory=True,
    )
    val_loader = DataLoader(
        val_ds,
        batch_size=batch_size,
        shuffle=False,
        num_workers=num_workers,
        pin_memory=True,
    )

    print(f"  Train: {n_train} | Val: {n_val}")
    return train_loader, val_loader
