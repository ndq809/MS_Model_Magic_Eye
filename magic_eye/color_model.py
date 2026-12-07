"""
ColorNet — dedicated garment-colour recogniser.

Why a separate model
--------------------
The Phase 2 multi-task model predicts colour from one pooled 768-d vector with
a head trained on noisy "any colour word in the description" labels.  Colour
needs (a) the garment's own colour, not logo / trim / background colours and
(b) a notion of *area*: the colour covering most of the garment wins.

Architecture
------------
    image 224x224
      ├─ SigLIP ViT-B/16 vision encoder (last N layers fine-tuned)
      │     → 196 patch tokens (768) + pooled embedding (768)
      └─ per-patch colour statistics computed from raw pixels
            (CIE-Lab mean + std, RGB mean, 16x16 patches → 196 x 9)
    token_i = LN(W_t · patch_i) + MLP(colour_stats_i)          (d = 256)
    K learned queries attend over the 196 tokens (multi-head attention pooling)
      → the model learns *which* patches belong to the garment and how much
        area each colour covers
    [pooled queries ; SigLIP pooled embedding] → MLP →
        dominant logits  (softmax, 24 colours)  — the main colour
        presence logits  (sigmoid, 24 colours)  — every colour of the garment

The explicit Lab statistics give the head an exact, lighting-normalised colour
signal per patch, so it does not have to rely on the backbone's semantic
colour priors (e.g. "denim → blue").
"""

from __future__ import annotations

from typing import Dict, Optional

import torch
import torch.nn as nn
import torch.nn.functional as F
from transformers import SiglipConfig, SiglipModel, SiglipVisionConfig
from transformers.models.siglip.modeling_siglip import SiglipVisionTransformer

PATCH = 16
N_STATS = 9  # Lab mean (3) + Lab std (3) + RGB mean (3)


# ---------------------------------------------------------------------------
# Colour statistics
# ---------------------------------------------------------------------------

def _srgb_to_linear(x: torch.Tensor) -> torch.Tensor:
    return torch.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055).clamp(min=1e-6) ** 2.4)


def rgb_to_lab(rgb: torch.Tensor) -> torch.Tensor:
    """rgb: [B,3,H,W] in [0,1] → Lab [B,3,H,W] scaled to roughly [-1, 1]."""
    lin = _srgb_to_linear(rgb.clamp(0, 1))
    r, g, b = lin[:, 0], lin[:, 1], lin[:, 2]
    x = (0.4124564 * r + 0.3575761 * g + 0.1804375 * b) / 0.95047
    y = 0.2126729 * r + 0.7151522 * g + 0.0721750 * b
    z = (0.0193339 * r + 0.1191920 * g + 0.9503041 * b) / 1.08883
    eps, kappa = 216 / 24389, 24389 / 27

    def f(t):
        return torch.where(t > eps, t.clamp(min=1e-6) ** (1 / 3), (kappa * t + 16) / 116)

    fx, fy, fz = f(x), f(y), f(z)
    L = 116 * fy - 16
    a = 500 * (fx - fy)
    bb = 200 * (fy - fz)
    return torch.stack([L / 50 - 1, a / 100, bb / 100], dim=1)


def patch_color_stats(pixel_values: torch.Tensor, mean: float = 0.5, std: float = 0.5) -> torch.Tensor:
    """[B,3,224,224] normalised pixels → [B, 196, 9] per-patch colour stats."""
    rgb = (pixel_values.float() * std + mean).clamp(0, 1)
    lab = rgb_to_lab(rgb)
    lab_mean = F.avg_pool2d(lab, PATCH)
    lab_sq = F.avg_pool2d(lab * lab, PATCH)
    lab_std = (lab_sq - lab_mean ** 2).clamp(min=0).add(1e-6).sqrt()
    rgb_mean = F.avg_pool2d(rgb, PATCH) * 2 - 1
    stats = torch.cat([lab_mean, lab_std, rgb_mean], dim=1)       # [B,9,14,14]
    return stats.flatten(2).transpose(1, 2)                        # [B,196,9]


# ---------------------------------------------------------------------------
# Model
# ---------------------------------------------------------------------------

class ColorNet(nn.Module):
    def __init__(
        self,
        n_colors: int,
        backbone_name: str = "google/siglip-base-patch16-224",
        unfreeze_layers: int = 6,
        d: int = 256,
        n_queries: int = 4,
        n_heads: int = 8,
        dropout: float = 0.1,
        pretrained: bool = True,
    ):
        super().__init__()
        if pretrained:
            full = SiglipModel.from_pretrained(backbone_name)
            self.backbone = full.vision_model
            del full
        else:  # weights come from a ColorNet checkpoint
            self.backbone = SiglipVisionTransformer(SiglipConfig.from_pretrained(backbone_name).vision_config)
        hid = self.backbone.config.hidden_size
        self.n_colors = n_colors
        self.unfreeze_layers = unfreeze_layers
        self._freeze(unfreeze_layers)

        self.tok_proj = nn.Sequential(nn.LayerNorm(hid), nn.Linear(hid, d))
        self.col_proj = nn.Sequential(nn.Linear(N_STATS, 96), nn.GELU(), nn.Linear(96, d))
        self.tok_norm = nn.LayerNorm(d)
        self.queries = nn.Parameter(torch.randn(n_queries, d) * 0.02)
        self.attn = nn.MultiheadAttention(d, n_heads, batch_first=True)
        self.pool_norm = nn.LayerNorm(d)
        self.mlp = nn.Sequential(
            nn.Linear(n_queries * d + hid, 512),
            nn.GELU(),
            nn.Dropout(dropout),
        )
        self.dominant_head = nn.Linear(512, n_colors)
        self.presence_head = nn.Linear(512, n_colors)

    # ------------------------------------------------------------------
    def _freeze(self, n: int):
        for p in self.backbone.parameters():
            p.requires_grad = False
        if n > 0:
            for layer in self.backbone.encoder.layers[-n:]:
                for p in layer.parameters():
                    p.requires_grad = True
            for mod in (self.backbone.post_layernorm, self.backbone.head):
                for p in mod.parameters():
                    p.requires_grad = True

    def load_backbone_from_phase2(self, ckpt_path: str):
        """Initialise the vision encoder from a Phase 2 checkpoint (keys 'backbone.*')."""
        sd = torch.load(ckpt_path, map_location="cpu")["model_state_dict"]
        bb = {k[len("backbone."):]: v for k, v in sd.items() if k.startswith("backbone.")}
        missing, unexpected = self.backbone.load_state_dict(bb, strict=False)
        return missing, unexpected

    def backbone_parameters(self):
        return [p for p in self.backbone.parameters() if p.requires_grad]

    def head_parameters(self):
        return [p for n, p in self.named_parameters() if not n.startswith("backbone.")]

    # ------------------------------------------------------------------
    def forward(self, pixel_values: torch.Tensor, return_attn: bool = False) -> Dict[str, torch.Tensor]:
        out = self.backbone(pixel_values=pixel_values)
        tokens = out.last_hidden_state                       # [B,196,768]
        pooled = out.pooler_output                           # [B,768]
        with torch.autocast(device_type=pixel_values.device.type, enabled=False):
            stats = patch_color_stats(pixel_values.float())
        stats = stats.to(tokens.dtype)
        z = self.tok_norm(self.tok_proj(tokens) + self.col_proj(stats))
        q = self.queries.unsqueeze(0).expand(z.shape[0], -1, -1).to(z.dtype)
        pooled_q, attn_w = self.attn(q, z, z, need_weights=return_attn, average_attn_weights=True)
        pooled_q = self.pool_norm(pooled_q).flatten(1)       # [B, K*d]
        h = self.mlp(torch.cat([pooled_q, F.normalize(pooled.float(), dim=-1).to(pooled_q.dtype) * 10], dim=-1))
        res = {"dominant": self.dominant_head(h), "presence": self.presence_head(h)}
        if return_attn:
            res["attn"] = attn_w                             # [B,K,196]
        return res


def build_color_net(cfg: dict, pretrained: bool = True) -> ColorNet:
    return ColorNet(
        n_colors=len(cfg["colors"]),
        backbone_name=cfg.get("backbone_name", "google/siglip-base-patch16-224"),
        unfreeze_layers=cfg.get("unfreeze_layers", 6),
        d=cfg.get("d", 256),
        n_queries=cfg.get("n_queries", 4),
        n_heads=cfg.get("n_heads", 8),
        dropout=cfg.get("dropout", 0.1),
        pretrained=pretrained,
    )
