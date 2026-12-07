"""Speed: old colour source (Phase 2 forward) vs ColorNet.

    python color_work/bench_speed.py <production image folder>
"""
import gc
import sys
import time
from pathlib import Path

import torch

sys.path.insert(0, ".")


def timeit(fn, n_warm=2, n=10):
    for _ in range(n_warm):
        fn()
    if torch.cuda.is_available():
        torch.cuda.synchronize()
    t = time.perf_counter()
    for _ in range(n):
        fn()
    if torch.cuda.is_available():
        torch.cuda.synchronize()
    return (time.perf_counter() - t) / n


@torch.no_grad()
def main():
    folder = Path(sys.argv[1])
    paths = sorted(str(p) for p in folder.iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg"))
    from magic_eye.config import Phase2Config
    from magic_eye.model_phase2 import MagicEyePhase2
    from magic_eye.taxonomy import build_taxonomy
    from magic_eye.color_predictor import ColorPredictor
    from magic_eye.color_data import load_rgb, whiten_flat_background

    tax = build_taxonomy(Path("anchor_items.json"), Path("MS_Model.xlsx"))[0]
    gc.collect()
    c = Phase2Config()
    p2 = MagicEyePhase2(taxonomy=tax, backbone_name=c.backbone_name, embedding_dim=c.embedding_dim,
                        hidden_dim=c.hidden_dim, hard_head_hidden_dim=c.hard_head_hidden_dim,
                        dropout=c.dropout, unfreeze_layers=c.unfreeze_layers)
    p2.load_state_dict(torch.load("checkpoints/phase2/best.pt", map_location="cpu")["model_state_dict"])
    t = time.perf_counter()
    cp = ColorPredictor("checkpoints/color/best.pt", device=torch.device("cpu"))
    print(f"ColorNet load: {time.perf_counter() - t:.1f}s")

    def p2_fwd(x):
        emb = p2.backbone(pixel_values=x).pooler_output
        return p2.classifier(torch.nn.functional.normalize(emb, dim=-1))

    for dev_name in ("cuda", "cpu"):
        dev = torch.device(dev_name)
        p2.to(dev).eval()
        cp.model.to(dev)
        cp.device = dev
        for bs in (16, 1):
            x = torch.randn(bs, 3, 224, 224, device=dev)
            n = 10 if dev_name == "cuda" else (3 if bs == 16 else 10)
            t_p2 = timeit(lambda: p2_fwd(x), n=n) / bs * 1000
            t_cn = timeit(lambda: cp.model(x), n=n) / bs * 1000
            print(f"[{dev_name} batch {bs:2d}] Phase 2 forward {t_p2:6.1f} ms/img | ColorNet forward 1 view {t_cn:6.1f} ms/img"
                  f" → flip TTA (2 views) {2 * t_cn:6.1f} ms/img", flush=True)
    p2.to("cpu")

    # CPU preprocessing of the colour predictor on real production images
    sub = paths[:64]
    t = time.perf_counter()
    imgs = [load_rgb(p) for p in sub]
    t_load = (time.perf_counter() - t) / len(sub) * 1000
    t = time.perf_counter()
    imgs = [whiten_flat_background(i) for i in imgs]
    t_white = (time.perf_counter() - t) / len(sub) * 1000
    t = time.perf_counter()
    for i in imgs:
        cp._tta_views(i)
    t_views = (time.perf_counter() - t) / len(sub) * 1000
    print(f"preprocessing per image: load {t_load:.1f} ms, whiten {t_white:.1f} ms, resize+TTA views {t_views:.1f} ms")

    # end-to-end predictor (as inference.py calls it) on GPU and CPU
    for dev_name, n_img in (("cuda", len(paths)), ("cpu", 32)):
        dev = torch.device(dev_name)
        cp.model.to(dev)
        cp.device = dev
        cp.predict(paths[:8])   # warm-up
        t = time.perf_counter()
        for s in range(0, n_img, 16):
            cp.predict(paths[s:s + 16])
        el = time.perf_counter() - t
        print(f"[{dev_name}] ColorPredictor.predict end-to-end: {el / n_img * 1000:.1f} ms/img "
              f"({n_img} production images, batches of 16)", flush=True)

    # rembg (only for photos whose background is not plain)
    from PIL import Image
    phone = sorted(Path("wardrobe_sample").glob("*.JPG"))[:6]
    cp.model.to("cuda")
    cp.device = torch.device("cuda")
    cp._rembg(Image.new("RGB", (64, 64)))  # load session
    t = time.perf_counter()
    for p in phone:
        cp._rembg(load_rgb(p))
    print(f"rembg u2net (CPU) per busy-background photo: {(time.perf_counter() - t) / len(phone) * 1000:.0f} ms")


if __name__ == "__main__":
    main()
