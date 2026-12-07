"""
ColorPredictor — inference wrapper around ColorNet.

Output per image (same shape the Brain API already accepts):
    [{"color": "cream", "confidence": 91.3},      # dominant colour, always first
     {"color": "brown", "confidence": 64.0}, ...] # other garment colours (≤ 2)

Pipeline
  1. load image (transparent pixels → white)
  2. a flat off-white background (production images, e.g. (241,241,240)) is
     set to pure white = the SSENSE studio background seen in training
     (``whiten_bg``; no-op for any other background)
  3. background handling (``bg_mode``):
       "never"  use the photo as is
       "always" cut the garment out with rembg (u2net) and paste it on white
       "auto"   (default) plain light background (product shot) → as is;
                otherwise → "ensemble"
       "ensemble" average predictions of the raw photo and the cut-out
    Why not cut-out only: on hand-labelled phone photos the raw photo scored
    best (the background, e.g. white stripes of a bed sheet, is a reference for
    the lighting; a cut-out pasted on pure white makes a dim white shirt look
    grey / cream).  The ensemble keeps that reference and adds the clean
    cut-out evidence for unusual backgrounds.  See README §10.8.
  4. ColorNet forward + test-time augmentation (``tta``):
       "flip" (default) full image + horizontal flip
       "multi" 5 views — + centre crop 90 %, its flip, resize 256 → centre crop 224
       "none"
    "multi" is better on SSENSE test (+0.45 %, many on-model shots filling the
    frame) but worse on real production images (garment on a white background,
    color_eval/stylist_wardrobe_gt.json: 199/208 vs 203/208) — the crops cut away
    the white background, which is the lighting reference (a shaded white shirt
    then looks grey).  README §10.7.
  5. dominant colour = argmax of the dominant head (softmax);
     extra colours  = presence head (sigmoid) above per-colour thresholds
                      tuned on the validation split (thresholds.json)
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Union

import numpy as np
import torch
from PIL import Image
from torchvision import transforms as T
from torchvision.transforms import functional as TF

from .color_data import flat_background, load_rgb, plain_background_mask, whiten_background
from .color_model import build_color_net

ImageLike = Union[str, Path, Image.Image]


class ColorPredictor:
    def __init__(
        self,
        checkpoint: str = "checkpoints/color/best.pt",
        device: Optional[torch.device] = None,
        bg_mode: str = "auto",
        rembg_model: str = "u2net",
        thresholds_path: Optional[str] = None,
        tta: Union[bool, str] = "flip",
        max_colors: int = 3,
        whiten_bg: bool = True,
        whiten_mode: str = "replace",
        work_size: int = 512,
    ):
        self.device = device or torch.device("cuda" if torch.cuda.is_available() else "cpu")
        ckpt = torch.load(checkpoint, map_location="cpu")
        self.cfg = ckpt["config"]
        self.colors: List[str] = list(self.cfg["colors"])
        self.model = build_color_net(self.cfg, pretrained=False)
        self.model.load_state_dict(ckpt["model_state_dict"])
        self.model.to(self.device).eval()   # FP32: FP16 is ~9x slower on GTX 16xx (no tensor cores)
        self.size = self.cfg.get("image_size", 224)
        self.norm = T.Normalize(self.cfg.get("image_mean", [0.5] * 3), self.cfg.get("image_std", [0.5] * 3))
        self.bg_mode = bg_mode
        self.rembg_model = rembg_model
        self._rembg_session = None
        self.tta = {True: "flip", False: "none"}.get(tta, tta) if isinstance(tta, bool) else tta
        assert self.tta in ("none", "flip", "multi"), tta
        self.chunk = 64   # images per model call (VRAM)
        self.max_colors = max_colors
        self.whiten_bg = whiten_bg
        self.whiten_mode = whiten_mode
        self.work_size = work_size
        tp = Path(thresholds_path) if thresholds_path else Path(checkpoint).with_name("thresholds.json")
        thr = json.loads(tp.read_text(encoding="utf-8")) if tp.exists() else {}
        self.presence_thr = torch.tensor([float(thr.get("presence", {}).get(c, 0.5)) for c in self.colors])
        self.min_extra_conf = float(thr.get("min_extra_confidence", 0.0))

    # ------------------------------------------------------------------
    def _rembg(self, img: Image.Image) -> Image.Image:
        from rembg import new_session, remove
        if self._rembg_session is None:
            self._rembg_session = new_session(self.rembg_model)
        small = img.copy()
        small.thumbnail((1024, 1024))
        cut = remove(small, session=self._rembg_session)
        canvas = Image.new("RGB", cut.size, (255, 255, 255))
        canvas.paste(cut, mask=cut.split()[3])
        return canvas

    def _views(self, item: ImageLike) -> List[Image.Image]:
        """Images fed to the model for one input (1 or 2 views).
        Background analysis and the views use a copy reduced to ``work_size``
        (the model input is 224 px; full-resolution processing only cost time);
        rembg gets the full-resolution image."""
        if isinstance(item, Image.Image):
            had_alpha = item.mode in ("RGBA", "LA")
            full = item
            if had_alpha:
                rgba = item.convert("RGBA")
                full = Image.new("RGB", item.size, (255, 255, 255))
                full.paste(rgba, mask=rgba.split()[3])
            full = full.convert("RGB")
        else:
            with Image.open(item) as raw:
                had_alpha = raw.mode in ("RGBA", "LA") or (raw.mode == "P" and "transparency" in raw.info)
            full = load_rgb(item)
        work = full
        if max(work.size) > self.work_size:
            work = work.copy()
            work.thumbnail((self.work_size, self.work_size), Image.BICUBIC)
        a = np.asarray(work)
        bg, m = flat_background(a)          # flat light background (product shot) or None
        if bg is not None and self.whiten_bg:
            work = whiten_background(a, bg, m, self.whiten_mode)
        mode = self.bg_mode
        if mode == "never" or had_alpha:      # already cut out
            return [work]
        if mode == "always":
            return [self._rembg(full)]
        if mode == "ensemble":
            return [work, self._rembg(full)]
        # auto: flat or plain light background → as is, otherwise raw + cut-out.
        # A flat background is checked first: plain_background_mask() rejects
        # light garments on white (unreliable mask), which used to send white /
        # cream product shots to rembg for nothing.
        if bg is not None:
            return [work]
        if plain_background_mask(np.asarray(work.resize((224, 224), Image.BILINEAR))) is not None:
            return [work]
        return [work, self._rembg(full)]

    def _tta_views(self, img: Image.Image) -> torch.Tensor:
        """[V,3,S,S] normalised test-time views of one image."""
        s = self.size
        base = TF.to_tensor(img.resize((s, s), Image.BICUBIC))
        xs = [base]
        if self.tta in ("flip", "multi"):
            xs.append(base.flip(-1))
        if self.tta == "multi":
            w, h = img.size
            c = TF.to_tensor(img.crop((round(w * 0.05), round(h * 0.05), round(w * 0.95), round(h * 0.95)))
                             .resize((s, s), Image.BICUBIC))
            r = round(s * 256 / 224)
            xs += [c, c.flip(-1), TF.to_tensor(TF.center_crop(img.resize((r, r), Image.BICUBIC), s))]
        return torch.stack([self.norm(x) for x in xs])

    @torch.no_grad()
    def _forward(self, imgs: List[Image.Image]) -> Dict[str, torch.Tensor]:
        """Probabilities per image, averaged over its test-time views."""
        views = [self._tta_views(i) for i in imgs]
        nv = views[0].shape[0]
        x = torch.cat(views)
        dom, pres = [], []
        for k in range(0, len(x), self.chunk * nv):
            o = self.model(x[k:k + self.chunk * nv].to(self.device))
            dom.append(o["dominant"].float().softmax(-1).cpu())
            pres.append(o["presence"].float().sigmoid().cpu())
        dom = torch.cat(dom).view(len(imgs), nv, -1).mean(1)
        pres = torch.cat(pres).view(len(imgs), nv, -1).mean(1)
        return {"dominant": dom, "presence": pres}

    @torch.no_grad()
    def predict_proba(self, items: Sequence[ImageLike], batch_size: int = 16) -> Dict[str, torch.Tensor]:
        """Return dominant [N,C] and presence [N,C] probabilities."""
        doms, pres = [], []
        for s in range(0, len(items), batch_size):
            views, owner = [], []
            for k, it in enumerate(items[s:s + batch_size]):
                for v in self._views(it):
                    views.append(v)
                    owner.append(k)
            o = self._forward(views)
            n = len(items[s:s + batch_size])
            owner_t = torch.tensor(owner)
            for k in range(n):
                sel = owner_t == k
                doms.append(o["dominant"][sel].mean(0))
                pres.append(o["presence"][sel].mean(0))
        return {"dominant": torch.stack(doms), "presence": torch.stack(pres)}

    def decode(self, dom: torch.Tensor, pres: torch.Tensor) -> List[dict]:
        """Probabilities of one image → ordered colour list."""
        d = int(dom.argmax())
        out = [{"color": self.colors[d], "confidence": round(float(dom[d]) * 100, 1)}]
        extra = [(float(pres[c]), c) for c in range(len(self.colors))
                 if c != d and pres[c] >= self.presence_thr[c] and pres[c] * 100 >= self.min_extra_conf]
        extra.sort(reverse=True)
        for p, c in extra[: self.max_colors - 1]:
            out.append({"color": self.colors[c], "confidence": round(p * 100, 1)})
        return out

    def predict(self, items: Sequence[ImageLike], batch_size: int = 16) -> List[List[dict]]:
        pr = self.predict_proba(items, batch_size)
        return [self.decode(d, p) for d, p in zip(pr["dominant"], pr["presence"])]
