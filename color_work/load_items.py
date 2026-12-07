"""Fast loader for anchor_items.json (handles BOM + ',,' double commas). Caches to pickle."""
import json, re, pickle
from pathlib import Path

CACHE = Path("color_work/_items_raw.pkl")

def load_raw_items(path="anchor_items.json"):
    if CACHE.exists():
        return pickle.loads(CACHE.read_bytes())
    txt = Path(path).read_text(encoding="utf-8-sig", errors="replace")
    txt = re.sub(r"\}\s*,\s*(,\s*)+", "}, ", txt)
    txt = re.sub(r",\s*\]\s*$", "]", txt.strip())
    items = json.loads(txt)
    CACHE.write_bytes(pickle.dumps(items, protocol=5))
    return items

if __name__ == "__main__":
    import time; t=time.time()
    it = load_raw_items(); print(len(it), time.time()-t)
