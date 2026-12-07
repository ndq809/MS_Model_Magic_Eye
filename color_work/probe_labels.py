"""Linear probes on cached SigLIP embeddings: old noisy labels vs clean labels."""
import json, sys, time
from pathlib import Path
import torch, torch.nn as nn, torch.nn.functional as F
sys.path.insert(0, "."); sys.path.insert(0, "color_work")
from magic_eye.color_labels import CANONICAL_COLORS, canonicalise_raw_list
from load_items import load_raw_items
from eval_lib import ssense_metrics
torch.manual_seed(0)
t = time.time()
emb = torch.load("embeddings_cache/visual_embeddings.pt", map_location="cpu")
print("emb loaded", type(emb), len(emb), time.time() - t)
idx = json.loads(Path("color_work/color_index.json").read_text(encoding="utf-8"))
raw = {str(it.get("image_link","")).replace("\\","/").strip(): it.get("color") or [] for it in load_raw_items()}
C = len(CANONICAL_COLORS); c2i = {c: i for i, c in enumerate(CANONICAL_COLORS)}
def key(p):
    p = p.replace("\\", "/")
    if p.startswith("anchor_items/"): p = "images/" + p.split("/", 1)[1]
    return p
X = {"train": [], "val": []}; Yc = {"train": [], "val": []}; Yo = {"train": []}; R = {"val": []}
miss = 0
for r in idx["records"]:
    if r["split"] not in ("train", "val"): continue
    k = key(r["path"]); e = emb.get(k)
    if e is None: miss += 1; continue
    X[r["split"]].append(e); Yc[r["split"]].append(c2i[r["primary"][0]])
    if r["split"] == "train":
        v = torch.zeros(C)
        for c in canonicalise_raw_list(raw.get(k, [])):
            if c in c2i: v[c2i[c]] = 1
        Yo["train"].append(v)
    else: R["val"].append(r)
print("missing emb", miss)
Xtr = torch.stack(X["train"]).float(); Xva = torch.stack(X["val"]).float()
yc = torch.tensor(Yc["train"]); yo = torch.stack(Yo["train"])
dev = "cpu"
def train(kind):
    lin = nn.Linear(768, C); opt = torch.optim.AdamW(lin.parameters(), 3e-3, weight_decay=1e-4)
    for ep in range(15):
        perm = torch.randperm(len(Xtr))
        for s in range(0, len(Xtr), 2048):
            b = perm[s:s+2048]; z = lin(Xtr[b] * 10)
            loss = F.cross_entropy(z, yc[b]) if kind == "clean" else F.binary_cross_entropy_with_logits(z, yo[b])
            opt.zero_grad(); loss.backward(); opt.step()
    with torch.no_grad(): return lin(Xva * 10)
res = {}
for kind in ("old", "clean"):
    s = train(kind); m = ssense_metrics(s, R["val"]); res[kind] = m
    print(kind, {k: m[k] for k in ("dom_acc", "dom_in_primary", "merged_dom_acc", "macro_recall")})
    print("   ", m["top_confusions"][:8])
Path("color_work/results/probe_labels.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
