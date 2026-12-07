"""
train_phase2.py — Entry point for Phase 2 End-to-End Fine-tuning.

Usage:
    python train_phase2.py
    python train_phase2.py --epochs 20 --batch-size 8 --backbone-lr 1e-5
    python train_phase2.py --resume checkpoints/phase2/latest.pt
"""

import argparse
from pathlib import Path

import torch

from magic_eye.config import Phase2Config
from magic_eye.taxonomy import build_taxonomy
from magic_eye.dataset_phase2 import (
    prepare_phase2_data,
    create_phase2_dataloaders,
    build_transforms,
)
from magic_eye.model_phase2 import MagicEyePhase2
from magic_eye.losses import MultiTaskLoss
from magic_eye.trainer_phase2 import Phase2Trainer


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Phase 2 — End-to-End Fine-tuning")
    p.add_argument("--epochs", type=int, default=None)
    p.add_argument("--batch-size", type=int, default=None)
    p.add_argument("--backbone-lr", type=float, default=None)
    p.add_argument("--head-lr", type=float, default=None)
    p.add_argument("--unfreeze-layers", type=int, default=None)
    p.add_argument("--gradient-accum", type=int, default=None)
    p.add_argument("--warmup-epochs", type=int, default=None)
    p.add_argument("--patience", type=int, default=None)
    p.add_argument("--num-workers", type=int, default=None)
    p.add_argument("--train-subset", type=int, default=None, help="Train images per epoch (0=all)")
    p.add_argument("--val-subset", type=int, default=None, help="Val images (0=all, fixed subset)")
    p.add_argument("--no-amp", action="store_true", help="Disable mixed precision")
    p.add_argument("--phase1-ckpt", type=str, default=None)
    p.add_argument("--resume", type=str, default="", help="Resume full state (optimizer+scheduler)")
    p.add_argument("--warm-start", type=str, default="", help="Load model+loss weights, fresh optimizer/scheduler")
    p.add_argument("--seed", type=int, default=None)
    return p.parse_args()


def main():
    args = parse_args()
    config = Phase2Config()

    # CLI overrides
    if args.epochs is not None:
        config.num_epochs = args.epochs
    if args.batch_size is not None:
        config.batch_size = args.batch_size
    if args.backbone_lr is not None:
        config.backbone_lr = args.backbone_lr
    if args.head_lr is not None:
        config.head_lr = args.head_lr
    if args.unfreeze_layers is not None:
        config.unfreeze_layers = args.unfreeze_layers
    if args.gradient_accum is not None:
        config.gradient_accumulation_steps = args.gradient_accum
    if args.warmup_epochs is not None:
        config.warmup_epochs = args.warmup_epochs
    if args.patience is not None:
        config.early_stopping_patience = args.patience
    if args.num_workers is not None:
        config.num_workers = args.num_workers
    if args.train_subset is not None:
        config.train_subset_per_epoch = args.train_subset
    if args.val_subset is not None:
        config.val_subset = args.val_subset
    if args.no_amp:
        config.use_amp = False
    if args.phase1_ckpt is not None:
        config.phase1_checkpoint = args.phase1_ckpt
    if args.resume:
        config.resume_from = args.resume
    warm_start_path = args.warm_start
    if args.seed is not None:
        config.seed = args.seed

    # Seed
    torch.manual_seed(config.seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(config.seed)
    torch.backends.cudnn.benchmark = True

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device: {device}")

    # 1. Taxonomy
    ws = Path(config.workspace)
    taxonomy, items = build_taxonomy(ws / config.anchor_json, ws / config.excel_path)

    # 2. Prepare data
    image_paths, labels = prepare_phase2_data(items, taxonomy, ws)

    # Compute per-class pos_weight for multi-label heads (imbalance correction)
    from magic_eye.losses import compute_pos_weights, MULTI_HEADS as _MH
    pos_weights = {}
    for head in _MH:
        head_map = getattr(taxonomy, f"{head}_map")
        pw = compute_pos_weights(items, head_map, head, cap=15.0)
        pos_weights[head] = pw
        top3 = sorted(range(len(pw)), key=lambda i: pw[i], reverse=True)[:3]
        rev = {v: k for k, v in head_map.items()}
        top3_str = ", ".join(f"{rev[i]}={pw[i]:.1f}" for i in top3)
        print(f"  {head} pos_weight range: [{pw.min():.2f}, {pw.max():.2f}] top: {top3_str}")

    del items

    # Get SigLIP preprocessing params from processor
    from transformers import AutoImageProcessor
    img_proc = AutoImageProcessor.from_pretrained(config.backbone_name)
    image_mean = img_proc.image_mean
    image_std = img_proc.image_std
    image_size = img_proc.size.get("height", 224)
    print(f"  Image preprocessing: size={image_size}, mean={image_mean}, std={image_std}")
    del img_proc

    train_tf, val_tf = build_transforms(image_mean, image_std, image_size)

    train_loader, val_loader = create_phase2_dataloaders(
        image_paths, labels,
        train_transform=train_tf,
        val_transform=val_tf,
        val_split=config.val_split,
        batch_size=config.batch_size,
        seed=config.seed,
        num_workers=config.num_workers,
        train_subset_per_epoch=config.train_subset_per_epoch,
        val_subset=config.val_subset,
    )

    # 3. Model
    print(f"Loading SigLIP backbone: {config.backbone_name}")
    model = MagicEyePhase2(
        taxonomy,
        backbone_name=config.backbone_name,
        embedding_dim=config.embedding_dim,
        hidden_dim=config.hidden_dim,
        hard_head_hidden_dim=config.hard_head_hidden_dim,
        dropout=config.dropout,
        unfreeze_layers=config.unfreeze_layers,
    )

    # Load weights: warm-start (Phase 2 ckpt, fresh optim) > resume > Phase 1 heads
    loss_fn = MultiTaskLoss(
        label_smoothing=config.label_smoothing,
        pos_weights=pos_weights,
    )
    if warm_start_path:
        state = torch.load(warm_start_path, map_location="cpu")
        model.load_state_dict(state["model_state_dict"])
        loss_fn.load_state_dict(state["loss_fn_state_dict"], strict=False)
        prev_best = state.get("best_val_raw", "?")
        print(f"  Warm-start from {warm_start_path} (epoch {state['epoch']}, best={prev_best})")
        print(f"  Fresh optimizer/scheduler with bb_lr={config.backbone_lr}, head_lr={config.head_lr}")
        del state
    elif not config.resume_from:
        model.load_phase1_heads(str(ws / config.phase1_checkpoint))
        phase1_state = torch.load(str(ws / config.phase1_checkpoint), map_location="cpu")
        loss_fn.load_state_dict(phase1_state["loss_fn_state_dict"], strict=False)
        print(f"  Loaded Phase 1 log_vars: {loss_fn.log_vars.data.tolist()}")
        del phase1_state

    backbone_params = sum(p.numel() for p in model.backbone_parameters())
    head_params = sum(p.numel() for p in model.head_parameters())
    total_params = sum(p.numel() for p in model.parameters())
    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    print(
        f"Model: {total_params:,} total | {trainable_params:,} trainable "
        f"(backbone={backbone_params:,} + heads={head_params:,})"
    )

    # 5. Trainer
    trainer = Phase2Trainer(config, model, loss_fn, train_loader, val_loader, device)

    if config.resume_from:
        trainer.load_checkpoint(config.resume_from)

    # 6. Train
    trainer.train()


if __name__ == "__main__":
    main()
