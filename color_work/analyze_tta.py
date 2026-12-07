"""Compare test-time augmentation sets and model ensembles from dump_probs.py outputs.

    python color_work/analyze_tta.py v1 v2 [v3 ...]
Reads color_work/results/probs_<tag>_{val,test}.pt; prints dominant acc / macro recall.
"""
import itertools
import sys
from pathlib import Path

import torch

sys.path.insert(0, ".")
from color_work.eval_lib import ssense_metrics  # noqa: E402

VIEW_SETS = {
    "orig": ["orig"],
    "orig+flip (current)": ["orig", "flip"],
    "orig+flip+c90+c90f": ["orig", "flip", "c90", "c90f"],
    "all5": ["orig", "flip", "c90", "c90f", "s256"],
}


def load(tag, split):
    p = Path(f"color_work/results/probs_{tag}_{split}.pt")
    return torch.load(p) if p.exists() else None


def main():
    tags = sys.argv[1:] or ["v1", "v2"]
    import json
    idx = json.loads(Path("color_work/color_index.json").read_text(encoding="utf-8"))
    by_path = {r["path"]: r for r in idx["records"]}
    for split in ("val", "test"):
        data = {t: load(t, split) for t in tags}
        data = {t: d for t, d in data.items() if d is not None}
        if not data:
            continue
        any_d = next(iter(data.values()))
        recs = [by_path[p] for p in any_d["paths"]]
        print(f"\n== {split} (n={len(recs)}) ==")
        combos = [(t,) for t in data] + [c for k in range(2, len(data) + 1) for c in itertools.combinations(data, k)]
        for combo in combos:
            for vname, views in VIEW_SETS.items():
                ps = []
                for t in combo:
                    d = data[t]
                    vi = [d["views"].index(v) for v in views]
                    ps.append(d["dominant"][vi].float().mean(0))
                p = torch.stack(ps).mean(0)
                m = ssense_metrics(p, recs)
                print(f"{'+'.join(combo):10s} {vname:22s} dom_acc={m['dom_acc']:.4f} merged={m['merged_dom_acc']:.4f} "
                      f"macro={m['macro_recall']:.4f}")


if __name__ == "__main__":
    main()
