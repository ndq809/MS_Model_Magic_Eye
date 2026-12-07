"""
train_phase1.py — Entry point for Phase 1 Classification Heads Training.

Usage:
    python train_phase1.py
    python train_phase1.py --epochs 30 --batch-size 1024 --lr 5e-4
    python train_phase1.py --resume checkpoints/phase1/latest.pt
"""

import argparse
from pathlib import Path

import torch

from magic_eye.config import Phase1Config
from magic_eye.taxonomy import build_taxonomy
from magic_eye.dataset import prepare_phase1_data, create_phase1_dataloaders
from magic_eye.model import MagicEyeClassifier
from magic_eye.losses import MultiTaskLoss
from magic_eye.trainer import Phase1Trainer


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Phase 1 — Classification Heads Training")
    p.add_argument("--epochs", type=int, default=None, help="Number of epochs")
    p.add_argument("--batch-size", type=int, default=None, help="Batch size")
    p.add_argument("--lr", type=float, default=None, help="Learning rate")
    p.add_argument("--resume", type=str, default="", help="Checkpoint path to resume from")
    p.add_argument("--seed", type=int, default=None, help="Random seed")
    p.add_argument("--hidden-dim", type=int, default=None, help="Hidden dimension")
    p.add_argument("--dropout", type=float, default=None, help="Dropout rate")
    p.add_argument("--label-smoothing", type=float, default=None, help="Label smoothing")
    p.add_argument("--patience", type=int, default=None, help="Early stopping patience")
    p.add_argument("--warmup-epochs", type=int, default=None, help="LR warmup epochs")
    p.add_argument("--hard-hidden-dim", type=int, default=None, help="Hidden dim for hard heads (sub_cat, type)")
    return p.parse_args()


def main():
    args = parse_args()
    config = Phase1Config()

    # Apply CLI overrides
    if args.epochs is not None:
        config.num_epochs = args.epochs
    if args.batch_size is not None:
        config.batch_size = args.batch_size
    if args.lr is not None:
        config.learning_rate = args.lr
    if args.resume:
        config.resume_from = args.resume
    if args.seed is not None:
        config.seed = args.seed
    if args.hidden_dim is not None:
        config.hidden_dim = args.hidden_dim
    if args.dropout is not None:
        config.dropout = args.dropout
    if args.label_smoothing is not None:
        config.label_smoothing = args.label_smoothing
    if args.patience is not None:
        config.early_stopping_patience = args.patience
    if args.warmup_epochs is not None:
        config.warmup_epochs = args.warmup_epochs
    if args.hard_hidden_dim is not None:
        config.hard_head_hidden_dim = args.hard_hidden_dim

    # Seed
    torch.manual_seed(config.seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(config.seed)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device: {device}")

    # 1. Build taxonomy
    ws = Path(config.workspace)
    taxonomy, items = build_taxonomy(
        ws / config.anchor_json,
        ws / config.excel_path,
    )

    # 2. Prepare data
    dataset = prepare_phase1_data(
        items, taxonomy, ws / config.visual_embeddings_path
    )
    del items  # free memory

    train_loader, val_loader = create_phase1_dataloaders(
        dataset,
        val_split=config.val_split,
        batch_size=config.batch_size,
        seed=config.seed,
        num_workers=config.num_workers,
    )

    # 3. Model + Loss
    model = MagicEyeClassifier(
        taxonomy,
        embedding_dim=config.embedding_dim,
        hidden_dim=config.hidden_dim,
        hard_head_hidden_dim=config.hard_head_hidden_dim,
        dropout=config.dropout,
    )
    loss_fn = MultiTaskLoss(label_smoothing=config.label_smoothing)

    n_params = sum(p.numel() for p in model.parameters())
    print(f"Model parameters: {n_params:,}")

    # 4. Trainer
    trainer = Phase1Trainer(config, model, loss_fn, train_loader, val_loader, device)

    if config.resume_from:
        trainer.load_checkpoint(config.resume_from)

    # 5. Train
    trainer.train()


if __name__ == "__main__":
    main()
