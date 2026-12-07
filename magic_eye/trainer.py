"""
Phase 1 Trainer — training loop, checkpoint management, progress bars,
logging to LOG.md, and auto-evaluation.
"""

import time
from datetime import datetime
from pathlib import Path
from typing import Dict, Tuple

import torch
import torch.nn as nn
from tqdm.auto import tqdm

from .config import Phase1Config
from .losses import SINGLE_HEADS, MULTI_HEADS


# ======================================================================
# Trainer
# ======================================================================

class Phase1Trainer:
    def __init__(
        self,
        config: Phase1Config,
        model: nn.Module,
        loss_fn: nn.Module,
        train_loader,
        val_loader,
        device: torch.device,
    ):
        self.config = config
        self.model = model.to(device)
        self.loss_fn = loss_fn.to(device)
        self.train_loader = train_loader
        self.val_loader = val_loader
        self.device = device

        self.optimizer = torch.optim.AdamW(
            [
                {"params": model.parameters()},
                {"params": loss_fn.parameters()},
            ],
            lr=config.learning_rate,
            weight_decay=config.weight_decay,
        )
        # LR warmup + cosine annealing
        self.warmup_epochs = getattr(config, 'warmup_epochs', 0)
        self.cosine_scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(
            self.optimizer, T_max=config.num_epochs
        )
        if self.warmup_epochs > 0:
            warmup_scheduler = torch.optim.lr_scheduler.LinearLR(
                self.optimizer, start_factor=0.01, total_iters=self.warmup_epochs
            )
            self.scheduler = torch.optim.lr_scheduler.SequentialLR(
                self.optimizer,
                schedulers=[warmup_scheduler, self.cosine_scheduler],
                milestones=[self.warmup_epochs],
            )
        else:
            self.scheduler = self.cosine_scheduler

        self.start_epoch = 1
        self.best_val_loss = float("inf")
        self.best_val_raw = float("inf")
        self.patience_counter = 0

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
            "loss_fn_state_dict": self.loss_fn.state_dict(),
            "best_val_loss": self.best_val_loss,
            "best_val_raw": self.best_val_raw,
            "patience_counter": self.patience_counter,
            "metrics": metrics,
        }

        torch.save(state, str(ckpt_dir / f"epoch_{epoch:03d}.pt"))
        torch.save(state, str(ckpt_dir / "latest.pt"))

        # Use raw_sum (sum of per-task losses without uncertainty weighting)
        # as the metric for best-checkpoint selection — stable and interpretable
        val_raw = metrics.get("val_raw_sum", float("inf"))
        if val_raw < self.best_val_raw:
            self.best_val_raw = val_raw
            self.best_val_loss = metrics.get("val_total", float("inf"))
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
        self.loss_fn.load_state_dict(state["loss_fn_state_dict"])
        self.start_epoch = state["epoch"] + 1
        self.best_val_loss = state.get("best_val_loss", float("inf"))
        self.best_val_raw = state.get("best_val_raw", float("inf"))
        self.patience_counter = state.get("patience_counter", 0)
        print(f"  Resumed from epoch {state['epoch']} (best val raw_sum={self.best_val_raw:.4f})")

    # ------------------------------------------------------------------
    # Single epoch
    # ------------------------------------------------------------------
    def _run_train(self, pbar: tqdm) -> Tuple[dict, dict]:
        self.model.train()
        loss_sum: Dict[str, float] = {}
        correct = {h: 0 for h in SINGLE_HEADS}
        n_samples = 0

        cat_to_sub = self.model.cat_to_sub  # type: ignore[attr-defined]
        sub_to_type = self.model.sub_to_type  # type: ignore[attr-defined]

        for batch in self.train_loader:
            batch = {k: v.to(self.device) for k, v in batch.items()}
            bs = batch["embedding"].shape[0]

            self.optimizer.zero_grad()
            outputs = self.model(batch["embedding"])
            loss, detail = self.loss_fn(outputs, batch, cat_to_sub, sub_to_type)
            loss.backward()
            nn.utils.clip_grad_norm_(self.model.parameters(), max_norm=1.0)
            self.optimizer.step()

            n_samples += bs
            for k, v in detail.items():
                loss_sum[k] = loss_sum.get(k, 0.0) + v * bs

            for h in SINGLE_HEADS:
                correct[h] += (outputs[h].argmax(-1) == batch[f"label_{h}"]).sum().item()

            pbar.update(bs)
            pbar.set_postfix(
                loss=f"{detail['total']:.4f}",
                cat=f"{correct['category'] / n_samples:.1%}",
                typ=f"{correct['type'] / n_samples:.1%}",
            )

        avg_loss = {k: v / n_samples for k, v in loss_sum.items()}
        acc = {h: correct[h] / n_samples for h in SINGLE_HEADS}
        return avg_loss, acc

    @torch.no_grad()
    def _run_val(self, pbar: tqdm) -> Tuple[dict, dict, dict]:
        self.model.eval()
        loss_sum: Dict[str, float] = {}
        correct = {h: 0 for h in SINGLE_HEADS}
        tp = {h: 0.0 for h in MULTI_HEADS}
        fp = {h: 0.0 for h in MULTI_HEADS}
        fn = {h: 0.0 for h in MULTI_HEADS}
        n_samples = 0

        cat_to_sub = self.model.cat_to_sub  # type: ignore[attr-defined]
        sub_to_type = self.model.sub_to_type  # type: ignore[attr-defined]

        for batch in self.val_loader:
            batch = {k: v.to(self.device) for k, v in batch.items()}
            bs = batch["embedding"].shape[0]

            outputs = self.model(batch["embedding"])
            _, detail = self.loss_fn(outputs, batch, cat_to_sub, sub_to_type)

            n_samples += bs
            for k, v in detail.items():
                loss_sum[k] = loss_sum.get(k, 0.0) + v * bs

            for h in SINGLE_HEADS:
                correct[h] += (outputs[h].argmax(-1) == batch[f"label_{h}"]).sum().item()

            for h in MULTI_HEADS:
                pred = (outputs[h].sigmoid() > 0.5).float()
                tgt = batch[f"multi_{h}"]
                tp[h] += (pred * tgt).sum().item()
                fp[h] += (pred * (1 - tgt)).sum().item()
                fn[h] += ((1 - pred) * tgt).sum().item()

            pbar.update(bs)

        avg_loss = {k: v / n_samples for k, v in loss_sum.items()}
        acc = {h: correct[h] / n_samples for h in SINGLE_HEADS}

        f1 = {}
        for h in MULTI_HEADS:
            prec = tp[h] / (tp[h] + fp[h] + 1e-8)
            rec = tp[h] / (tp[h] + fn[h] + 1e-8)
            f1[h] = {
                "precision": prec,
                "recall": rec,
                "f1": 2 * prec * rec / (prec + rec + 1e-8),
            }
        return avg_loss, acc, f1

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

            train_loss, train_acc = self._run_train(pbar)

            pbar.set_description(f"Epoch {epoch}/{self.config.num_epochs} [Val]")
            val_loss, val_acc, val_f1 = self._run_val(pbar)

            self.scheduler.step()
            elapsed = time.time() - t0

            # compile flat metrics dict
            metrics = self._compile_metrics(
                train_loss, train_acc, val_loss, val_acc, val_f1
            )

            is_best = self.save_checkpoint(epoch, metrics)
            best_tag = " ★BEST" if is_best else ""

            pbar.set_postfix(
                t_loss=f"{metrics['train_total']:.4f}",
                v_raw=f"{metrics.get('val_raw_sum', 0):.4f}",
                cat=f"{val_acc['category']:.1%}",
                typ=f"{val_acc['type']:.1%}",
                tag=best_tag.strip(),
            )
            pbar.close()

            # --- Terminal summary after epoch ---
            val_raw = metrics.get("val_raw_sum", 0)
            if is_best:
                print(f"  → ★ New best checkpoint saved! val_raw_sum={val_raw:.4f}")
            else:
                print(
                    f"  → No improvement (best={self.best_val_raw:.4f}, "
                    f"current={val_raw:.4f}, patience={self.patience_counter}/{self.config.early_stopping_patience})"
                )

            self._update_log(epoch, metrics, elapsed)

            # Early stopping
            patience = self.config.early_stopping_patience
            if patience > 0 and self.patience_counter >= patience:
                print(f"\nEarly stopping at epoch {epoch} — no improvement for {patience} epochs")
                break

        print(f"\nTraining complete — best val raw_sum: {self.best_val_raw:.4f}")

    # ------------------------------------------------------------------
    # Metrics helpers
    # ------------------------------------------------------------------
    @staticmethod
    def _compile_metrics(
        train_loss: dict,
        train_acc: dict,
        val_loss: dict,
        val_acc: dict,
        val_f1: dict,
    ) -> dict:
        m: dict = {}
        for k, v in train_loss.items():
            m[f"train_{k}"] = v
        for k, v in val_loss.items():
            m[f"val_{k}"] = v
        for k, v in train_acc.items():
            m[f"train_{k}_acc"] = v
        for k, v in val_acc.items():
            m[f"val_{k}_acc"] = v
        for k, v in val_f1.items():
            m[f"val_{k}_f1"] = v["f1"]
            m[f"val_{k}_prec"] = v["precision"]
            m[f"val_{k}_rec"] = v["recall"]
        return m

    # ------------------------------------------------------------------
    # LOG.md
    # ------------------------------------------------------------------
    def _log_path(self) -> Path:
        return Path(self.config.workspace) / self.config.log_path

    def _initialize_log(self):
        p = self._log_path()
        with open(p, "a", encoding="utf-8") as f:
            f.write(
                f"\n---\n\n## Training Session — Phase 1\n\n"
                f"**Started**: {datetime.now():%Y-%m-%d %H:%M:%S}\n\n"
                f"### Configuration\n\n"
                f"| Parameter | Value |\n|-----------|-------|\n"
            )
            for k, v in vars(self.config).items():
                f.write(f"| {k} | {v} |\n")
            f.write("\n")

    def _update_log(self, epoch: int, m: dict, elapsed: float):
        lr = self.optimizer.param_groups[0]["lr"]
        val_raw = m.get("val_raw_sum", 0)
        train_raw = m.get("train_raw_sum", 0)
        is_best = val_raw <= self.best_val_raw

        with open(self._log_path(), "a", encoding="utf-8") as f:
            f.write(f"\n---\n\n### Epoch {epoch}")
            if is_best:
                f.write(" ★")
            f.write(f"\n\n")
            f.write(f"**{elapsed:.0f}s** | LR {lr:.6f} | raw_sum: train={train_raw:.4f} val={val_raw:.4f} | gap={val_raw - train_raw:.4f}\n\n")

            # Compact: single-label accuracy
            f.write("**Accuracy**: ")
            parts = []
            for h in SINGLE_HEADS:
                va = m.get(f"val_{h}_acc", 0)
                parts.append(f"{h}={va:.1%}")
            f.write(" | ".join(parts) + "\n\n")

            # Compact: multi-label F1
            f.write("**F1**: ")
            parts = []
            for h in MULTI_HEADS:
                f1 = m.get(f"val_{h}_f1", 0)
                parts.append(f"{h}={f1:.3f}")
            f.write(" | ".join(parts) + "\n\n")

            # Per-task loss table (only if notable changes or every 5 epochs)
            if epoch <= 3 or epoch % 5 == 0 or is_best:
                f.write("<details><summary>Loss breakdown</summary>\n\n")
                f.write("| Task | Train | Val |\n|------|------:|----:|\n")
                for h in list(SINGLE_HEADS) + list(MULTI_HEADS) + [
                    "type_scores", "neck_score", "sleeve_score", "color_score", "hierarchy",
                ]:
                    t = m.get(f"train_{h}", 0)
                    v = m.get(f"val_{h}", 0)
                    f.write(f"| {h} | {t:.4f} | {v:.4f} |\n")
                f.write(
                    f"| **raw_sum** | **{train_raw:.4f}** | **{val_raw:.4f}** |\n"
                )
                f.write("\n</details>\n")

