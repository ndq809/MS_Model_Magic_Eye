"""Baseline: current Phase 2 model colour head (sigmoid over its 23 classes).

    python color_work/eval_old_model.py [val|test]                        # SSENSE split + real-world photos
    python color_work/eval_old_model.py color_eval/stylist_wardrobe_gt.json  # hand-labelled folder
"""
import gc
import json
import sys
import time
from pathlib import Path

import torch
import torch.nn.functional as F

sys.path.insert(0, ".")
sys.path.insert(0, "color_work")


def main():
    from magic_eye.config import Phase2Config
    from magic_eye.model_phase2 import MagicEyePhase2
    from magic_eye.taxonomy import build_taxonomy
    from magic_eye.color_labels import CANONICAL_COLORS
    from eval_lib import load_index, run_predictor, ssense_metrics, realworld_eval

    dev = torch.device("cuda")
    tax = build_taxonomy(Path("anchor_items.json"), Path("MS_Model.xlsx"))[0]
    gc.collect()
    c = Phase2Config()
    m = MagicEyePhase2(taxonomy=tax, backbone_name=c.backbone_name, embedding_dim=c.embedding_dim,
                       hidden_dim=c.hidden_dim, hard_head_hidden_dim=c.hard_head_hidden_dim,
                       dropout=c.dropout, unfreeze_layers=c.unfreeze_layers)
    m.load_state_dict(torch.load("checkpoints/phase2/best.pt", map_location="cpu")["model_state_dict"])
    m.to(dev).eval()
    old_idx = [tax.color_map.get(cname, -1) for cname in CANONICAL_COLORS]  # cream -> -1

    @torch.no_grad()
    def predict(x):
        x = x.to(dev)   # FP32 (FP16 is ~9x slower on GTX 16xx)
        emb = F.normalize(m.backbone(pixel_values=x).pooler_output.float(), dim=-1)
        p = torch.sigmoid(m.classifier(emb)["color"].float())
        out = torch.full((p.shape[0], len(CANONICAL_COLORS)), -1.0, device=p.device)
        for j, oi in enumerate(old_idx):
            if oi >= 0:
                out[:, j] = p[:, oi]
        return out

    t = time.time()
    split = sys.argv[1] if len(sys.argv) > 1 else "val"
    if split.endswith(".json"):   # hand-labelled folder; no cream class → cream accepted as white
        gt = json.loads(Path(split).read_text(encoding="utf-8"))
        paths = [str(Path(gt["folder"]) / it["file"]) for it in gt["items"]]
        scores = run_predictor(predict, paths, 32, workers=2)
        ok, miss = 0, []
        for it, s_ in zip(gt["items"], scores):
            top = CANONICAL_COLORS[int(s_.argmax())]
            acc = set(it["accept"]) | ({"white"} if "cream" in it["accept"] else set())
            ok += top in acc
            if top not in acc:
                miss.append((it.get("n"), it["accept"][0], top))
        print(f"{Path(split).name}: {ok}/{len(paths)} = {ok / len(paths):.3f}  misses={miss}")
        return
    recs = load_index(split)
    scores = run_predictor(predict, [r["path"] for r in recs], 128)
    res = ssense_metrics(scores, recs)
    res["secs"] = round(time.time() - t)
    rw = realworld_eval(predict, merge_cream=True)
    res["rw_acc_merged"] = rw["rw_acc"]
    Path("color_work/results").mkdir(exist_ok=True)
    Path(f"color_work/results/baseline_phase2_{split}.json").write_text(
        json.dumps({"val": res, "realworld": rw}, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))
    for r in rw["rows"]:
        if not r["ok"]:
            print("RW MISS", r["path"], r["accept"], r["top3"])


if __name__ == "__main__":
    main()
