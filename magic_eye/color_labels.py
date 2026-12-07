"""
Clean colour labels derived from product descriptions.

Problem with the raw ``color`` field of anchor_items.json
---------------------------------------------------------
The raw list is a keyword dump of *every* colour word found anywhere in the
description: logo colour, stitching, hardware, lining, sole ...  e.g.

    "long sleeve sweater in white. multicolored monkey graphic printed at front."
    raw color = ["multicolor"]            <- the garment colour (white) is missing

    "long sleeve coated denim shirt in indigo blue. ... metallic logo piece ..."
    raw color = ["metallic", "indigo", "blue", "black"]

Training on that teaches the model "any colour visible anywhere", which is why
a cream tank top with small blue letters was predicted ``blue``.

Fix
---
SSENSE descriptions follow ``<garment> in <MAIN COLOUR> [from|by <brand>]. <details>``.
The first sentence's ``in ...`` phrase therefore gives the garment colour(s) in
order of importance.  Brand colour names are quoted and followed by the colour
family (``'darkest' black``, ``'khaki' green``), so quoted words are dropped and
the family word is kept.

For every item we produce
  * ``primary``   ordered list of canonical colours of the garment itself
                  (first = dominant colour)
  * ``secondary`` canonical colours mentioned elsewhere (details) — these are
                  *ignored* by the loss (neither positive nor negative)
"""

from __future__ import annotations

import html
import re
from typing import Dict, List, Optional, Tuple

# ---------------------------------------------------------------------------
# Canonical palette (24 colours)
# ---------------------------------------------------------------------------
# "cream" is split from "white": off-white / ivory / cream / ecru garments are
# visibly different from optic white and are common (~6k items).

CANONICAL_COLORS: List[str] = [
    "beige", "black", "blue", "brown", "burgundy", "coral", "cream", "gold",
    "green", "grey", "indigo", "khaki", "multicolor", "navy", "olive", "orange",
    "pink", "purple", "red", "silver", "tan", "teal", "white", "yellow",
]

# term (lower-case, words separated by single spaces) -> canonical colour
# Multi-word terms win over single words (longest match first).
TERM_MAP: Dict[str, str] = {
    # black
    "black": "black", "heather black": "black", "mottled black": "black",
    "jet black": "black", "onyx": "black", "noir": "black", "nero": "black",
    # white
    "white": "white", "snow": "white", "optic white": "white", "bright white": "white",
    "pure white": "white", "clear": "white", "transparent": "white",
    "crystal clear": "white",
    # cream (off-white family)
    "off white": "cream", "ivory": "cream", "cream": "cream", "ecru": "cream",
    "bone": "cream", "champagne": "cream", "vanilla": "cream", "eggshell": "cream",
    "ivory white": "cream", "natural white": "cream", "oatmeal": "beige",
    # grey
    "grey": "grey", "gray": "grey", "dark grey": "grey", "dark gray": "grey",
    "light grey": "grey", "light gray": "grey", "charcoal": "grey",
    "heather grey": "grey", "heather gray": "grey", "heathered grey": "grey",
    "mottled grey": "grey", "slate grey": "grey", "heathered dark grey": "grey",
    "anthracite": "grey", "graphite": "grey", "melange": "grey", "gunmetal": "grey",
    "ash": "grey", "smoke": "grey", "asphalt": "grey",
    # silver / metallic
    "silver": "silver", "chrome": "silver", "platinum": "silver", "steel": "silver",
    "pewter": "silver", "metallic": "silver", "silver tone": "silver",
    "metallic silver": "silver", "metallic gold": "gold",
    "sterling silver": "silver", "white gold": "silver", "palladium": "silver",
    "rhodium": "silver",
    # gold
    "gold": "gold", "golden": "gold", "gold tone": "gold", "brass tone": "gold",
    "brass": "gold", "copper": "gold", "bronze": "gold", "yellow gold": "gold",
    "rose gold": "gold", "rose gold tone": "gold",
    # navy
    "navy": "navy", "navy blue": "navy", "dark blue": "navy", "midnight blue": "navy",
    "ink blue": "navy", "heather navy": "navy", "dark navy": "navy", "midnight": "navy",
    # blue
    "blue": "blue", "bright blue": "blue", "cerulean": "blue", "azure": "blue",
    "steel blue": "blue", "slate blue": "blue", "light blue": "blue", "sky blue": "blue",
    "baby blue": "blue", "cobalt": "blue", "royal blue": "blue", "powder blue": "blue",
    "pale blue": "blue",
    # teal
    "teal": "teal", "turquoise": "teal", "aqua": "teal", "peacock": "teal",
    "cyan": "teal", "petrol": "teal",
    # indigo
    "indigo": "indigo", "indigo blue": "indigo", "dark indigo": "indigo",
    # red
    "red": "red", "dark red": "red", "deep red": "red", "cherry": "red",
    "cherry red": "red", "ruby": "red", "raspberry": "red", "heather red": "red",
    "scarlet": "red", "crimson": "red", "vermilion": "red",
    # burgundy
    "burgundy": "burgundy", "wine": "burgundy", "dark burgundy": "burgundy",
    "maroon": "burgundy", "bordeaux": "burgundy", "oxblood": "burgundy",
    "mulberry": "burgundy",
    # coral
    "coral": "coral", "salmon": "coral", "peach": "coral", "apricot": "coral",
    "neon coral": "coral",
    # pink
    "pink": "pink", "rose": "pink", "dusty rose": "pink", "fuchsia": "pink",
    "fushia": "pink", "magenta": "pink", "orchid": "pink", "blush": "pink",
    "neon pink": "pink", "fuschia": "pink",
    # orange
    "orange": "orange", "fluorescent orange": "orange", "rust": "orange",
    "ginger": "orange", "terracotta": "orange",
    # yellow
    "yellow": "yellow", "mustard": "yellow", "lemon yellow": "yellow",
    "chartreuse": "yellow", "lemon": "yellow", "ochre": "yellow",
    # green
    "green": "green", "dark green": "green", "forest green": "green", "lime": "green",
    "lime green": "green", "light green": "green", "moss green": "green",
    "mint": "green", "peppermint": "green", "malachite": "green", "emerald": "green",
    "sage": "green", "bottle green": "green",
    # olive
    "olive": "olive", "olive green": "olive", "olive drab": "olive",
    "army green": "olive", "military green": "olive", "khaki green": "olive",
    # brown
    "brown": "brown", "dark brown": "brown", "light brown": "brown",
    "chocolate brown": "brown", "dark chocolate": "brown", "chocolate": "brown",
    "coffee": "brown", "mocha": "brown", "umber": "brown", "mahogany": "brown",
    "mahogany brown": "brown", "tortoiseshell": "brown", "cognac": "brown",
    "tobacco": "brown", "espresso": "brown", "marron": "brown",
    # beige
    "beige": "beige", "taupe": "beige", "almond": "beige", "nude": "beige",
    "sand": "beige", "stone": "beige", "gabardine": "beige", "camel": "beige",
    "light beige": "beige", "putty": "beige",
    # tan
    "tan": "tan", "caramel": "tan",
    # khaki
    "khaki": "khaki", "kaki": "khaki", "light khaki": "khaki", "mottled khaki": "khaki",
    # purple
    "purple": "purple", "violet": "purple", "aubergine": "purple", "plum": "purple",
    "lavender": "purple", "lilac": "purple", "mauve": "purple", "thistle": "purple",
    # multicolor
    "multicolor": "multicolor", "multicolored": "multicolor", "multicolour": "multicolor",
    "multi": "multicolor", "multi color": "multicolor", "multi colored": "multicolor",
    "rainbow": "multicolor",
}

_MAX_TERM_WORDS = max(len(t.split()) for t in TERM_MAP)
_WORD_RE = re.compile(r"[a-z]+")
_QUOTED_RE = re.compile(r"'[^']*'|‘[^’]*’|\"[^\"]*\"")
# connectors / modifiers that may sit inside a colour phrase
_STOP_AT = re.compile(r"\b(?:from|by|with|featuring|and featuring)\b")


def _normalise(text: str) -> str:
    text = html.unescape(text or "").lower()
    text = re.sub(r"<[^>]+>", " ", text)
    text = text.replace("-", " ").replace("_", " ")
    return text


def find_color_terms(text: str) -> List[str]:
    """Longest-match scan for colour terms; returns canonical colours in order."""
    words = _WORD_RE.findall(text)
    out: List[str] = []
    i = 0
    while i < len(words):
        for n in range(min(_MAX_TERM_WORDS, len(words) - i), 0, -1):
            term = " ".join(words[i:i + n])
            canon = TERM_MAP.get(term)
            if canon is not None:
                if canon not in out:
                    out.append(canon)
                i += n
                break
        else:
            i += 1
    return out


def _drop_weak(cols: List[str], text: str) -> List[str]:
    """'metallic' alone means silver; next to a real colour it is a finish."""
    if "silver" in cols and len(cols) > 1 and re.search(r"metallic", text)             and not re.search(r"(?:silver|chrome|platinum|steel|pewter|palladium|rhodium)", text):
        cols = [c for c in cols if c != "silver"]
    return cols


def _phrase_colors(phrase: str) -> List[str]:
    """Colours of an ``in <phrase>`` segment. Quoted brand names are dropped
    unless nothing else is left (``'havana' tortoiseshell`` keeps tortoiseshell,
    ``in 'blue'`` keeps blue)."""
    unquoted = _QUOTED_RE.sub(" ", phrase)
    cols = _drop_weak(find_color_terms(unquoted), unquoted)
    if not cols:
        txt = phrase.replace("'", " ")
        cols = _drop_weak(find_color_terms(txt), txt)
    return cols


def first_sentence(desc: str) -> str:
    """First real sentence. Short fragments produced by abbreviations
    ("by a.p.c. long sleeve ...", "slim fit 15 oz. jeans in black") are merged
    with what follows."""
    d = _normalise(desc)
    parts = [p.strip() for p in re.split(r"\.(?:\s|$)", d) if p.strip()]
    if not parts:
        return ""
    out = parts[0]
    k = 1
    while k < len(parts) and len(out.split()) <= 5 and k < 4:
        out = f"{out} {parts[k]}"
        k += 1
    return out


def primary_colors_from_description(desc: str) -> Tuple[List[str], str]:
    """Return (ordered primary colours, method) from an SSENSE-style description.

    method: 'in_phrase'  — parsed from "... in <colour phrase>"
            'first_sent' — colour words anywhere in the first sentence
            'none'
    """
    first = first_sentence(desc)
    if not first:
        return [], "none"
    # first " in <colours>" segment wins: later ones are usually details
    # ("t shirt in white, logo printed in red").  A segment ends at the next
    # " in ", or at from/by/with/featuring.
    bounds = [(m.start(), m.end()) for m in re.finditer(r"\bin\b", first)]
    for k, (_, start) in enumerate(bounds):
        end = bounds[k + 1][0] if k + 1 < len(bounds) else len(first)
        seg = _STOP_AT.split(first[start:end], maxsplit=1)[0]
        cols = _phrase_colors(seg)
        if cols:
            return cols, "in_phrase"
    cols = _phrase_colors(first)
    if cols:
        return cols, "first_sent"
    return [], "none"


def canonicalise_raw_list(raw: List[str]) -> List[str]:
    out: List[str] = []
    for r in raw or []:
        c = TERM_MAP.get(_normalise(str(r)).strip())
        if c is None:
            cs = find_color_terms(_normalise(str(r)))
            c = cs[0] if cs else None
        if c is not None and c not in out:
            out.append(c)
    return out


def clean_color_labels(item: dict) -> Optional[dict]:
    """Return {'primary': [...], 'secondary': [...], 'method': str} or None.

    * SSENSE items (``images/``): primary colours from the description's first
      sentence; secondary = every other colour mentioned anywhere (raw list or
      rest of the description).
    * Product-title items (``short_images/``, ``watcher_images/``): titles such
      as "Puma Men Black Shorts" — colours found in the title, in order.
    """
    desc = item.get("input_description") or ""
    raw = item.get("color") or []
    if isinstance(raw, str):
        raw = [raw]
    raw_canon = canonicalise_raw_list([r for r in raw if isinstance(r, str)])
    link = str(item.get("image_link", ""))

    if link.startswith("images/"):
        primary, method = primary_colors_from_description(desc)
    else:
        primary = find_color_terms(_normalise(desc))
        method = "title"
        if not primary and len(raw_canon) == 1:
            primary, method = raw_canon, "raw_single"

    if not primary:
        return None

    rest = find_color_terms(_normalise(desc))
    secondary = [c for c in dict.fromkeys(raw_canon + rest) if c not in primary]
    return {"primary": primary, "secondary": secondary, "method": method}
