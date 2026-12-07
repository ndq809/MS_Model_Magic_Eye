"""
Train ColorNet — the dedicated garment-colour model.

    python train_color.py                       # full run (defaults below)
    python train_color.py --max-steps 200 --eval-limit 2000   # smoke test

Data   : color_work/color_index.json (built by color_work/build_color_index.py)
         clean colour labels parsed from descriptions (magic_eye/color_labels.py)
Output : <out-dir>/best.pt (best val score), final.pt (last step), latest.pt (+ optimizer)
         + color_work/results/<run>.json
"""

from __future__ import annotations

import argparse
import json
import math
import random
import sys
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import DataLoader

sys.path.insert(0, ".")
sys.path.insert(0, "color_work")

from magic_eye.color_data import ColorDataset
from magic_eye.color_labels import CANONICAL_COLORS
from magic_eye.color_model import build_color_net


def parse_args():
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", default="color_work/color_index.json")
    ap.add_argument("--out-dir", default="checkpoints/color")
    ap.add_argument("--run-name", default="")
    ap.add_argument("--init", default="phase2", choices=["phase2", "siglip"])
    ap.add_argument("--phase2-ckpt", default="checkpoints/phase2/best.pt")
    ap.add_argument("--epochs", type=float, default=2.0)
    ap.add_argument("--max-steps", type=int, default=0)
    ap.add_argument("--batch-size", type=int, default=48)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--unfreeze-layers", type=int, default=6)
    ap.add_argument("--backbone-lr", type=float, default=3e-5)
    ap.add_argument("--layer-decay", type=float, default=0.8)
    ap.add_argument("--head-lr", type=float, default=1e-3)
    ap.add_argument("--weight-decay", type=float, default=0.05)
    ap.add_argument("--warmup-steps", type=int, default=400)
    ap.add_argument("--label-smoothing", type=float, default=0.05)
    ap.add_argument("--class-weight-power", type=float, default=0.4)
    ap.add_argument("--presence-weight", type=float, default=0.5)
    ap.add_argument("--bg-aug-prob", type=float, default=0.5)
    ap.add_argument("--capture-sim-prob", type=float, default=0.0,
                    help="real-photo lighting simulation (darker / warmer garment)")
    ap.add_argument("--garment-only-prob", type=float, default=0.5,
                    help="capture sim on the garment only, background kept white (= cut-out on white)")
    ap.add_argument("--exposure-range", type=float, nargs=2, default=[0.78, 1.0])
    ap.add_argument("--warm-range", type=float, nargs=2, default=[-0.02, 0.05],
                    help="white-balance shift: >0 warm (indoor), <0 cool (daylight / shade)")
    ap.add_argument("--bg-style", default="mixed", choices=["mixed", "studio"],
                    help="replacement backgrounds: mixed (bed sheets, floors …) or studio (mostly flat light)")
    ap.add_argument("--init-from", default="", help="ColorNet checkpoint to fine-tune from")
    ap.add_argument("--eval-every", type=int, default=0, help="steps; 0 = once per epoch")
    ap.add_argument("--eval-limit", type=int, default=0, help="val images used for model selection (0 = all)")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--resume", default="")
    return ap.parse_args()


# ---------------------------------------------------------------------------
def class_weights(records, power: float) -> torch.Tensor:
    cnt = Counter(r["primary"][0] for r in records)
    freq = torch.tensor([cnt.get(c, 0) + 1 for c in CANONICAL_COLORS], dtype=torch.float)
    w = freq.pow(-power)
    w = w / (w * freq).sum() * freq.sum()        # mean weight per *sample* = 1
    return w


def presence_pos_weight(records) -> torch.Tensor:
    cnt = Counter(c for r in records for c in r["primary"])
    n = len(records)
    pw = [min(10.0, math.sqrt((n - cnt.get(c, 0) + 1) / (cnt.get(c, 0) + 1))) for c in CANONICAL_COLORS]
    return torch.tensor(pw)


def param_groups(model, args):
    groups = []
    layers = model.backbone.encoder.layers
    n_layers = len(layers)
    no_decay = lambda n: n.endswith(".bias") or "norm" in n.lower() or "layernorm" in n.lower()
    seen = set()
    # backbone: layer-wise lr decay (top layer = backbone_lr)
    for i in range(n_layers - args.unfreeze_layers, n_layers):
        scale = args.layer_decay ** (n_layers - 1 - i)
        for nm, p in layers[i].named_parameters():
            if p.requires_grad:
                groups.append({"params": [p], "lr": args.backbone_lr * scale,
                               "weight_decay": 0.0 if no_decay(nm) else args.weight_decay})
                seen.add(id(p))
    for mod in (model.backbone.post_layernorm, model.backbone.head):
        for nm, p in mod.named_parameters():
            if p.requires_grad and id(p) not in seen:
                groups.append({"params": [p], "lr": args.backbone_lr,
                               "weight_decay": 0.0 if no_decay(nm) else args.weight_decay})
                seen.add(id(p))
    head_decay, head_nodecay = [], []
    for nm, p in model.named_parameters():
        if nm.startswith("backbone.") or not p.requires_grad:
            continue
        (head_nodecay if (no_decay(nm) or nm == "queries") else head_decay).append(p)
    groups.append({"params": head_decay, "lr": args.head_lr, "weight_decay": args.weight_decay})
    groups.append({"params": head_nodecay, "lr": args.head_lr, "weight_decay": 0.0})
    for g in groups:
        g["base_lr"] = g["lr"]
    return groups


@torch.no_grad()
def evaluate(model, dev, val_recs, tta: bool = True):
    from eval_lib import run_predictor, ssense_metrics, realworld_eval
    model.eval()

    def predict(x):
        # FP32 on purpose: GTX 16xx has no tensor cores, cuBLAS FP16 is ~9x slower than FP32
        x = x.to(dev, non_blocking=True)
        z = model(x)["dominant"].float().softmax(-1)
        if tta:
            z = (z + model(x.flip(-1))["dominant"].float().softmax(-1)) / 2
        return z

    res = {}
    if val_recs:
        # workers=0: the training loader's workers are still alive, extra
        # worker processes (each importing CUDA torch) exhaust Windows commit memory
        s = run_predictor(predict, [r["path"] for r in val_recs], batch_size=64, workers=0)
        res["val"] = ssense_metrics(s, val_recs)
    res["rw_raw"] = realworld_eval(predict, nobg=False, workers=0)
    res["rw_nobg"] = realworld_eval(predict, nobg=True, workers=0)
    model.train()
    return res


def log(msg, fh=None):
    line = f"[{datetime.now():%H:%M:%S}] {msg}"
    print(line, flush=True)
    if fh:
        fh.write(line + "\n")
        fh.flush()


# ---------------------------------------------------------------------------
def main():
    args = parse_args()
    random.seed(args.seed)
    torch.manual_seed(args.seed)
    dev = torch.device("cuda")
    run = args.run_name or datetime.now().strftime("color_%Y%m%d_%H%M")
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    Path("color_work/results").mkdir(parents=True, exist_ok=True)
    fh = open(f"color_work/results/{run}.log", "a", encoding="utf-8")

    data = json.loads(Path(args.index).read_text(encoding="utf-8"))
    assert data["colors"] == CANONICAL_COLORS
    train_recs = [r for r in data["records"] if r["split"] == "train"]
    val_recs = [r for r in data["records"] if r["split"] == "val"]
    del data
    if args.eval_limit:
        val_recs = random.Random(0).sample(val_recs, min(args.eval_limit, len(val_recs)))
    log(f"run={run} train={len(train_recs)} val={len(val_recs)} args={vars(args)}", fh)

    cfg = {
        "colors": CANONICAL_COLORS,
        "backbone_name": "google/siglip-base-patch16-224",
        "unfreeze_layers": args.unfreeze_layers,
        "d": 256, "n_queries": 4, "n_heads": 8, "dropout": 0.1,
        "image_mean": [0.5, 0.5, 0.5], "image_std": [0.5, 0.5, 0.5], "image_size": 224,
    }
    model = build_color_net(cfg)
    if args.init_from:
        st = torch.load(args.init_from, map_location="cpu")
        model.load_state_dict(st["model_state_dict"])
        log(f"weights initialised from ColorNet checkpoint {args.init_from} (step {st.get('step')})", fh)
    elif args.init == "phase2":
        missing, unexpected = model.load_backbone_from_phase2(args.phase2_ckpt)
        log(f"backbone init from Phase 2: missing={len(missing)} unexpected={len(unexpected)}", fh)
    model.to(dev)

    cw = class_weights(train_recs, args.class_weight_power).to(dev)
    pw = presence_pos_weight(train_recs).to(dev)
    log("class weights: " + ", ".join(f"{c}={w:.2f}" for c, w in zip(CANONICAL_COLORS, cw.tolist())), fh)

    train_ds = ColorDataset(train_recs, CANONICAL_COLORS, train=True, bg_aug_prob=args.bg_aug_prob,
                            seed=args.seed, capture_sim_prob=args.capture_sim_prob,
                            garment_only_prob=args.garment_only_prob, exposure_range=args.exposure_range,
                            warm_range=args.warm_range, bg_style=args.bg_style)
    del train_recs
    dl = DataLoader(train_ds, batch_size=args.batch_size, shuffle=True, num_workers=args.workers,
                    pin_memory=True, drop_last=True, persistent_workers=True, prefetch_factor=4)

    steps_per_epoch = len(dl)
    total_steps = args.max_steps or int(steps_per_epoch * args.epochs)
    opt = torch.optim.AdamW(param_groups(model, args), betas=(0.9, 0.999))
    torch.backends.cudnn.benchmark = True

    def lr_at(step):
        if step < args.warmup_steps:
            return (step + 1) / args.warmup_steps
        t = (step - args.warmup_steps) / max(1, total_steps - args.warmup_steps)
        return 0.02 + 0.98 * 0.5 * (1 + math.cos(math.pi * min(1.0, t)))

    step, best, history = 0, -1.0, []
    if args.resume:
        st = torch.load(args.resume, map_location="cpu")
        model.load_state_dict(st["model_state_dict"])
        opt.load_state_dict(st["optimizer_state_dict"])
        step, best, history = st["step"], st.get("best", -1.0), st.get("history", [])
        log(f"resumed at step {step}", fh)

    eval_every = args.eval_every or steps_per_epoch
    log(f"steps/epoch={steps_per_epoch} total_steps={total_steps} eval_every={eval_every}", fh)

    model.train()
    t0 = time.time()
    run_loss = run_acc = 0.0
    n_run = 0
    done = False
    while not done:
        for batch in dl:
            x = batch["pixel_values"].to(dev, non_blocking=True)
            y = batch["dominant"].to(dev, non_blocking=True)
            pres = batch["presence"].to(dev, non_blocking=True)
            pres_w = batch["presence_weight"].to(dev, non_blocking=True)
            for g in opt.param_groups:
                g["lr"] = g["base_lr"] * lr_at(step)
            out = model(x)   # FP32 (see evaluate())
            dom = out["dominant"].float()
            l_dom = F.cross_entropy(dom, y, weight=cw, label_smoothing=args.label_smoothing)
            l_pres = (F.binary_cross_entropy_with_logits(out["presence"].float(), pres, pos_weight=pw,
                                                         reduction="none") * pres_w).sum() / pres_w.sum()
            loss = l_dom + args.presence_weight * l_pres
            opt.zero_grad(set_to_none=True)
            loss.backward()
            nn.utils.clip_grad_norm_([p for g in opt.param_groups for p in g["params"]], 1.0)
            opt.step()
            step += 1
            run_loss += loss.item()
            run_acc += (dom.argmax(-1) == y).float().mean().item()
            n_run += 1
            if step % 100 == 0:
                el = time.time() - t0
                log(f"step {step}/{total_steps} loss={run_loss / n_run:.4f} train_acc={run_acc / n_run:.4f} "
                    f"lr_head={opt.param_groups[-1]['lr']:.2e} {el / step:.3f}s/step "
                    f"eta={el / step * (total_steps - step) / 60:.0f}min", fh)
                run_loss = run_acc = 0.0
                n_run = 0
            if step % eval_every == 0 or step >= total_steps:
                res = evaluate(model, dev, val_recs)
                v = res.get("val", {})
                score = v.get("dom_acc", 0) + 0.25 * v.get("macro_recall", 0)
                summ = {"step": step, "val_dom_acc": v.get("dom_acc"), "val_in_primary": v.get("dom_in_primary"),
                        "val_macro_recall": v.get("macro_recall"), "rw_raw": res["rw_raw"]["rw_acc"],
                        "rw_nobg": res["rw_nobg"]["rw_acc"], "score": round(score, 4)}
                history.append(summ)
                log(f"EVAL {json.dumps(summ)}", fh)
                log(f"  confusions: {v.get('top_confusions', [])[:10]}", fh)
                log(f"  rw_nobg misses: {[(Path(r['path']).stem, r['accept'][0], r['pred']) for r in res['rw_nobg']['rows'] if not r['ok']]}", fh)
                state = {"model_state_dict": model.state_dict(), "optimizer_state_dict": opt.state_dict(),
                         "step": step, "best": best,
                         "history": history, "config": cfg, "args": vars(args)}
                torch.save(state, out_dir / "latest.pt")
                if score > best:
                    best = score
                    state["best"] = best
                    torch.save({"model_state_dict": model.state_dict(), "config": cfg, "step": step,
                                "metrics": summ, "val_full": v, "history": history, "args": vars(args)},
                               out_dir / "best.pt")
                    log(f"  ★ new best score={score:.4f}", fh)
                Path(f"color_work/results/{run}.json").write_text(
                    json.dumps({"history": history, "last": res}, indent=1), encoding="utf-8")
            if step >= total_steps:
                done = True
                break
    # weights at the last step (no optimizer state) — the released v2 model is the
    # last step of the capture-simulation fine-tune, not the best-val step (README §10.6)
    torch.save({"model_state_dict": model.state_dict(), "config": cfg, "step": step,
                "metrics": history[-1] if history else {}, "history": history, "args": vars(args)},
               out_dir / "final.pt")
    log(f"done in {(time.time() - t0) / 60:.1f} min; best score={best:.4f}", fh)
    fh.close()


if __name__ == "__main__":
    main()
