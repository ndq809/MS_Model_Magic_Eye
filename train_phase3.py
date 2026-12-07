"""
train_phase3.py — Entry point for Phase 3 Text Embedding Generator training.

Usage:
    python train_phase3.py
    python train_phase3.py --epochs 30 --batch-size 256 --lr 5e-4
    python train_phase3.py --resume checkpoints/phase3/latest.pt
"""

import argparse
from pathlib import Path

import torch

from magic_eye.config import Phase3Config
from magic_eye.taxonomy import build_taxonomy
from magic_eye.dataset_phase3 import prepare_phase3_data, create_phase3_dataloaders
from magic_eye.model_phase3 import TextEmbeddingGenerator
from magic_eye.trainer_phase3 import Phase3Trainer


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Phase 3 — Text Embedding Generator")
    p.add_argument("--epochs", type=int, default=None)
    p.add_argument("--batch-size", type=int, default=None)
    p.add_argument("--lr", type=float, default=None)
    p.add_argument("--hidden-dim", type=int, default=None)
    p.add_argument("--attr-dim", type=int, default=None)
    p.add_argument("--num-layers", type=int, default=None)
    p.add_argument("--dropout", type=float, default=None)
    p.add_argument("--warmup-epochs", type=int, default=None)
    p.add_argument("--patience", type=int, default=None)
    p.add_argument("--cosine-weight", type=float, default=None)
    p.add_argument("--contrastive-weight", type=float, default=None)
    p.add_argument("--temperature", type=float, default=None)
    p.add_argument("--num-workers", type=int, default=None)
    p.add_argument("--resume", type=str, default="", help="Resume from checkpoint")
    p.add_argument("--seed", type=int, default=None)
    return p.parse_args()


def main():
    args = parse_args()
    config = Phase3Config()

    # CLI overrides
    if args.epochs is not None:
        config.num_epochs = args.epochs
    if args.batch_size is not None:
        config.batch_size = args.batch_size
    if args.lr is not None:
        config.learning_rate = args.lr
    if args.hidden_dim is not None:
        config.hidden_dim = args.hidden_dim
    if args.attr_dim is not None:
        config.attr_embedding_dim = args.attr_dim
    if args.num_layers is not None:
        config.num_hidden_layers = args.num_layers
    if args.dropout is not None:
        config.dropout = args.dropout
    if args.warmup_epochs is not None:
        config.warmup_epochs = args.warmup_epochs
    if args.patience is not None:
        config.early_stopping_patience = args.patience
    if args.cosine_weight is not None:
        config.cosine_loss_weight = args.cosine_weight
    if args.contrastive_weight is not None:
        config.contrastive_loss_weight = args.contrastive_weight
    if args.temperature is not None:
        config.contrastive_temperature = args.temperature
    if args.num_workers is not None:
        config.num_workers = args.num_workers
    if args.resume:
        config.resume_from = args.resume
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
    dataset = prepare_phase3_data(
        items, taxonomy,
        visual_embeddings_path=ws / config.visual_embeddings_path,
        text_embeddings_path=ws / config.text_embeddings_path,
        text_metadata_path=ws / config.text_embeddings_metadata,
    )
    del items

    train_loader, val_loader = create_phase3_dataloaders(
        dataset,
        val_split=config.val_split,
        batch_size=config.batch_size,
        seed=config.seed,
        num_workers=config.num_workers,
    )

    # 3. Model
    model = TextEmbeddingGenerator(
        taxonomy,
        embedding_dim=config.embedding_dim,
        attr_dim=config.attr_embedding_dim,
        hidden_dim=config.hidden_dim,
        num_hidden_layers=config.num_hidden_layers,
        dropout=config.dropout,
    )

    total_params = sum(p.numel() for p in model.parameters())
    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    print(f"Model: {total_params:,} total params | {trainable_params:,} trainable")

    # 4. Trainer
    trainer = Phase3Trainer(config, model, train_loader, val_loader, device)

    if config.resume_from:
        trainer.load_checkpoint(config.resume_from)

    # 5. Train
    trainer.train()


if __name__ == "__main__":
    main()
