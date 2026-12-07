"""
Taxonomy builder — label maps, hierarchy matrices, auxiliary scores.

Scans anchor_items.json to discover all unique attribute values,
builds the category→sub_category→type hierarchy from observed data,
and loads auxiliary scores from MS_Model.xlsx.
"""

import codecs
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Set, Tuple

import openpyxl
import torch

from .label_consolidation import consolidate_list, consolidate_label


def _consolidate_scores_single(
    original_scores: Dict[str, float], field: str
) -> Dict[str, float]:
    """Merge scores: average all originals that map to the same canonical label."""
    from collections import defaultdict
    sums: Dict[str, float] = defaultdict(float)
    counts: Dict[str, int] = defaultdict(int)
    for orig_name, score in original_scores.items():
        canonical = consolidate_label(field, orig_name)
        if canonical is not None:
            sums[canonical] += score
            counts[canonical] += 1
    return {k: sums[k] / counts[k] for k in sums}


def _consolidate_scores_pair(
    original_scores: Dict[str, Tuple[float, float]], field: str
) -> Dict[str, Tuple[float, float]]:
    """Merge tuple scores (e.g. type_scores)."""
    from collections import defaultdict
    sums: Dict[str, List[float]] = defaultdict(lambda: [0.0, 0.0])
    counts: Dict[str, int] = defaultdict(int)
    for orig_name, (s1, s2) in original_scores.items():
        canonical = consolidate_label(field, orig_name)
        if canonical is not None:
            sums[canonical][0] += s1
            sums[canonical][1] += s2
            counts[canonical] += 1
    return {k: (sums[k][0] / counts[k], sums[k][1] / counts[k]) for k in sums}


# ---------------------------------------------------------------------------
# Streaming JSON parser (handles BOM, trailing commas, double commas)
# ---------------------------------------------------------------------------

def stream_anchor_items(path: Path) -> Iterable[dict]:
    """Yield one dict per JSON object inside the top-level array."""
    with path.open("rb") as raw:
        start = raw.read(4)
    encoding = "utf-8-sig" if start.startswith(codecs.BOM_UTF8) else "utf-8"

    with path.open("r", encoding=encoding, errors="replace") as f:
        in_string = False
        escape = False
        depth = 0
        collecting = False
        obj_chars: List[str] = []

        while True:
            chunk = f.read(1024 * 1024)
            if not chunk:
                break
            for ch in chunk:
                if collecting:
                    obj_chars.append(ch)
                if in_string:
                    if escape:
                        escape = False
                    elif ch == "\\":
                        escape = True
                    elif ch == '"':
                        in_string = False
                    continue
                if ch == '"':
                    in_string = True
                    continue
                if ch == "{":
                    if depth == 0:
                        collecting = True
                        obj_chars = ["{"]
                    depth += 1
                    continue
                if ch == "}" and depth > 0:
                    depth -= 1
                    if depth == 0 and collecting:
                        obj_text = "".join(obj_chars)
                        collecting = False
                        obj_chars = []
                        try:
                            yield json.loads(obj_text)
                        except json.JSONDecodeError:
                            continue


# ---------------------------------------------------------------------------
# Field extraction helpers
# ---------------------------------------------------------------------------

def _str(val) -> str:
    return str(val).strip().lower() if val else ""


def extract_list_field(item: dict, field_name: str) -> List[str]:
    """Safely extract a list of lowercase string values from *any* field shape."""
    val = item.get(field_name)
    if val is None:
        return []
    if isinstance(val, str):
        s = val.strip().lower()
        return [s] if s else []
    if isinstance(val, list):
        out: List[str] = []
        for v in val:
            if isinstance(v, str):
                s = v.strip().lower()
                if s:
                    out.append(s)
            elif isinstance(v, dict):
                for v2 in v.values():
                    if isinstance(v2, str):
                        s = v2.strip().lower()
                        if s:
                            out.append(s)
        return out
    if isinstance(val, dict):
        out = []
        for v in val.values():
            if isinstance(v, str):
                s = v.strip().lower()
                if s:
                    out.append(s)
        return out
    return []


# ---------------------------------------------------------------------------
# TaxonomyInfo
# ---------------------------------------------------------------------------

@dataclass
class TaxonomyInfo:
    """Holds every label map, hierarchy matrix, and score lookup."""

    # value → index
    gender_map: Dict[str, int] = field(default_factory=dict)
    category_map: Dict[str, int] = field(default_factory=dict)
    sub_category_map: Dict[str, int] = field(default_factory=dict)
    type_map: Dict[str, int] = field(default_factory=dict)
    color_map: Dict[str, int] = field(default_factory=dict)
    neck_map: Dict[str, int] = field(default_factory=dict)
    sleeve_map: Dict[str, int] = field(default_factory=dict)
    pattern_map: Dict[str, int] = field(default_factory=dict)


    # hierarchy
    cat_to_sub_matrix: Optional[torch.Tensor] = None   # [num_cat, num_sub]
    sub_to_type_matrix: Optional[torch.Tensor] = None   # [num_sub, num_type]

    # score look-ups (value → score(s))
    type_scores: Dict[str, Tuple[float, float]] = field(default_factory=dict)
    neck_scores: Dict[str, float] = field(default_factory=dict)
    sleeve_scores: Dict[str, float] = field(default_factory=dict)
    color_scores: Dict[str, float] = field(default_factory=dict)

    # convenience counts
    @property
    def num_genders(self) -> int:
        return len(self.gender_map)

    @property
    def num_categories(self) -> int:
        return len(self.category_map)

    @property
    def num_sub_categories(self) -> int:
        return len(self.sub_category_map)

    @property
    def num_types(self) -> int:
        return len(self.type_map)

    @property
    def num_colors(self) -> int:
        return len(self.color_map)

    @property
    def num_necks(self) -> int:
        return len(self.neck_map)

    @property
    def num_sleeves(self) -> int:
        return len(self.sleeve_map)

    @property
    def num_patterns(self) -> int:
        return len(self.pattern_map)



    def summary(self) -> str:
        lines = [
            f"gender={self.num_genders}  category={self.num_categories}  "
            f"sub_category={self.num_sub_categories}  type={self.num_types}",
            f"color={self.num_colors}  neck={self.num_necks}  sleeve={self.num_sleeves}  "
            f"pattern={self.num_patterns}",
        ]
        return "\n".join(lines)

    def to_serializable(self) -> dict:
        """Return a JSON-friendly dict (for checkpoint embedding)."""
        return {
            "gender_map": self.gender_map,
            "category_map": self.category_map,
            "sub_category_map": self.sub_category_map,
            "type_map": self.type_map,
            "color_map": self.color_map,
            "neck_map": self.neck_map,
            "sleeve_map": self.sleeve_map,
            "pattern_map": self.pattern_map,
        }


# ---------------------------------------------------------------------------
# Score loading
# ---------------------------------------------------------------------------

def _load_scores(excel_path: Path):
    wb = openpyxl.load_workbook(str(excel_path), read_only=True, data_only=True)

    type_scores: Dict[str, Tuple[float, float]] = {}
    for row in wb["type"].iter_rows(min_row=2, values_only=True):
        name = _str(row[0])
        if name:
            t = float(row[1]) if row[1] is not None else 0.0
            w = float(row[2]) if row[2] is not None else 0.0
            type_scores[name] = (t, w)

    neck_scores: Dict[str, float] = {}
    for row in wb["neck"].iter_rows(min_row=2, values_only=True):
        name = _str(row[0])
        if name:
            neck_scores[name] = float(row[1]) if row[1] is not None else 0.0

    sleeve_scores: Dict[str, float] = {}
    for row in wb["sleeve"].iter_rows(min_row=2, values_only=True):
        name = _str(row[0])
        if name:
            sleeve_scores[name] = float(row[1]) if row[1] is not None else 0.0

    color_scores: Dict[str, float] = {}
    for row in wb["color"].iter_rows(min_row=2, values_only=True):
        name = _str(row[0])
        if name:
            color_scores[name] = float(row[1]) if row[1] is not None else 0.0

    wb.close()

    # Consolidate scores to match canonical labels
    neck_scores = _consolidate_scores_single(neck_scores, "neck")
    sleeve_scores = _consolidate_scores_single(sleeve_scores, "sleeve")
    color_scores = _consolidate_scores_single(color_scores, "color")
    # type_scores are not consolidated (type labels unchanged)

    return type_scores, neck_scores, sleeve_scores, color_scores


# ---------------------------------------------------------------------------
# Main builder
# ---------------------------------------------------------------------------

def build_taxonomy(
    anchor_json: Path,
    excel_path: Path,
) -> Tuple[TaxonomyInfo, List[dict]]:
    """
    Scan all items, build label maps / hierarchy / scores.
    Returns (taxonomy, normalised_items).
    """
    print("Building taxonomy …")

    genders: Set[str] = set()
    categories: Set[str] = set()
    sub_categories: Set[str] = set()
    types: Set[str] = set()
    colors: Set[str] = set()
    necks: Set[str] = set()
    sleeves: Set[str] = set()
    patterns: Set[str] = set()


    cat_sub_pairs: Set[Tuple[str, str]] = set()
    sub_type_pairs: Set[Tuple[str, str]] = set()

    items: List[dict] = []

    for raw in stream_anchor_items(anchor_json):
        item = {
            "image_id": str(raw.get("image_id", "")).strip(),
            "image_link": str(raw.get("image_link", "")).strip(),
            "gender": _str(raw.get("gender")),
            "category": _str(raw.get("category")),
            "sub_category": _str(raw.get("sub_category")),
            "type": _str(raw.get("type")),
            "color": consolidate_list("color", extract_list_field(raw, "color")),
            "neck": consolidate_list("neck", extract_list_field(raw, "neck")),
            "sleeve": consolidate_list("sleeve", extract_list_field(raw, "sleeve")),
            "pattern": consolidate_list("pattern", extract_list_field(raw, "pattern")),

            "input_description": str(raw.get("input_description", "")).strip(),
        }

        if item["gender"]:
            genders.add(item["gender"])
        if item["category"]:
            categories.add(item["category"])
        if item["sub_category"]:
            sub_categories.add(item["sub_category"])
        if item["type"]:
            types.add(item["type"])

        colors.update(item["color"])
        necks.update(item["neck"])
        sleeves.update(item["sleeve"])
        patterns.update(item["pattern"])


        if item["category"] and item["sub_category"]:
            cat_sub_pairs.add((item["category"], item["sub_category"]))
        if item["sub_category"] and item["type"]:
            sub_type_pairs.add((item["sub_category"], item["type"]))

        items.append(item)

    print(f"  Scanned {len(items)} items")

    # Sorted label maps
    gender_map = {v: i for i, v in enumerate(sorted(genders))}
    category_map = {v: i for i, v in enumerate(sorted(categories))}
    sub_category_map = {v: i for i, v in enumerate(sorted(sub_categories))}
    type_map = {v: i for i, v in enumerate(sorted(types))}
    color_map = {v: i for i, v in enumerate(sorted(colors))}
    neck_map = {v: i for i, v in enumerate(sorted(necks))}
    sleeve_map = {v: i for i, v in enumerate(sorted(sleeves))}
    pattern_map = {v: i for i, v in enumerate(sorted(patterns))}


    print(
        f"  Single-label: gender={len(gender_map)} cat={len(category_map)} "
        f"sub={len(sub_category_map)} type={len(type_map)}"
    )
    print(
        f"  Multi-label:  color={len(color_map)} neck={len(neck_map)} "
        f"sleeve={len(sleeve_map)} pattern={len(pattern_map)}"
    )

    # Hierarchy matrices
    n_cat = len(category_map)
    n_sub = len(sub_category_map)
    n_type = len(type_map)

    cat_to_sub = torch.zeros(n_cat, n_sub)
    for cat, sub in cat_sub_pairs:
        if cat in category_map and sub in sub_category_map:
            cat_to_sub[category_map[cat], sub_category_map[sub]] = 1.0

    sub_to_type = torch.zeros(n_sub, n_type)
    for sub, typ in sub_type_pairs:
        if sub in sub_category_map and typ in type_map:
            sub_to_type[sub_category_map[sub], type_map[typ]] = 1.0

    print(f"  Hierarchy: cat→sub pairs={len(cat_sub_pairs)}  sub→type pairs={len(sub_type_pairs)}")

    # Scores from Excel
    type_scores, neck_scores, sleeve_scores, color_scores = _load_scores(excel_path)
    print(
        f"  Scores loaded: type={len(type_scores)} neck={len(neck_scores)} "
        f"sleeve={len(sleeve_scores)} color={len(color_scores)}"
    )

    taxonomy = TaxonomyInfo(
        gender_map=gender_map,
        category_map=category_map,
        sub_category_map=sub_category_map,
        type_map=type_map,
        color_map=color_map,
        neck_map=neck_map,
        sleeve_map=sleeve_map,
        pattern_map=pattern_map,

        cat_to_sub_matrix=cat_to_sub,
        sub_to_type_matrix=sub_to_type,
        type_scores=type_scores,
        neck_scores=neck_scores,
        sleeve_scores=sleeve_scores,
        color_scores=color_scores,
    )

    return taxonomy, items
