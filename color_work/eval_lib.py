"""Shared colour-evaluation helpers.

A predictor is any callable  predict(list_of_PIL_RGB_images) -> Tensor[B, C]
returning scores over CANONICAL_COLORS (higher = more likely the dominant
garment colour).  Metrics:

SSENSE val/test (clean labels from descriptions)
  dom_acc        top-1 == dominant colour (first colour of the description)
  dom_in_primary top-1 is one of the garment's own colours
  merged_dom_acc same as dom_acc with cream folded into white (fair for models
                 without a cream class)
Real-world (color_eval/realworld_gt.json)
  rw_acc         top-1 in the hand-labelled accept set
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Callable, Dict, List

import torch
from PIL import Image

sys.path.insert(0, ".")
from magic_eye.color_labels import CANONICAL_COLORS

C2I = {c: i for i, c in enumerate(CANONICAL_COLORS)}


def load_rgb(path) -> Image.Image:
    img = Image.open(path)
    if img.mode in ("RGBA", "LA", "P"):
        img = img.convert("RGBA")
        bg = Image.new("RGB", img.size, (255, 255, 255))
        bg.paste(img, mask=img.split()[3])
        return bg
    return img.convert("RGB")


def load_index(split: str, limit: int = 0) -> List[dict]:
    d = json.loads(Path("color_work/color_index.json").read_text(encoding="utf-8"))
    recs = [r for r in d["records"] if r["split"] == split]
    if limit:
        recs = recs[:limit]
    return recs


def _merge(c: str) -> str:
    return "white" if c == "cream" else c


class _PathDS(torch.utils.data.Dataset):
    """Standard eval preprocessing shared by every model: RGB (alpha → white),
    bicubic resize to 224, normalise mean=std=0.5 (SigLIP)."""

    def __init__(self, paths):
        from torchvision import transforms as T
        self.paths = list(paths)
        self.tf = T.Compose([T.Resize((224, 224), interpolation=T.InterpolationMode.BICUBIC),
                             T.ToTensor(), T.Normalize([0.5] * 3, [0.5] * 3)])

    def __len__(self):
        return len(self.paths)

    def __getitem__(self, i):
        return self.tf(load_rgb(self.paths[i]))


@torch.no_grad()
def run_predictor(predict: Callable, paths: List[str], batch_size: int = 64, workers: int = 6) -> torch.Tensor:
    """predict: Tensor[B,3,224,224] (normalised) -> Tensor[B,C] scores."""
    dl = torch.utils.data.DataLoader(_PathDS(paths), batch_size=batch_size, num_workers=workers,
                                     shuffle=False, persistent_workers=False)
    out = []
    for x in dl:
        out.append(predict(x).float().cpu())
    return torch.cat(out)


def ssense_metrics(scores: torch.Tensor, recs: List[dict]) -> Dict:
    top = scores.argmax(-1).tolist()
    n = len(recs)
    dom = inprim = merged = 0
    per_cls_tot, per_cls_ok = Counter(), Counter()
    confusion = Counter()
    for t, r in zip(top, recs):
        pred = CANONICAL_COLORS[t]
        g = r["primary"][0]
        per_cls_tot[g] += 1
        if pred == g:
            dom += 1
            per_cls_ok[g] += 1
        else:
            confusion[(g, pred)] += 1
        if pred in r["primary"]:
            inprim += 1
        if _merge(pred) == _merge(g):
            merged += 1
    per_cls = {c: round(per_cls_ok[c] / per_cls_tot[c], 3) for c in CANONICAL_COLORS if per_cls_tot[c]}
    macro = sum(per_cls.values()) / max(1, len(per_cls))
    return {
        "n": n,
        "dom_acc": round(dom / n, 4),
        "dom_in_primary": round(inprim / n, 4),
        "merged_dom_acc": round(merged / n, 4),
        "macro_recall": round(macro, 4),
        "per_class_recall": per_cls,
        "top_confusions": [f"{g}->{p}:{k}" for (g, p), k in confusion.most_common(15)],
    }


def realworld_eval(predict: Callable, merge_cream: bool = False, nobg: bool = False, workers: int = 2) -> Dict:
    """nobg=True uses the rembg(u2net) cut-outs in color_eval/nobg (alpha → white)."""
    gt = json.loads(Path("color_eval/realworld_gt.json").read_text(encoding="utf-8"))["items"]
    paths = [g["path"] for g in gt]
    if nobg:
        paths = [f"color_eval/nobg/{Path(p).stem}.png" for p in paths]
    scores = run_predictor(predict, paths, batch_size=16, workers=workers)
    ok = 0
    rows = []
    for g, s in zip(gt, scores):
        order = s.argsort(descending=True).tolist()
        pred = CANONICAL_COLORS[order[0]]
        acc = set(g["accept"])
        if merge_cream:
            acc = {_merge(a) for a in acc}
            hit = _merge(pred) in acc
        else:
            hit = pred in acc
        ok += hit
        prob = torch.softmax(s, -1) if s.min() < 0 or s.sum() > 1.5 else s
        rows.append({
            "path": g["path"], "accept": g["accept"], "pred": pred, "ok": bool(hit),
            "top3": [(CANONICAL_COLORS[i], round(float(s[i]), 3)) for i in order[:3]],
        })
    return {"rw_acc": round(ok / len(gt), 4), "n": len(gt), "rows": rows}
