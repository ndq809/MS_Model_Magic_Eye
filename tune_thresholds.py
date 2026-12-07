"""
Per-class threshold tuning for multi-label heads.

Runs the Phase 2 model on the validation set, collects sigmoid probabilities,
then sweeps thresholds per class to maximize F1. Saves optimal thresholds to
a JSON file that inference.py can load.
"""

import argparse
import json
from pathlib import Path
from typing import Dict, List

import torch
import torch.nn.functional as F
import numpy as np
from torch.utils.data import DataLoader
from tqdm.auto import tqdm
from transformers import AutoImageProcessor

from magic_eye.config import Phase2Config
from magic_eye.dataset_phase2 import (
    Phase2Dataset,
    build_transforms,
    prepare_phase2_data,
)
from magic_eye.losses import MULTI_HEADS
from magic_eye.model_phase2 import MagicEyePhase2
from magic_eye.taxonomy import build_taxonomy


def find_optimal_threshold(
    probs: np.ndarray,
    targets: np.ndarray,
    thresholds: np.ndarray,
) -> tuple:
    """Sweep thresholds for a single class, return (best_thresh, best_f1)."""
    best_f1, best_t = 0.0, 0.5
    for t in thresholds:
        preds = (probs >= t).astype(float)
        tp = (preds * targets).sum()
        fp = (preds * (1 - targets)).sum()
        fn = ((1 - preds) * targets).sum()
        prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        rec = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = 2 * prec * rec / (prec + rec) if (prec + rec) > 0 else 0.0
        if f1 > best_f1:
            best_f1 = f1
            best_t = t
    return float(best_t), float(best_f1)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--checkpoint", type=str, default="checkpoints/phase2/best.pt")
    parser.add_argument("--output", type=str, default="multi_label_thresholds.json")
    parser.add_argument("--val-subset", type=int, default=0, help="0 = use all val data")
    parser.add_argument("--batch-size", type=int, default=128)
    parser.add_argument("--num-workers", type=int, default=2)
    args = parser.parse_args()

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    config = Phase2Config()
    ws = Path(config.workspace)

    # 1. Build taxonomy & data
    taxonomy, items = build_taxonomy(ws / config.anchor_json, ws / config.excel_path)
    image_paths, labels = prepare_phase2_data(items, taxonomy, ws)
    del items

    # 2. Val split (same seed/split as training)
    N = len(image_paths)
    n_val = int(N * config.val_split)
    g = torch.Generator().manual_seed(config.seed)
    perm = torch.randperm(N, generator=g).tolist()
    val_indices = perm[:n_val]
    if args.val_subset > 0 and args.val_subset < len(val_indices):
        val_indices = val_indices[: args.val_subset]
    print(f"Val samples: {len(val_indices)}")

    # 3. Val dataloader
    img_proc = AutoImageProcessor.from_pretrained(config.backbone_name)
    _, val_tf = build_transforms(img_proc.image_mean, img_proc.image_std)
    val_ds = Phase2Dataset(image_paths, labels, val_indices, val_tf)
    val_loader = DataLoader(
        val_ds, batch_size=args.batch_size, shuffle=False,
        num_workers=args.num_workers, pin_memory=True,
    )

    # 4. Load model
    model = MagicEyePhase2(
        taxonomy,
        backbone_name=config.backbone_name,
        embedding_dim=config.embedding_dim,
        hidden_dim=config.hidden_dim,
        hard_head_hidden_dim=config.hard_head_hidden_dim,
        dropout=config.dropout,
        unfreeze_layers=config.unfreeze_layers,
    )
    ckpt = torch.load(args.checkpoint, map_location="cpu")
    model.load_state_dict(ckpt["model_state_dict"])
    print(f"Loaded checkpoint: epoch {ckpt['epoch']}")
    del ckpt
    model.to(device).eval()

    # 5. Collect predictions
    all_probs: Dict[str, List[torch.Tensor]] = {h: [] for h in MULTI_HEADS}
    all_targets: Dict[str, List[torch.Tensor]] = {h: [] for h in MULTI_HEADS}

    with torch.no_grad():
        for batch in tqdm(val_loader, desc="Collecting predictions"):
            pixels = batch["pixel_values"].to(device, non_blocking=True)
            with torch.amp.autocast("cuda", enabled=True):
                outputs = model(pixels)
            for head in MULTI_HEADS:
                probs = torch.sigmoid(outputs[head]).cpu()
                all_probs[head].append(probs)
                all_targets[head].append(batch[f"multi_{head}"])

    # 6. Find optimal thresholds
    sweep = np.arange(0.05, 0.95, 0.01)
    result = {}

    for head in MULTI_HEADS:
        probs_np = torch.cat(all_probs[head], dim=0).numpy()
        targets_np = torch.cat(all_targets[head], dim=0).numpy()
        head_map = getattr(taxonomy, f"{head}_map")
        idx2label = {v: k for k, v in head_map.items()}
        n_classes = len(head_map)

        head_thresholds = {}
        print(f"\n=== {head.upper()} ({n_classes} classes) ===")
        print(f"  {'Class':25s} {'Optimal':>8s} {'F1':>7s} {'vs 0.5':>7s}")
        print(f"  {'-'*50}")

        for c in range(n_classes):
            label = idx2label[c]
            n_pos = int(targets_np[:, c].sum())

            if n_pos < 5:
                # Too few positives to tune reliably
                head_thresholds[label] = 0.5
                print(f"  {label:25s} {'0.50':>8s} {'N/A':>7s} {'(skip)':>7s}  [{n_pos} pos]")
                continue

            best_t, best_f1 = find_optimal_threshold(probs_np[:, c], targets_np[:, c], sweep)

            # Also compute F1 at default 0.5
            preds_05 = (probs_np[:, c] >= 0.5).astype(float)
            tp05 = (preds_05 * targets_np[:, c]).sum()
            fp05 = (preds_05 * (1 - targets_np[:, c])).sum()
            fn05 = ((1 - preds_05) * targets_np[:, c]).sum()
            p05 = tp05 / (tp05 + fp05) if (tp05 + fp05) > 0 else 0
            r05 = tp05 / (tp05 + fn05) if (tp05 + fn05) > 0 else 0
            f1_05 = 2 * p05 * r05 / (p05 + r05) if (p05 + r05) > 0 else 0

            delta = best_f1 - f1_05
            marker = " ★" if abs(delta) > 0.02 else ""
            head_thresholds[label] = best_t
            print(f"  {label:25s} {best_t:8.2f} {best_f1:7.3f} {delta:+7.3f}{marker}  [{n_pos} pos]")

        result[head] = head_thresholds

    # 7. Save
    output_path = Path(args.output)
    output_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"\n✓ Saved thresholds to {output_path}")

    # 8. Summary: overall F1 with tuned vs fixed
    print("\n=== Overall F1 comparison ===")
    for head in MULTI_HEADS:
        probs_np = torch.cat(all_probs[head], dim=0).numpy()
        targets_np = torch.cat(all_targets[head], dim=0).numpy()
        head_map = getattr(taxonomy, f"{head}_map")
        idx2label = {v: k for k, v in head_map.items()}

        # Fixed 0.5
        preds_fixed = (probs_np >= 0.5).astype(float)
        tp_f = (preds_fixed * targets_np).sum()
        fp_f = (preds_fixed * (1 - targets_np)).sum()
        fn_f = ((1 - preds_fixed) * targets_np).sum()
        p_f = tp_f / (tp_f + fp_f) if (tp_f + fp_f) > 0 else 0
        r_f = tp_f / (tp_f + fn_f) if (tp_f + fn_f) > 0 else 0
        f1_fixed = 2 * p_f * r_f / (p_f + r_f) if (p_f + r_f) > 0 else 0

        # Per-class tuned
        thresholds_vec = np.array([result[head][idx2label[c]] for c in range(len(head_map))])
        preds_tuned = (probs_np >= thresholds_vec[None, :]).astype(float)
        tp_t = (preds_tuned * targets_np).sum()
        fp_t = (preds_tuned * (1 - targets_np)).sum()
        fn_t = ((1 - preds_tuned) * targets_np).sum()
        p_t = tp_t / (tp_t + fp_t) if (tp_t + fp_t) > 0 else 0
        r_t = tp_t / (tp_t + fn_t) if (tp_t + fn_t) > 0 else 0
        f1_tuned = 2 * p_t * r_t / (p_t + r_t) if (p_t + r_t) > 0 else 0

        print(f"  {head:10s}: fixed@0.5 F1={f1_fixed:.4f} (P={p_f:.3f} R={r_f:.3f})"
              f"  →  tuned F1={f1_tuned:.4f} (P={p_t:.3f} R={r_t:.3f})"
              f"  Δ={f1_tuned - f1_fixed:+.4f}")


if __name__ == "__main__":
    main()
