"""
Phase 2 Trainer — end-to-end fine-tuning with AMP + gradient accumulation.
"""

import time
from datetime import datetime
from pathlib import Path
from typing import Dict, Tuple

import torch
import torch.nn as nn
from tqdm.auto import tqdm

from .config import Phase2Config
from .losses import SINGLE_HEADS, MULTI_HEADS
from .dataset_phase2 import EpochSubsetSampler


class Phase2Trainer:
    def __init__(
        self,
        config: Phase2Config,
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

        # Discriminative LR: backbone << heads
        self.optimizer = torch.optim.AdamW([
            {"params": list(model.backbone_parameters()), "lr": config.backbone_lr},
            {"params": list(model.head_parameters()), "lr": config.head_lr},
            {"params": loss_fn.parameters(), "lr": config.head_lr},
        ], weight_decay=config.weight_decay)

        # Scheduler: warmup + cosine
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

        # AMP
        self.scaler = torch.amp.GradScaler("cuda", enabled=config.use_amp)

        self.start_epoch = 1
        self.best_val_raw = float("inf")
        self.patience_counter = 0

        # Hierarchy buffers (from classifier inside model)
        self.cat_to_sub = model.classifier.cat_to_sub
        self.sub_to_type = model.classifier.sub_to_type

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
            "scaler_state_dict": self.scaler.state_dict(),
            "best_val_raw": self.best_val_raw,
            "patience_counter": self.patience_counter,
            "metrics": metrics,
        }

        torch.save(state, str(ckpt_dir / "latest.pt"))

        val_raw = metrics.get("val_raw_sum", float("inf"))
        if val_raw < self.best_val_raw:
            self.best_val_raw = val_raw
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
        self.loss_fn.load_state_dict(state["loss_fn_state_dict"], strict=False)
        if "scaler_state_dict" in state:
            self.scaler.load_state_dict(state["scaler_state_dict"])
        self.start_epoch = state["epoch"] + 1
        self.best_val_raw = state.get("best_val_raw", float("inf"))
        self.patience_counter = state.get("patience_counter", 0)
        print(f"  Resumed from epoch {state['epoch']} (best val raw_sum={self.best_val_raw:.4f})")

    # ------------------------------------------------------------------
    # Single epoch — train
    # ------------------------------------------------------------------
    def _run_train(self, pbar: tqdm) -> Tuple[dict, dict]:
        self.model.train()
        loss_sum: Dict[str, float] = {}
        correct = {h: 0 for h in SINGLE_HEADS}
        n_samples = 0
        accum = self.config.gradient_accumulation_steps

        self.optimizer.zero_grad()

        for step, batch in enumerate(self.train_loader):
            batch = {k: v.to(self.device, non_blocking=True) for k, v in batch.items()}
            bs = batch["pixel_values"].shape[0]

            with torch.amp.autocast("cuda", enabled=self.config.use_amp):
                outputs = self.model(batch["pixel_values"])
                loss, detail = self.loss_fn(
                    outputs, batch, self.cat_to_sub, self.sub_to_type
                )
                scaled_loss = loss / accum

            self.scaler.scale(scaled_loss).backward()

            if (step + 1) % accum == 0:
                self.scaler.unscale_(self.optimizer)
                nn.utils.clip_grad_norm_(
                    self.model.parameters(), self.config.max_grad_norm
                )
                self.scaler.step(self.optimizer)
                self.scaler.update()
                self.optimizer.zero_grad()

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

        # Flush leftover accumulated gradients
        if (step + 1) % accum != 0:
            self.scaler.unscale_(self.optimizer)
            nn.utils.clip_grad_norm_(
                self.model.parameters(), self.config.max_grad_norm
            )
            self.scaler.step(self.optimizer)
            self.scaler.update()
            self.optimizer.zero_grad()

        avg_loss = {k: v / n_samples for k, v in loss_sum.items()}
        acc = {h: correct[h] / n_samples for h in SINGLE_HEADS}
        return avg_loss, acc

    # ------------------------------------------------------------------
    # Single epoch — val
    # ------------------------------------------------------------------
    @torch.no_grad()
    def _run_val(self, pbar: tqdm) -> Tuple[dict, dict, dict]:
        self.model.eval()
        loss_sum: Dict[str, float] = {}
        correct = {h: 0 for h in SINGLE_HEADS}
        tp = {h: 0.0 for h in MULTI_HEADS}
        fp = {h: 0.0 for h in MULTI_HEADS}
        fn = {h: 0.0 for h in MULTI_HEADS}
        n_samples = 0

        for batch in self.val_loader:
            batch = {k: v.to(self.device, non_blocking=True) for k, v in batch.items()}
            bs = batch["pixel_values"].shape[0]

            with torch.amp.autocast("cuda", enabled=self.config.use_amp):
                outputs = self.model(batch["pixel_values"])
                _, detail = self.loss_fn(
                    outputs, batch, self.cat_to_sub, self.sub_to_type
                )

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
    # Main loop
    # ------------------------------------------------------------------
    def train(self):
        self._initialize_log()

        for epoch in range(self.start_epoch, self.config.num_epochs + 1):
            t0 = time.time()

            # Reshuffle epoch subset sampler
            sampler = self.train_loader.sampler
            if isinstance(sampler, EpochSubsetSampler):
                sampler.reshuffle()

            n_train = len(self.train_loader) * self.train_loader.batch_size
            n_val = len(self.val_loader.dataset)
            total_recs = n_train + n_val
            pbar = tqdm(
                total=total_recs,
                desc=f"Epoch {epoch}/{self.config.num_epochs} [Train]",
                unit="img",
            )

            train_loss, train_acc = self._run_train(pbar)

            pbar.set_description(f"Epoch {epoch}/{self.config.num_epochs} [Val]")
            val_loss, val_acc, val_f1 = self._run_val(pbar)

            self.scheduler.step()
            elapsed = time.time() - t0

            metrics = self._compile_metrics(
                train_loss, train_acc, val_loss, val_acc, val_f1
            )

            is_best = self.save_checkpoint(epoch, metrics)
            best_tag = " ★BEST" if is_best else ""

            pbar.set_postfix(
                v_raw=f"{metrics.get('val_raw_sum', 0):.4f}",
                cat=f"{val_acc['category']:.1%}",
                typ=f"{val_acc['type']:.1%}",
                tag=best_tag.strip(),
            )
            pbar.close()

            val_raw = metrics.get("val_raw_sum", 0)
            if is_best:
                print(f"  → ★ New best checkpoint saved! val_raw_sum={val_raw:.4f}")
            else:
                print(
                    f"  → No improvement (best={self.best_val_raw:.4f}, "
                    f"current={val_raw:.4f}, patience={self.patience_counter}/{self.config.early_stopping_patience})"
                )

            self._update_log(epoch, metrics, elapsed)

            patience = self.config.early_stopping_patience
            if patience > 0 and self.patience_counter >= patience:
                print(f"\nEarly stopping at epoch {epoch} — no improvement for {patience} epochs")
                break

        print(f"\nTraining complete — best val raw_sum: {self.best_val_raw:.4f}")

    # ------------------------------------------------------------------
    # Metrics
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
                f"\n---\n\n## Training Session — Phase 2 (End-to-End)\n\n"
                f"**Started**: {datetime.now():%Y-%m-%d %H:%M:%S}\n\n"
                f"### Configuration\n\n"
                f"| Parameter | Value |\n|-----------|-------|\n"
            )
            for k, v in vars(self.config).items():
                f.write(f"| {k} | {v} |\n")
            f.write("\n")

    def _update_log(self, epoch: int, m: dict, elapsed: float):
        bb_lr = self.optimizer.param_groups[0]["lr"]
        head_lr = self.optimizer.param_groups[1]["lr"]
        val_raw = m.get("val_raw_sum", 0)
        train_raw = m.get("train_raw_sum", 0)
        is_best = val_raw <= self.best_val_raw

        with open(self._log_path(), "a", encoding="utf-8") as f:
            f.write(f"\n---\n\n### Epoch {epoch}")
            if is_best:
                f.write(" ★")
            f.write("\n\n")
            f.write(
                f"**{elapsed:.0f}s** | LR bb={bb_lr:.6f} head={head_lr:.6f} "
                f"| raw_sum: train={train_raw:.4f} val={val_raw:.4f} "
                f"| gap={val_raw - train_raw:.4f}\n\n"
            )

            # Accuracy
            f.write("**Accuracy**: ")
            parts = []
            for h in SINGLE_HEADS:
                va = m.get(f"val_{h}_acc", 0)
                parts.append(f"{h}={va:.1%}")
            f.write(" | ".join(parts) + "\n\n")

            # F1
            f.write("**F1**: ")
            parts = []
            for h in MULTI_HEADS:
                f1 = m.get(f"val_{h}_f1", 0)
                parts.append(f"{h}={f1:.3f}")
            f.write(" | ".join(parts) + "\n\n")

            # Loss breakdown on notable epochs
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
