"""Dump ColorNet probabilities per test-time view, to compare TTA / model ensembles offline.

    python color_work/dump_probs.py --checkpoint checkpoints/color/best.pt --split test --tag v2

Views: orig, flip, c90 (centre crop 90% → 224), c90f (its flip), s256 (resize 256 → centre crop 224)
→ color_work/results/probs_<tag>_<split>.pt  {"paths", "dominant": [V,N,C], "presence": [V,N,C], "views"}
"""
import argparse
import sys
import time

import torch
from PIL import Image
from torchvision import transforms as T
from torchvision.transforms import functional as TF

sys.path.insert(0, ".")
from magic_eye.color_data import load_rgb  # noqa: E402
from magic_eye.color_model import build_color_net  # noqa: E402
from color_work.eval_lib import load_index  # noqa: E402

VIEWS = ["orig", "flip", "c90", "c90f", "s256"]


class DS(torch.utils.data.Dataset):
    def __init__(self, paths):
        self.paths = paths
        self.norm = T.Normalize([0.5] * 3, [0.5] * 3)

    def __len__(self):
        return len(self.paths)

    def __getitem__(self, i):
        img = load_rgb(self.paths[i])
        base = img.resize((224, 224), Image.BICUBIC)
        w, h = img.size
        c = img.crop((round(w * 0.05), round(h * 0.05), round(w * 0.95), round(h * 0.95))).resize((224, 224), Image.BICUBIC)
        s = TF.center_crop(img.resize((256, 256), Image.BICUBIC), 224)
        xs = [TF.to_tensor(base), TF.to_tensor(base).flip(-1), TF.to_tensor(c), TF.to_tensor(c).flip(-1), TF.to_tensor(s)]
        return torch.stack([self.norm(x) for x in xs])


@torch.no_grad()
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checkpoint", required=True)
    ap.add_argument("--split", default="test")
    ap.add_argument("--tag", required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0, help="random sample (seed 0) of the split")
    args = ap.parse_args()
    dev = torch.device("cuda")
    ck = torch.load(args.checkpoint, map_location="cpu")
    model = build_color_net(ck["config"], pretrained=False)
    model.load_state_dict(ck["model_state_dict"])
    model.to(dev).eval()
    recs = load_index(args.split)
    if args.limit:
        import random
        random.Random(0).shuffle(recs)
        recs = recs[: args.limit]
    paths = [r["path"] for r in recs]
    dl = torch.utils.data.DataLoader(DS(paths), batch_size=24, num_workers=args.workers)
    dom, pres = [], []
    t0 = time.time()
    for x in dl:
        b, v = x.shape[:2]
        o = model(x.view(b * v, *x.shape[2:]).to(dev))
        dom.append(o["dominant"].float().softmax(-1).view(b, v, -1).cpu())
        pres.append(o["presence"].float().sigmoid().view(b, v, -1).cpu())
    dom = torch.cat(dom).transpose(0, 1).contiguous()
    pres = torch.cat(pres).transpose(0, 1).contiguous()
    out = f"color_work/results/probs_{args.tag}_{args.split}.pt"
    torch.save({"paths": paths, "views": VIEWS, "dominant": dom.half(), "presence": pres.half(),
                "colors": list(ck["config"]["colors"])}, out)
    print(out, f"{time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
