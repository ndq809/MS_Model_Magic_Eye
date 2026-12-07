"""
Phase 2 Dataset — loads images from disk with augmentation + classification labels.
"""

import random
from pathlib import Path
from typing import Dict, List, Tuple

import torch
from PIL import Image
from torch.utils.data import Dataset, DataLoader, Sampler
from torchvision import transforms as T

from .taxonomy import TaxonomyInfo


# ---------------------------------------------------------------------------
# Image resolution
# ---------------------------------------------------------------------------

def resolve_image_path(workspace: Path, raw_link: str):
    """Resolve image_link field to an actual file on disk."""
    if not raw_link:
        return None
    normalized = raw_link.replace("\\", "/").strip()
    direct = workspace / normalized
    if direct.is_file():
        return direct
    basename = Path(normalized).name
    fallback = workspace / "anchor_items" / basename
    if fallback.is_file():
        return fallback
    return None


# ---------------------------------------------------------------------------
# Transforms
# ---------------------------------------------------------------------------

def build_transforms(
    image_mean: list,
    image_std: list,
    image_size: int = 224,
) -> Tuple[T.Compose, T.Compose]:
    """Build (train_transform, val_transform) using SigLIP normalization."""
    train_tf = T.Compose([
        T.RandomResizedCrop(image_size, scale=(0.8, 1.0),
                            interpolation=T.InterpolationMode.BICUBIC),
        T.RandomHorizontalFlip(),
        T.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.1, hue=0.05),
        T.ToTensor(),
        T.Normalize(image_mean, image_std),
    ])
    val_tf = T.Compose([
        T.Resize((image_size, image_size),
                 interpolation=T.InterpolationMode.BICUBIC),
        T.ToTensor(),
        T.Normalize(image_mean, image_std),
    ])
    return train_tf, val_tf


# ---------------------------------------------------------------------------
# Dataset
# ---------------------------------------------------------------------------

class Phase2Dataset(Dataset):
    """
    Each sample provides:
      - pixel_values      : [3, 224, 224]  preprocessed image
      - label_<head>      : scalar  index for single-label heads
      - multi_<head>      : [C]    binary vector for multi-label heads
      - score_<name>      : scalar  auxiliary regression target
      - mask_<name>       : scalar  bool — True when score is valid
    """

    def __init__(
        self,
        image_paths: List[Path],
        labels: Dict[str, torch.Tensor],
        indices: List[int],
        transform: T.Compose,
    ):
        self.image_paths = image_paths
        self.labels = labels
        self.indices = indices
        self.transform = transform

    def __len__(self) -> int:
        return len(self.indices)

    def __getitem__(self, idx: int) -> Dict[str, torch.Tensor]:
        real_idx = self.indices[idx]
        for attempt in range(3):
            load_idx = real_idx if attempt == 0 else self.indices[random.randint(0, len(self.indices) - 1)]
            try:
                img = Image.open(self.image_paths[load_idx]).convert("RGB")
                pixel_values = self.transform(img)
                break
            except Exception:
                if attempt == 2:
                    pixel_values = torch.zeros(3, 224, 224)
                    load_idx = real_idx

        sample: Dict[str, torch.Tensor] = {"pixel_values": pixel_values}
        for key, tensor in self.labels.items():
            sample[key] = tensor[load_idx]
        return sample


# ---------------------------------------------------------------------------
# Data preparation
# ---------------------------------------------------------------------------

def prepare_phase2_data(
    items: List[dict],
    taxonomy: TaxonomyInfo,
    workspace: Path,
) -> Tuple[List[Path], Dict[str, torch.Tensor]]:
    """Resolve images, filter valid items, encode all labels."""
    print("Preparing Phase 2 data …")

    image_paths: List[Path] = []
    valid_positions: List[int] = []
    skipped_img = 0
    skipped_label = 0

    required_fields = ("gender", "category", "sub_category", "type")

    for i, item in enumerate(items):
        path = resolve_image_path(workspace, item.get("image_link", ""))
        if path is None:
            skipped_img += 1
            continue
        if not all(
            item[f] and item[f] in getattr(taxonomy, f"{f}_map")
            for f in required_fields
        ):
            skipped_label += 1
            continue
        valid_positions.append(i)
        image_paths.append(path)

    N = len(valid_positions)
    print(f"  Valid: {N} | skipped(no image): {skipped_img} | skipped(missing label): {skipped_label}")

    # ---- Encode labels (same encoding as Phase 1) ----
    labels: Dict[str, torch.Tensor] = {}

    # Single-label
    for name in required_fields:
        label_map = getattr(taxonomy, f"{name}_map")
        tensor = torch.empty(N, dtype=torch.long)
        for j, pos in enumerate(valid_positions):
            tensor[j] = label_map[items[pos][name]]
        labels[f"label_{name}"] = tensor

    # Multi-label
    multi_fields = [
        ("color", taxonomy.color_map),
        ("neck", taxonomy.neck_map),
        ("sleeve", taxonomy.sleeve_map),
        ("pattern", taxonomy.pattern_map),
    ]
    for name, label_map in multi_fields:
        n_cls = len(label_map)
        tensor = torch.zeros(N, n_cls)
        for j, pos in enumerate(valid_positions):
            for v in items[pos][name]:
                if v in label_map:
                    tensor[j, label_map[v]] = 1.0
        labels[f"multi_{name}"] = tensor

    # Auxiliary scores (normalized [-5,5] → [0,1])
    def _norm(v: float) -> float:
        return (v + 5.0) / 10.0

    # type scores [T, W]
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
    labels["score_type_t"] = type_t
    labels["score_type_w"] = type_w
    labels["mask_type"] = type_mask

    # neck coverage
    neck_cov = torch.zeros(N)
    neck_mask = torch.zeros(N, dtype=torch.bool)
    for j, pos in enumerate(valid_positions):
        vals = items[pos]["neck"]
        scores = [_norm(taxonomy.neck_scores[v]) for v in vals if v in taxonomy.neck_scores]
        if scores:
            neck_cov[j] = sum(scores) / len(scores)
            neck_mask[j] = True
    labels["score_neck_coverage"] = neck_cov
    labels["mask_neck"] = neck_mask

    # sleeve coverage
    sleeve_cov = torch.zeros(N)
    sleeve_mask = torch.zeros(N, dtype=torch.bool)
    for j, pos in enumerate(valid_positions):
        vals = items[pos]["sleeve"]
        scores = [_norm(taxonomy.sleeve_scores[v]) for v in vals if v in taxonomy.sleeve_scores]
        if scores:
            sleeve_cov[j] = sum(scores) / len(scores)
            sleeve_mask[j] = True
    labels["score_sleeve_coverage"] = sleeve_cov
    labels["mask_sleeve"] = sleeve_mask

    # color dirt
    color_dirt = torch.zeros(N)
    color_mask = torch.zeros(N, dtype=torch.bool)
    for j, pos in enumerate(valid_positions):
        vals = items[pos]["color"]
        scores = [_norm(taxonomy.color_scores[v]) for v in vals if v in taxonomy.color_scores]
        if scores:
            color_dirt[j] = sum(scores) / len(scores)
            color_mask[j] = True
    labels["score_color_dirt"] = color_dirt
    labels["mask_color"] = color_mask

    print(
        f"  Score coverage: type={type_mask.sum().item()} neck={neck_mask.sum().item()} "
        f"sleeve={sleeve_mask.sum().item()} color={color_mask.sum().item()}"
    )
    print(f"  Dataset ready: {N} samples")
    return image_paths, labels


# ---------------------------------------------------------------------------
# DataLoader factory
# ---------------------------------------------------------------------------

class EpochSubsetSampler(Sampler):
    """Randomly sample a fixed-size subset each epoch. Call reshuffle() between epochs."""

    def __init__(self, dataset_len: int, subset_size: int):
        self.dataset_len = dataset_len
        self.subset_size = min(subset_size, dataset_len)
        self._indices = self._sample()

    def _sample(self) -> List[int]:
        return random.sample(range(self.dataset_len), self.subset_size)

    def reshuffle(self):
        self._indices = self._sample()

    def __iter__(self):
        return iter(self._indices)

    def __len__(self) -> int:
        return self.subset_size


def create_phase2_dataloaders(
    image_paths: List[Path],
    labels: Dict[str, torch.Tensor],
    train_transform: T.Compose,
    val_transform: T.Compose,
    val_split: float = 0.1,
    batch_size: int = 128,
    seed: int = 42,
    num_workers: int = 4,
    train_subset_per_epoch: int = 0,
    val_subset: int = 0,
) -> Tuple[DataLoader, DataLoader]:
    """Create train/val dataloaders with different transforms."""
    N = len(image_paths)
    n_val = int(N * val_split)
    n_train = N - n_val

    gen = torch.Generator().manual_seed(seed)
    perm = torch.randperm(N, generator=gen).tolist()
    train_indices = perm[:n_train]
    val_indices = perm[n_train:]

    # Optionally subsample val set (fixed seed for reproducibility)
    if val_subset > 0 and val_subset < len(val_indices):
        rng = random.Random(seed)
        val_indices = rng.sample(val_indices, val_subset)
        print(f"  Val subsampling: {val_subset} of {n_val} val images (fixed)")

    train_ds = Phase2Dataset(image_paths, labels, train_indices, train_transform)
    val_ds = Phase2Dataset(image_paths, labels, val_indices, val_transform)

    pw = num_workers > 0

    # Epoch subsampling: randomly pick train_subset_per_epoch images each epoch
    train_sampler = None
    shuffle = True
    if train_subset_per_epoch > 0 and train_subset_per_epoch < n_train:
        train_sampler = EpochSubsetSampler(n_train, train_subset_per_epoch)
        shuffle = False
        print(f"  Epoch subsampling: {train_subset_per_epoch} of {n_train} train images per epoch")

    train_loader = DataLoader(
        train_ds,
        batch_size=batch_size,
        shuffle=shuffle,
        sampler=train_sampler,
        num_workers=num_workers,
        pin_memory=True,
        persistent_workers=pw,
        drop_last=True,
    )
    val_loader = DataLoader(
        val_ds,
        batch_size=batch_size,
        shuffle=False,
        num_workers=num_workers,
        pin_memory=True,
        persistent_workers=pw,
    )

    print(f"  Train: {len(train_ds)} | Val: {len(val_ds)}")
    return train_loader, val_loader
