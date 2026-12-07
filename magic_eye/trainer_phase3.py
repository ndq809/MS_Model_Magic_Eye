"""
Phase 3 Trainer — Text Description Generator training loop.

Loss: Cross-entropy on next-token prediction (teacher forcing).
Metrics: loss, perplexity, token accuracy.
"""

import time
from datetime import datetime
from pathlib import Path
from typing import Dict, Tuple

import torch
import torch.nn as nn
import torch.nn.functional as F
from tqdm.auto import tqdm

from .config import Phase3Config


class Phase3Trainer:
    def __init__(
        self,
        config: Phase3Config,
        model: nn.Module,
        train_loader,
        val_loader,
        device: torch.device,
    ):
        self.config = config
        self.model = model.to(device)
        self.train_loader = train_loader
        self.val_loader = val_loader
        self.device = device

        self.optimizer = torch.optim.AdamW(
            model.parameters(),
            lr=config.learning_rate,
            weight_decay=config.weight_decay,
        )

        # LR: warmup + cosine
        self.cosine_scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(
            self.optimizer, T_max=config.num_epochs
        )
        if config.warmup_epochs > 0:
            warmup = torch.optim.lr_scheduler.LinearLR(
                self.optimizer, start_factor=0.01, total_iters=config.warmup_epochs
            )
            self.scheduler = torch.optim.lr_scheduler.SequentialLR(
                self.optimizer,
                schedulers=[warmup, self.cosine_scheduler],
                milestones=[config.warmup_epochs],
            )
        else:
            self.scheduler = self.cosine_scheduler

        self.start_epoch = 1
        self.best_val_loss = float("inf")
        self.patience_counter = 0

    # ------------------------------------------------------------------
    # Loss
    # ------------------------------------------------------------------
    def _compute_loss(
        self, logits: torch.Tensor, target_ids: torch.Tensor
    ) -> Tuple[torch.Tensor, Dict[str, float]]:
        """
        Cross-entropy loss for next-token prediction.

        Args:
            logits:     [B, T, vocab_size]
            target_ids: [B, T]  (-100 for padding / ignored positions)
        Returns:
            (loss_tensor, metrics_dict)
        """
        B, T, V = logits.shape
        loss = F.cross_entropy(
            logits.reshape(B * T, V),
            target_ids.reshape(B * T),
            ignore_index=-100,
            label_smoothing=self.config.label_smoothing,
        )

        with torch.no_grad():
            ppl = loss.exp().item()
            # Token accuracy (only on non-ignored positions)
            preds = logits.argmax(dim=-1)  # [B, T]
            mask = target_ids != -100
            correct = ((preds == target_ids) & mask).sum().item()
            total_tokens = mask.sum().item()
            acc = correct / max(total_tokens, 1)

        detail = {
            "total": loss.item(),
            "perplexity": min(ppl, 1e4),
            "token_acc": acc,
        }
        return loss, detail

    # ------------------------------------------------------------------
    # Forward helper
    # ------------------------------------------------------------------
    def _forward_batch(self, batch: dict) -> torch.Tensor:
        """Run model in training mode (teacher forcing)."""
        return self.model(
            visual_emb=batch["visual_emb"],
            gender=batch["label_gender"],
            category=batch["label_category"],
            sub_category=batch["label_sub_category"],
            type_idx=batch["label_type"],
            color=batch["multi_color"],
            neck=batch["multi_neck"],
            sleeve=batch["multi_sleeve"],
            pattern=batch["multi_pattern"],
            target_ids=batch["decoder_input"],
        )

    # ------------------------------------------------------------------
    # Checkpoint
    # ------------------------------------------------------------------
    def save_checkpoint(self, epoch: int, metrics: dict):
        ckpt_dir = Path(self.config.workspace) / self.config.checkpoint_dir
        ckpt_dir.mkdir(parents=True, exist_ok=True)

        state = {
            "epoch": epoch,
            "model_state_dict": self.model.state_dict(),
            "optimizer_state_dict": self.optimizer.state_dict(),
            "scheduler_state_dict": self.scheduler.state_dict(),
            "best_val_loss": self.best_val_loss,
            "patience_counter": self.patience_counter,
            "metrics": metrics,
        }

        torch.save(state, str(ckpt_dir / "latest.pt"))

        val_loss = metrics.get("val_total", float("inf"))
        if val_loss < self.best_val_loss:
            self.best_val_loss = val_loss
            torch.save(state, str(ckpt_dir / "best.pt"))
            self.patience_counter = 0
            return True
        self.patience_counter += 1
        return False

    def load_checkpoint(self, path: str):
        state = torch.load(path, map_location=self.device)
        self.model.load_state_dict(state["model_state_dict"])
        self.optimizer.load_state_dict(state["optimizer_state_dict"])
        self.scheduler.load_state_dict(state["scheduler_state_dict"])
        self.start_epoch = state["epoch"] + 1
        self.best_val_loss = state.get("best_val_loss", float("inf"))
        self.patience_counter = state.get("patience_counter", 0)
        print(f"  Resumed from epoch {state['epoch']} (best val_loss={self.best_val_loss:.4f})")

    # ------------------------------------------------------------------
    # Epoch runners
    # ------------------------------------------------------------------
    def _run_train(self, pbar: tqdm) -> Dict[str, float]:
        self.model.train()
        loss_sum: Dict[str, float] = {}
        n_samples = 0

        for batch in self.train_loader:
            batch = {k: v.to(self.device) for k, v in batch.items()}
            bs = batch["visual_emb"].shape[0]

            self.optimizer.zero_grad()
            logits = self._forward_batch(batch)
            loss, detail = self._compute_loss(logits, batch["target_ids"])
            loss.backward()
            nn.utils.clip_grad_norm_(self.model.parameters(), max_norm=1.0)
            self.optimizer.step()

            n_samples += bs
            for k, v in detail.items():
                loss_sum[k] = loss_sum.get(k, 0.0) + v * bs

            pbar.update(bs)
            pbar.set_postfix(
                loss=f"{detail['total']:.4f}",
                acc=f"{detail['token_acc']:.3f}",
            )

        return {k: v / n_samples for k, v in loss_sum.items()}

    @torch.no_grad()
    def _run_val(self, pbar: tqdm) -> Dict[str, float]:
        self.model.eval()
        loss_sum: Dict[str, float] = {}
        n_samples = 0

        for batch in self.val_loader:
            batch = {k: v.to(self.device) for k, v in batch.items()}
            bs = batch["visual_emb"].shape[0]

            logits = self._forward_batch(batch)
            _, detail = self._compute_loss(logits, batch["target_ids"])

            n_samples += bs
            for k, v in detail.items():
                loss_sum[k] = loss_sum.get(k, 0.0) + v * bs

            pbar.update(bs)

        return {k: v / n_samples for k, v in loss_sum.items()}

    # ------------------------------------------------------------------
    # Main training loop
    # ------------------------------------------------------------------
    def train(self):
        self._initialize_log()

        for epoch in range(self.start_epoch, self.config.num_epochs + 1):
            t0 = time.time()
            total_recs = len(self.train_loader.dataset) + len(self.val_loader.dataset)
            pbar = tqdm(
                total=total_recs,
                desc=f"Epoch {epoch}/{self.config.num_epochs} [Train]",
                unit="rec",
            )

            train_metrics = self._run_train(pbar)

            pbar.set_description(f"Epoch {epoch}/{self.config.num_epochs} [Val]")
            val_metrics = self._run_val(pbar)

            self.scheduler.step()
            elapsed = time.time() - t0

            # Compile metrics
            metrics = {}
            for k, v in train_metrics.items():
                metrics[f"train_{k}"] = v
            for k, v in val_metrics.items():
                metrics[f"val_{k}"] = v

            is_best = self.save_checkpoint(epoch, metrics)
            best_tag = " ★BEST" if is_best else ""

            pbar.set_postfix(
                v_loss=f"{metrics['val_total']:.4f}",
                v_acc=f"{metrics['val_token_acc']:.3f}",
                tag=best_tag.strip(),
            )
            pbar.close()

            # Terminal summary
            val_loss = metrics["val_total"]
            if is_best:
                print(
                    f"  → ★ New best! val_loss={val_loss:.4f} "
                    f"ppl={metrics['val_perplexity']:.1f} "
                    f"acc={metrics['val_token_acc']:.3f}"
                )
            else:
                print(
                    f"  → No improvement (best={self.best_val_loss:.4f}, "
                    f"current={val_loss:.4f}, patience={self.patience_counter}/{self.config.early_stopping_patience})"
                )

            self._update_log(epoch, metrics, elapsed)

            # Early stopping
            if self.config.early_stopping_patience > 0 and self.patience_counter >= self.config.early_stopping_patience:
                print(f"\nEarly stopping at epoch {epoch} — no improvement for {self.config.early_stopping_patience} epochs")
                break

        print(f"\nTraining complete — best val_loss: {self.best_val_loss:.4f}")

    # ------------------------------------------------------------------
    # LOG.md
    # ------------------------------------------------------------------
    def _log_path(self) -> Path:
        return Path(self.config.workspace) / self.config.log_path

    def _initialize_log(self):
        p = self._log_path()
        with open(p, "a", encoding="utf-8") as f:
            f.write(
                f"\n---\n\n## Training Session — Phase 3 (Text Description Generator)\n\n"
                f"**Started**: {datetime.now():%Y-%m-%d %H:%M:%S}\n\n"
                f"### Configuration\n\n"
                f"| Parameter | Value |\n|-----------|-------|\n"
            )
            for k, v in vars(self.config).items():
                f.write(f"| {k} | {v} |\n")
            f.write("\n")

    def _update_log(self, epoch: int, m: dict, elapsed: float):
        lr = self.optimizer.param_groups[0]["lr"]
        is_best = m["val_total"] <= self.best_val_loss

        with open(self._log_path(), "a", encoding="utf-8") as f:
            f.write(f"\n---\n\n### Epoch {epoch}")
            if is_best:
                f.write(" ★")
            f.write("\n\n")

            f.write(
                f"**{elapsed:.0f}s** | LR {lr:.6f} | "
                f"loss: train={m['train_total']:.4f} val={m['val_total']:.4f} | "
                f"gap={m['val_total'] - m['train_total']:.4f}\n\n"
            )

            f.write(
                f"**Token Acc**: train={m['train_token_acc']:.3f} | val={m['val_token_acc']:.3f} | "
                f"**PPL**: train={m['train_perplexity']:.1f} | val={m['val_perplexity']:.1f}\n\n"
            )

            if epoch <= 3 or epoch % 5 == 0 or is_best:
                f.write("<details><summary>Metrics breakdown</summary>\n\n")
                f.write("| Metric | Train | Val |\n|--------|------:|----:|\n")
                for key in ("total", "perplexity", "token_acc"):
                    t = m.get(f"train_{key}", 0)
                    v = m.get(f"val_{key}", 0)
                    fmt = ".4f" if key == "total" else ".3f" if key == "token_acc" else ".1f"
                    f.write(f"| {key} | {t:{fmt}} | {v:{fmt}} |\n")
                f.write("\n</details>\n")
