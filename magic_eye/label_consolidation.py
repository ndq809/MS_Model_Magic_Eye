"""
Label Consolidation Mapping
============================
Merges synonyms, groups rare labels into parent families, and drops non-standard values.
Applied on-the-fly during taxonomy building — original anchor_items.json stays untouched.

Consolidation:
  COLOR   141 → 26   (-82%)
  NECK     46 → 12   (-74%)
  SLEEVE   29 →  5   (-83%)
  PATTERN  42 → 11   (-74%)
"""

from typing import Dict, List, Optional

# ---------------------------------------------------------------------------
# COLOR: 141 → 26 canonical colors
# ---------------------------------------------------------------------------
# Key = original label, value = canonical label
# Labels not in this map are DROPPED (non-color noise values)

COLOR_MAP: Dict[str, str] = {
    # ── Black family ──
    "black":               "black",
    "heather black":       "black",
    "mottled black":       "black",
    # ── White family ──
    "white":               "white",
    "off white":           "white",
    "snow":                "white",
    "ivory":               "white",
    "cream":               "white",
    "champagne":           "white",
    "crystal clear":       "white",
    "transparent":         "white",
    "clear":               "white",
    # ── Grey family ──
    "grey":                "grey",
    "gray":                "grey",
    "dark grey":           "grey",
    "dark gray":           "grey",
    "light grey":          "grey",
    "charcoal":            "grey",
    "heathered grey":      "grey",
    "heather gray":        "grey",
    "mottled grey":        "grey",
    "slate grey":          "grey",
    "heathered dark grey": "grey",
    # ── Silver / metallic family ──
    "silver":              "silver",
    "chrome":              "silver",
    "platinum":            "silver",
    "steel":               "silver",
    "pewter":              "silver",
    "metallic":            "silver",
    "matte":               "silver",
    # ── Gold family ──
    "gold":                "gold",
    "golden":              "gold",
    "brass tone":          "gold",
    "copper":              "gold",
    "bronze":              "gold",
    "antique":             "gold",
    # ── Navy family ──
    "navy":                "navy",
    "navy blue":           "navy",
    "dark blue":           "navy",
    "midnight blue":       "navy",
    "ink blue":            "navy",
    "heather navy":        "navy",
    # ── Blue family ──
    "blue":                "blue",
    "bright blue":         "blue",
    "cerulean":            "blue",
    "azure":               "blue",
    "printed blue":        "blue",
    "steel blue":          "blue",
    "slate blue":          "blue",
    "light blue":          "blue",
    "sky blue":            "blue",
    "baby blue":           "blue",
    # ── Teal family ──
    "teal":                "teal",
    "turquoise":           "teal",
    "aqua":                "teal",
    "peacock":             "teal",
    "cyan":                "teal",
    # ── Indigo ──
    "indigo":              "indigo",
    # ── Red family ──
    "red":                 "red",
    "dark red":            "red",
    "deep red":            "red",
    "cherry":              "red",
    "cherry red":          "red",
    "ruby":                "red",
    "raspberry":           "red",
    "heather red":         "red",
    "neon coral":          "red",
    # ── Burgundy family ──
    "burgundy":            "burgundy",
    "wine":                "burgundy",
    "dark burgundy":       "burgundy",
    "maroon":              "burgundy",
    # ── Coral family ──
    "coral":               "coral",
    "salmon":              "coral",
    "peach":               "coral",
    "apricot":             "coral",
    # ── Pink family ──
    "pink":                "pink",
    "rose":                "pink",
    "dusty rose":          "pink",
    "fuchsia":             "pink",
    "fushia":              "pink",
    "magenta":             "pink",
    "neon":                "pink",       # neon is usually neon pink/magenta
    "orchid":              "pink",
    # ── Orange family ──
    "orange":              "orange",
    "fluorescent orange":  "orange",
    "rust":                "orange",
    "ginger":              "orange",
    # ── Yellow family ──
    "yellow":              "yellow",
    "mustard":             "yellow",
    "lemon yellow":        "yellow",
    "chartreuse":          "yellow",
    # ── Green family ──
    "green":               "green",
    "dark green":          "green",
    "forest green":        "green",
    "lime":                "green",
    "lime green":          "green",
    "light green":         "green",
    "moss green":          "green",
    "mint":                "green",
    "peppermint":          "green",
    "malachite":           "green",
    # ── Olive ──
    "olive":               "olive",
    # ── Brown family ──
    "brown":               "brown",
    "dark brown":          "brown",
    "light brown":         "brown",
    "chocolate brown":     "brown",
    "dark chocolate":      "brown",
    "coffee":              "brown",
    "mocha":               "brown",
    "umber":               "brown",
    "mahogany":            "brown",
    "mahogany brown":      "brown",
    # ── Beige family ──
    "beige":               "beige",
    "taupe":               "beige",
    "almond":              "beige",
    "nude":                "beige",
    "sand":                "beige",
    "stone":               "beige",
    "gabardine":           "beige",
    "camel":               "beige",
    # ── Tan ──
    "tan":                 "tan",
    # ── Khaki ──
    "khaki":               "khaki",
    "kaki":                "khaki",
    "light khaki":         "khaki",
    "mottled khaki":       "khaki",
    # ── Purple family ──
    "purple":              "purple",
    "violet":              "purple",
    "aubergine":           "purple",
    "plum":                "purple",
    "lavender":            "purple",
    "lilac":               "purple",
    "mauve":               "purple",
    "thistle":             "purple",
    # ── Multicolor ──
    "multicolor":          "multicolor",
    "multicolored":        "multicolor",
    # ── DROPPED (noise — not real colors) ──
    # "speckled", "origami", "robot", "color" → not mapped → dropped
}

# ---------------------------------------------------------------------------
# NECK: 46 → 12 canonical necklines
# ---------------------------------------------------------------------------

NECK_MAP: Dict[str, str] = {
    # ── Crewneck family ──
    "crewneck":                "crewneck",
    "crew neck":               "crewneck",
    "round neck":              "crewneck",
    "rounded neck":            "crewneck",
    "round neckline":          "crewneck",
    "gathered neck":           "crewneck",
    # ── V Neck family ──
    "v neck":                  "v neck",
    "deep v neck":             "v neck",
    "sweetheart neck":         "v neck",
    "tunic style collar":      "v neck",
    # ── Spread Collar family (shirt-style collars) ──
    "spread collar":           "spread collar",
    "pointed collar":          "spread collar",
    "shirt collar":            "spread collar",
    "collared":                "spread collar",
    "spread button down collar": "spread collar",
    "polo collar":             "spread collar",
    "peter pan collar":        "spread collar",
    # ── Stand Collar family ──
    "stand collar":            "stand collar",
    "mandarin collar":         "stand collar",
    "band collar":             "stand collar",
    "ribbed knit collar":      "stand collar",
    # ── Hooded ──
    "hood":                    "hooded",
    "hooded":                  "hooded",
    # ── Turtleneck family ──
    "turtleneck":              "turtleneck",
    "turtle neck":             "turtleneck",
    # ── Mock Neck family ──
    "mock neck":               "mock neck",
    "mockneck":                "mock neck",
    "high neck":               "mock neck",
    # ── Notched Lapel family ──
    "notched lapel collar":    "notched lapel",
    "notch lapel":             "notched lapel",
    "notched collar":          "notched lapel",
    "peaked lapel collar":     "notched lapel",
    # ── Scoop Neck family ──
    "scoopneck":               "scoop neck",
    "scoop neck":              "scoop neck",
    "u neck":                  "scoop neck",
    "square neck":             "scoop neck",
    "cowl neck":               "scoop neck",
    "scalloped neckline":      "scoop neck",
    # ── Boat Neck family ──
    "boatneck":                "boat neck",
    "boat neck":               "boat neck",
    # ── Off Shoulder family ──
    "shoulder straps":         "off shoulder",
    "strapless":               "off shoulder",
    "one shoulder":            "off shoulder",
    "off shoulder":            "off shoulder",
    "halter neck":             "off shoulder",
    # ── Shawl Collar ──
    "shawl collar":            "shawl collar",
    # ── DROPPED ──
    # "neck" → generic, meaningless → not mapped
}

# ---------------------------------------------------------------------------
# SLEEVE: 29 → 5 canonical sleeve lengths
# ---------------------------------------------------------------------------

SLEEVE_MAP: Dict[str, str] = {
    # ── Long Sleeve family ──
    "long sleeve":             "long sleeve",
    "long sleeves":            "long sleeve",
    "long sleeved":            "long sleeve",
    "bishop sleeves":          "long sleeve",
    "peasant sleeves":         "long sleeve",
    "poet sleeves":            "long sleeve",
    "bell sleeve":             "long sleeve",
    "bell sleeves":            "long sleeve",
    "dolman sleeves":          "long sleeve",
    "batwing sleeves":         "long sleeve",
    "kimono sleeves":          "long sleeve",
    "gathered sleeves":        "long sleeve",
    "open sleeves":            "long sleeve",
    "cape sleeve":             "long sleeve",
    # ── Short Sleeve family ──
    "short sleeve":            "short sleeve",
    "short sleeves":           "short sleeve",
    "short sleeved":           "short sleeve",
    "cap sleeve":              "short sleeve",
    "cap sleeves":             "short sleeve",
    "flutter sleeves":         "short sleeve",
    "petal sleeves":           "short sleeve",
    "butterfly sleeves":       "short sleeve",
    # ── 3/4 Sleeve family ──
    "half sleeve":             "3/4 sleeve",
    "half sleeves":            "3/4 sleeve",
    "three quarter sleeves":   "3/4 sleeve",
    "elbow length sleeves":    "3/4 sleeve",
    # ── Sleeveless family ──
    "sleeveless":              "sleeveless",
    "off shoulder":            "sleeveless",
    # ── Raglan ──
    "raglan sleeves":          "raglan",
    # ── DROPPED ──
    # "sleeve" → generic → not mapped
}

# ---------------------------------------------------------------------------
# PATTERN: 42 → 11 canonical patterns
# ---------------------------------------------------------------------------

PATTERN_MAP: Dict[str, str] = {
    # ── Printed family ──
    "printed":                 "printed",
    "graphic print":           "printed",
    "polka dots":              "printed",
    "polka dotted":            "printed",
    # ── Embroidered family ──
    "embroidered":             "embroidered",
    "applique":                "embroidered",
    "embellished":             "embroidered",
    # ── Quilted ──
    "quilted":                 "quilted",
    # ── Striped family ──
    "striped":                 "striped",
    "chevron":                 "striped",
    # ── Mesh / Lace family ──
    "mesh":                    "mesh",
    "lace":                    "mesh",
    "perforations":            "mesh",
    # ── Textured family ──
    "textured":                "textured",
    "washed":                  "textured",
    "dyed":                    "textured",
    "satin finish":            "textured",
    "brocade":                 "textured",
    "ombre":                   "textured",
    "tie dye":                 "textured",
    # ── Floral family ──
    "floral":                  "floral",
    "tropical print":          "floral",
    "paisley":                 "floral",
    # ── Plaid family ──
    "plaid":                   "plaid",
    "tartan":                  "plaid",
    "gingham":                 "plaid",
    "checked":                 "plaid",
    "checkered":               "plaid",
    "argyle":                  "plaid",
    "houndstooth":             "plaid",
    # ── Camouflage family ──
    "camouflage":              "camouflage",
    "camo":                    "camouflage",
    # ── Geometric family ──
    "geometric":               "geometric",
    "abstract":                "geometric",
    "herringbone":             "geometric",
    # ── Animal Print family ──
    "leopard print":           "animal print",
    "snake print":             "animal print",
    "zebra print":             "animal print",
    "animal print":            "animal print",
    # ── DROPPED ──
    # "solid", "plain" → empty pattern already means solid
    # "patterned", "pattern" → too generic, meaningless
}


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

ALL_MAPS: Dict[str, Dict[str, str]] = {
    "color": COLOR_MAP,
    "neck": NECK_MAP,
    "sleeve": SLEEVE_MAP,
    "pattern": PATTERN_MAP,
}


def consolidate_label(field: str, original: str) -> Optional[str]:
    """
    Map a single label to its canonical form.
    Returns None if the label should be dropped.
    """
    mapping = ALL_MAPS.get(field)
    if mapping is None:
        return original  # not a consolidated field
    return mapping.get(original)  # None if not in map → dropped


def consolidate_list(field: str, originals: List[str]) -> List[str]:
    """
    Map a list of labels, dedup, drop unmapped.
    Returns deduplicated list of canonical labels (preserving order).
    """
    mapping = ALL_MAPS.get(field)
    if mapping is None:
        return originals
    seen = set()
    result = []
    for label in originals:
        canonical = mapping.get(label)
        if canonical is not None and canonical not in seen:
            seen.add(canonical)
            result.append(canonical)
    return result


def get_canonical_labels(field: str) -> List[str]:
    """Return sorted list of canonical labels for a field."""
    mapping = ALL_MAPS.get(field)
    if mapping is None:
        return []
    return sorted(set(mapping.values()))


def print_consolidation_summary():
    """Print a summary of what changed."""
    for field, mapping in ALL_MAPS.items():
        originals = set(mapping.keys())
        canonicals = set(mapping.values())
        print(f"  {field:8s}: {len(originals):3d} → {len(canonicals):2d}  "
              f"(dropped values not in map)")
