"""
ColorNet data pipeline: clean colour labels + colour-safe augmentation.

Augmentation rules (colour is the label, so it must not be altered):
  * NO hue jitter (the old Phase 2 pipeline used hue=0.05 ≈ ±18°, enough to
    turn blue into teal or red into orange while keeping the label)
  * only mild brightness / contrast / saturation / white-balance / gamma
  * background replacement — product shots are on a plain light background,
    real wardrobe photos are taken on bed sheets, floors, tables ...  The
    garment is cut out with a background-distance mask and pasted on a random
    solid colour, plaid / stripes (bed sheets), noise texture, or a pure white
    / light grey card (what rembg + compositing produces at inference)
  * geometric: random resized crop, flip, small rotation, random shadow
"""

from __future__ import annotations

import math
import random
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np
import torch
from PIL import Image, ImageFilter
from scipy import ndimage
from torch.utils.data import Dataset
from torchvision import transforms as T
from torchvision.transforms import functional as TF

MEAN = [0.5, 0.5, 0.5]
STD = [0.5, 0.5, 0.5]
IMAGE_SIZE = 224


# ---------------------------------------------------------------------------
# Loading
# ---------------------------------------------------------------------------

def load_rgb(path, bg=(255, 255, 255)) -> Image.Image:
    """Load an image as RGB; transparent pixels are composited onto *bg*."""
    img = Image.open(path)
    if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
        img = img.convert("RGBA")
        canvas = Image.new("RGB", img.size, bg)
        canvas.paste(img, mask=img.split()[3])
        return canvas
    return img.convert("RGB")


# ---------------------------------------------------------------------------
# Foreground mask for plain-background product shots
# ---------------------------------------------------------------------------

def plain_background_mask(arr: np.ndarray, thr: float = 18.0) -> Optional[np.ndarray]:
    """Return a bool foreground mask, or None when the background is not plain
    enough or the mask is implausible (e.g. white garment on white)."""
    h, w, _ = arr.shape
    border = np.concatenate([arr[:2].reshape(-1, 3), arr[-2:].reshape(-1, 3),
                             arr[:, :2].reshape(-1, 3), arr[:, -2:].reshape(-1, 3)]).astype(np.float32)
    bg = np.median(border, axis=0)
    # plain background: most border pixels close to the median, and light
    close = (np.abs(border - bg).max(1) < thr).mean()
    if close < 0.6 or bg.mean() < 170:
        return None
    dist = np.abs(arr.astype(np.float32) - bg).max(2)
    raw = dist > thr
    fg = ndimage.binary_opening(raw, iterations=1)
    fg = ndimage.binary_closing(fg, iterations=2)
    fg = ndimage.binary_fill_holes(fg)
    frac = fg.mean()
    if frac < 0.08 or frac > 0.92:
        return None
    # garment pixels that look like background (filled holes / near-bg colour)
    # mean the cut-out is unreliable (light garment on light background)
    if (fg & ~raw).sum() > 0.12 * fg.sum():
        return None
    # holes that were NOT filled (open contours) leak the new background in
    inner = ndimage.binary_erosion(ndimage.binary_fill_holes(ndimage.binary_closing(raw, iterations=6)), iterations=2)
    if (inner & ~fg).sum() > 0.05 * max(1, inner.sum()):
        return None
    return ndimage.binary_erosion(fg, iterations=1)


# ---------------------------------------------------------------------------
# Random backgrounds
# ---------------------------------------------------------------------------

def _rand_color(rng: random.Random, light: bool = False) -> np.ndarray:
    if light:
        v = rng.uniform(215, 255)
        tint = np.array([rng.uniform(-6, 6) for _ in range(3)])
        return np.clip(v + tint, 0, 255)
    import colorsys
    h, s, v = rng.random(), rng.uniform(0, 0.9), rng.uniform(0.15, 1.0)
    return np.array(colorsys.hsv_to_rgb(h, s, v)) * 255


BG_WEIGHTS = {
    # v1/v2: robustness to real wardrobe photos (bed sheets, floors …)
    "mixed": [3, 1.5, 2, 2, 1, 1],
    # production images are garments on a flat white / off-white background
    "studio": [0.5, 0.25, 0.5, 6, 0.25, 0.5],
}


def random_background(h: int, w: int, rng: random.Random, style: str = "mixed") -> np.ndarray:
    kind = rng.choices(["plaid", "stripes", "solid", "light", "noise", "gradient"],
                       weights=BG_WEIGHTS[style])[0]
    if kind in ("solid", "light"):
        return np.broadcast_to(_rand_color(rng, light=kind == "light"), (h, w, 3)).copy()
    if kind in ("plaid", "stripes"):
        base = _rand_color(rng, light=rng.random() < 0.6)
        c1, c2 = _rand_color(rng), _rand_color(rng)
        period = rng.randint(14, 60)
        width = rng.randint(3, max(4, period // 2))
        yy, xx = np.mgrid[0:h, 0:w]
        ang = rng.uniform(-0.3, 0.3)
        u = (xx * math.cos(ang) + yy * math.sin(ang)) % period < width
        v = (-xx * math.sin(ang) + yy * math.cos(ang)) % period < width
        img = np.broadcast_to(base, (h, w, 3)).astype(np.float32).copy()
        a = rng.uniform(0.5, 1.0)
        img[u] = img[u] * (1 - a) + c1 * a
        if kind == "plaid":
            img[v] = img[v] * (1 - a) + c2 * a
            img[u & v] = (c1 + c2) / 2 * a + img[u & v] * (1 - a)
        return img
    if kind == "noise":
        base = _rand_color(rng)
        small = np.random.default_rng(rng.randint(0, 1 << 30)).normal(0, rng.uniform(8, 35), (h // 8 + 1, w // 8 + 1, 3))
        noise = np.kron(small, np.ones((8, 8, 1)))[:h, :w]
        return np.clip(base + noise, 0, 255)
    # gradient
    c1, c2 = _rand_color(rng), _rand_color(rng)
    t = np.linspace(0, 1, h)[:, None, None] if rng.random() < 0.5 else np.linspace(0, 1, w)[None, :, None]
    return np.broadcast_to(c1 * (1 - t) + c2 * t, (h, w, 3)).copy()


LIGHT_COLORS = {"white", "cream", "silver"}


def replace_background(img: Image.Image, rng: random.Random, style: str = "mixed") -> Image.Image:
    arr = np.asarray(img)
    fg = plain_background_mask(arr)
    if fg is None:
        return img
    h, w = fg.shape
    bg = random_background(h, w, rng, style)
    m = Image.fromarray((fg * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(rng.uniform(0.3, 1.2)))
    m = np.asarray(m).astype(np.float32)[..., None] / 255.0
    out = arr.astype(np.float32) * m + bg * (1 - m)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


# ---------------------------------------------------------------------------
# Photometric (colour-safe)
# ---------------------------------------------------------------------------

def photometric(x: torch.Tensor, rng: random.Random) -> torch.Tensor:
    """x: [3,H,W] in [0,1]."""
    x = TF.adjust_brightness(x, rng.uniform(0.85, 1.15))
    x = TF.adjust_contrast(x, rng.uniform(0.85, 1.15))
    x = TF.adjust_saturation(x, rng.uniform(0.9, 1.1))
    gains = torch.tensor([rng.uniform(0.97, 1.03) for _ in range(3)]).view(3, 1, 1)
    x = (x * gains).clamp(0, 1)
    x = x.clamp(min=1e-4) ** rng.uniform(0.9, 1.1)
    if rng.random() < 0.25:  # soft shadow from one side
        h, w = x.shape[1:]
        t = torch.linspace(0, 1, w if rng.random() < 0.5 else h)
        if rng.random() < 0.5:
            t = t.flip(0)
        dark = 1 - rng.uniform(0.1, 0.35) * t
        x = x * (dark.view(1, 1, -1) if len(t) == w else dark.view(1, -1, 1))
    return x.clamp(0, 1)


# ---------------------------------------------------------------------------
# Real-photo capture simulation
# ---------------------------------------------------------------------------
# Measured gap (white garments): studio SSENSE  lum 237, R-B -2
#                                phone photos   lum ~213, R-B +6..+9 (indoor light)
# → phone whites sit between studio white and studio cream.  The simulation
# darkens / warms the garment so the model learns that a dim, warm-lit white
# shirt is still white.

def border_bright_background(arr: np.ndarray, level: int = 250) -> np.ndarray:
    """Pure-white studio background: bright pixels connected to the border."""
    bright = arr.min(2) >= level
    lab, _ = ndimage.label(bright)
    border = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    border = border[border > 0]
    return np.isin(lab, border)


def flat_background(arr: np.ndarray, tol: float = 8.0, min_level: float = 200.0):
    """Production images are a garment on a perfectly flat light background
    (e.g. (241,241,240)).  Returns (bg_colour, mask of background pixels =
    close to the border colour AND connected to the border) or (None, None)."""
    border = np.concatenate([arr[:2].reshape(-1, 3), arr[-2:].reshape(-1, 3),
                             arr[:, :2].reshape(-1, 3), arr[:, -2:].reshape(-1, 3)]).astype(np.float32)
    bg = np.median(border, axis=0)
    if (np.abs(border - bg).max(1) <= tol).mean() < 0.9 or bg.min() < min_level:
        return None, None
    near = np.abs(arr.astype(np.float32) - bg).max(2) <= tol
    lab, _ = ndimage.label(near)
    ids = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    return bg, np.isin(lab, ids[ids > 0])


def whiten_background(a: np.ndarray, bg: np.ndarray, m: np.ndarray, mode: str = "replace") -> Image.Image:
    """Background (colour *bg*, mask *m* from flat_background) → pure white.
    mode="replace": only the background changes, the garment is not touched
    mode="gain":    the background is taken as the white reference — the whole
                    image is scaled per channel so that the background becomes 255"""
    if bg.min() >= 254:
        return Image.fromarray(a)
    out = a.astype(np.float32)
    if mode == "gain":
        out = out * (255.0 / np.maximum(bg, 1.0))
        return Image.fromarray(np.clip(np.where(m[..., None], 255.0, out), 0, 255).astype(np.uint8))
    edge = ndimage.binary_dilation(m, iterations=1) & ~m      # anti-aliased ring: half un-blend
    out[edge] += 0.5 * (255.0 - bg)
    out[m] = 255.0
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def whiten_flat_background(img: Image.Image, tol: float = 8.0, mode: str = "replace") -> Image.Image:
    """Set a flat off-white background (production images, e.g. (241,241,240))
    to pure white = the SSENSE studio background the model was trained on.
    No-op when the background is not flat and light."""
    a = np.asarray(img.convert("RGB"))
    bg, m = flat_background(a, tol)
    if bg is None:
        return img
    return whiten_background(a, bg, m, mode)


def capture_simulation(img: Image.Image, rng: random.Random, garment_only: bool,
                       exposure_range=(0.78, 1.0), warm_range=(-0.02, 0.05)) -> Image.Image:
    """garment_only=True  → like a rembg cut-out pasted on white (background kept)
    garment_only=False → like a photo taken under the same light (whole frame).
    warm > 0: indoor (warm) light, warm < 0: cool daylight / shade."""
    a = np.asarray(img).astype(np.float32)
    exposure = rng.uniform(*exposure_range)
    warm = rng.uniform(*warm_range)
    out = a * (np.array([1 + warm, 1.0, 1 - warm], dtype=np.float32) * exposure)
    contrast = rng.uniform(0.85, 1.0)
    m = out.mean()
    out = (out - m) * contrast + m
    if garment_only:
        bg = border_bright_background(a.astype(np.uint8))
        out[bg] = a[bg]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


# ---------------------------------------------------------------------------
# Dataset
# ---------------------------------------------------------------------------

class ColorDataset(Dataset):
    """Each sample: pixel_values, dominant (long), presence [C], presence_mask [C]."""

    def __init__(
        self,
        records: List[dict],
        colors: Sequence[str],
        train: bool,
        bg_aug_prob: float = 0.5,
        seed: int = 0,
        capture_sim_prob: float = 0.0,
        garment_only_prob: float = 0.5,
        exposure_range=(0.78, 1.0),
        warm_range=(-0.02, 0.05),
        bg_style: str = "mixed",
    ):
        self.paths = [r["path"] for r in records]
        c2i = {c: i for i, c in enumerate(colors)}
        C = len(colors)
        n = len(records)
        self.dominant = torch.tensor([c2i[r["primary"][0]] for r in records], dtype=torch.long)
        self.presence = torch.zeros(n, C, dtype=torch.uint8)
        self.ignore = torch.zeros(n, C, dtype=torch.uint8)
        for j, r in enumerate(records):
            for c in r["primary"]:
                self.presence[j, c2i[c]] = 1
            for c in r.get("secondary", []):
                if c in c2i and c not in r["primary"]:
                    self.ignore[j, c2i[c]] = 1
        # light garments cannot be cut out reliably from a light background
        self.light = [r["primary"][0] in LIGHT_COLORS for r in records]
        self.train = train
        self.bg_aug_prob = bg_aug_prob
        self.capture_sim_prob = capture_sim_prob
        self.garment_only_prob = garment_only_prob
        self.exposure_range = tuple(exposure_range)
        self.warm_range = tuple(warm_range)
        self.bg_style = bg_style
        self.seed = seed
        self.norm = T.Normalize(MEAN, STD)
        self.geo = T.Compose([
            T.RandomResizedCrop(IMAGE_SIZE, scale=(0.55, 1.0), ratio=(0.8, 1.25),
                                interpolation=T.InterpolationMode.BICUBIC),
            T.RandomHorizontalFlip(),
        ])

    def __len__(self) -> int:
        return len(self.paths)

    def _load(self, i: int, rng: random.Random) -> torch.Tensor:
        img = load_rgb(self.paths[i])
        if img.size != (IMAGE_SIZE, IMAGE_SIZE):
            img = img.resize((IMAGE_SIZE, IMAGE_SIZE), Image.BICUBIC)
        if not self.train:
            return self.norm(TF.to_tensor(img))
        replaced = False
        if not self.light[i] and rng.random() < self.bg_aug_prob:
            out = replace_background(img, rng, self.bg_style)
            replaced = out is not img
            img = out
        if rng.random() < self.capture_sim_prob:
            # on a replaced background: whole-frame lighting (raw photo);
            # on the studio background: half cut-out-on-white, half whole frame
            img = capture_simulation(img, rng, garment_only=(not replaced) and rng.random() < self.garment_only_prob,
                                     exposure_range=self.exposure_range, warm_range=self.warm_range)
        if rng.random() < 0.3:
            fill = tuple(int(v) for v in np.asarray(img)[0, 0])
            img = img.rotate(rng.uniform(-12, 12), resample=Image.BICUBIC, fillcolor=fill)
        img = self.geo(img)
        x = photometric(TF.to_tensor(img), rng)
        return self.norm(x)

    def __getitem__(self, i: int) -> Dict[str, torch.Tensor]:
        rng = random.Random((self.seed * 1_000_003 + i * 7919 + random.getrandbits(32)) & 0xFFFFFFFF)
        try:
            x = self._load(i, rng)
        except Exception:
            x = torch.zeros(3, IMAGE_SIZE, IMAGE_SIZE)
        return {
            "pixel_values": x,
            "dominant": self.dominant[i],
            "presence": self.presence[i].float(),
            "presence_weight": (1 - self.ignore[i]).float(),
        }
