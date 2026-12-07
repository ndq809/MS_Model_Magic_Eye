"""
Multi-task loss with uncertainty weighting (Kendall et al. 2018).
"""

import math
from typing import Dict, List, Optional

import torch
import torch.nn as nn
import torch.nn.functional as F

SINGLE_HEADS = ("gender", "category", "sub_category", "type")
MULTI_HEADS = ("color", "neck", "sleeve", "pattern")
# Uncertainty-weighted tasks: 4 single-label CE + 1 hierarchy = 5
NUM_LEARNED_TASKS = 5


def compute_pos_weights(
    items: List[dict],
    label_map: Dict[str, int],
    head_name: str,
    cap: float = 15.0,
) -> torch.Tensor:
    """Compute per-class pos_weight = min(sqrt(neg/pos), cap) for BCE."""
    num_classes = len(label_map)
    pos_counts = [0] * num_classes
    total = len(items)
    for item in items:
        vals = item.get(head_name, [])
        if isinstance(vals, list):
            for v in vals:
                if v in label_map:
                    pos_counts[label_map[v]] += 1
        elif isinstance(vals, str) and vals in label_map:
            pos_counts[label_map[vals]] += 1
    weights = []
    for pos in pos_counts:
        if pos > 0:
            ratio = (total - pos) / pos
            weights.append(min(math.sqrt(ratio), cap))
        else:
            weights.append(cap)
    return torch.tensor(weights, dtype=torch.float32)


class MultiTaskLoss(nn.Module):
    """
    Computes per-task losses and combines them:
      - Single-label CE + hierarchy: learnable uncertainty weights (Kendall)
        with log_vars clamped to [-2, 2] (precision range ~0.02–54.6)
      - Multi-label BCE + aux regression: fixed weight (no learned scaling)
        to prevent easy-task precision explosion that starves hard tasks.
      - Multi-label BCE uses per-class pos_weight to handle class imbalance.
    """

    def __init__(
        self,
        label_smoothing: float = 0.0,
        pos_weights: Optional[Dict[str, torch.Tensor]] = None,
    ):
        super().__init__()
        self.log_vars = nn.Parameter(torch.zeros(NUM_LEARNED_TASKS))
        self.label_smoothing = label_smoothing
        # Register pos_weight buffers for each multi-label head
        for head in MULTI_HEADS:
            w = pos_weights[head] if pos_weights and head in pos_weights else None
            self.register_buffer(f"pw_{head}", w)

    def forward(
        self,
        outputs: dict,
        batch: dict,
        cat_to_sub: torch.Tensor,
        sub_to_type: torch.Tensor,
    ):
        losses = []
        names = []

        # --- single-label CE ---
        for head in SINGLE_HEADS:
            logits = outputs[head]
            target = batch[f"label_{head}"]
            losses.append(F.cross_entropy(logits, target, label_smoothing=self.label_smoothing))
            names.append(head)

        # --- multi-label BCE (with per-class pos_weight for imbalance) ---
        for head in MULTI_HEADS:
            logits = outputs[head]
            target = batch[f"multi_{head}"]
            pw = getattr(self, f"pw_{head}", None)
            losses.append(F.binary_cross_entropy_with_logits(
                logits, target, pos_weight=pw,
            ))
            names.append(head)

        # --- auxiliary regression (masked) ---
        dev = outputs["type_scores"].device

        # type scores [B,2]
        ts_pred = outputs["type_scores"]
        ts_target = torch.stack(
            [batch["score_type_t"], batch["score_type_w"]], dim=-1
        )
        ts_mask = batch["mask_type"]
        if ts_mask.any():
            losses.append(F.mse_loss(ts_pred[ts_mask], ts_target[ts_mask]))
        else:
            losses.append(torch.tensor(0.0, device=dev))
        names.append("type_scores")

        # neck
        n_pred = outputs["neck_score"]
        n_mask = batch["mask_neck"]
        if n_mask.any():
            losses.append(
                F.mse_loss(n_pred[n_mask], batch["score_neck_coverage"][n_mask])
            )
        else:
            losses.append(torch.tensor(0.0, device=dev))
        names.append("neck_score")

        # sleeve
        s_pred = outputs["sleeve_score"]
        s_mask = batch["mask_sleeve"]
        if s_mask.any():
            losses.append(
                F.mse_loss(s_pred[s_mask], batch["score_sleeve_coverage"][s_mask])
            )
        else:
            losses.append(torch.tensor(0.0, device=dev))
        names.append("sleeve_score")

        # color
        c_pred = outputs["color_score"]
        c_mask = batch["mask_color"]
        if c_mask.any():
            losses.append(
                F.mse_loss(c_pred[c_mask], batch["score_color_dirt"][c_mask])
            )
        else:
            losses.append(torch.tensor(0.0, device=dev))
        names.append("color_score")

        # --- hierarchy penalty ---
        cat_probs = F.softmax(outputs["category"], dim=-1)
        sub_probs = F.softmax(outputs["sub_category"], dim=-1)
        type_probs = F.softmax(outputs["type"], dim=-1)

        valid_sub = cat_probs @ cat_to_sub
        invalid_sub = (sub_probs * (1 - valid_sub)).sum(dim=-1).mean()

        valid_type = sub_probs @ sub_to_type
        invalid_type = (type_probs * (1 - valid_type)).sum(dim=-1).mean()

        losses.append(invalid_sub + invalid_type)
        names.append("hierarchy")

        # --- combine losses ---
        # Learned uncertainty weighting for hard classification tasks only
        # (4 single-label CE + 1 hierarchy = indices 0..3 and last)
        clamped = self.log_vars.clamp(-2, 2)
        total = torch.tensor(0.0, device=dev)
        raw_sum = torch.tensor(0.0, device=dev)

        n_single = len(SINGLE_HEADS)      # 4
        n_multi = len(MULTI_HEADS)         # 4
        # losses layout: [0..3]=single CE, [4..7]=multi BCE, [8..11]=aux reg, [12]=hierarchy
        for i, loss_i in enumerate(losses):
            raw_sum = raw_sum + loss_i
            if i < n_single:
                # single-label CE — learned uncertainty
                precision = torch.exp(-clamped[i])
                total = total + precision * loss_i + clamped[i]
            elif i < n_single + n_multi:
                # multi-label BCE — fixed weight 1.0
                total = total + loss_i
            elif i < n_single + n_multi + 4:
                # aux regression — fixed weight 1.0
                total = total + loss_i
            else:
                # hierarchy — learned uncertainty (last learned param)
                precision = torch.exp(-clamped[4])
                total = total + precision * loss_i + clamped[4]

        detail = {n: l.item() for n, l in zip(names, losses)}
        detail["total"] = total.item()
        detail["raw_sum"] = raw_sum.item()
        return total, detail
