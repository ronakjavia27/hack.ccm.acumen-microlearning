"""Antibiotics page (read path): the card files in `ABX_CARDS_DIR` turned into what `portal_static/abx.js` draws.

The files are generator output, so edit the generator and copy them in again rather than editing them by hand.
Cards without a signature are only ever sent to the caller that asks for them (the route is admin-only).
"""

import json
import os

from acumen_core import config as _cfg

# Display fields the grid needs and the card files do not hold: row label, tag, column name in two lines.
_BUG = {
    "eco-esbl": ("E. coli", "ESBL"), "kpn-oxa48": ("K. pneumoniae", "OXA-48-like"), "kpn-ndm": ("K. pneumoniae", "NDM"),
    "kpn-kpc": ("K. pneumoniae", "KPC"), "ecl-ampc": ("E. cloacae", "AmpC"), "sma-wt": ("S. marcescens", "Wild type"),
    "pae-wt": ("P. aeruginosa", "Susceptible"), "pae-dtr": ("P. aeruginosa", "DTR"), "aba-oxa23": ("A. baumannii", "OXA-23"),
    "stm-wt": ("S. maltophilia", "L1 and L2"), "sau-mrsa": ("S. aureus", "MRSA"), "efm-vana": ("E. faecium", "vanA VRE"),
}
_DRUG = {
    "ampicillin-sulbactam": "Amp-|sulb", "piperacillin-tazobactam": "Pip-|taz", "ceftriaxone": "Ceftri-|axone",
    "cefepime": "Cef-|epime", "ertapenem": "Erta-|penem", "meropenem": "Mero-|penem", "ceftazidime-avibactam": "Ceftaz-|avi",
    "aztreonam-avibactam": "Aztreo-|avi", "ceftolozane-tazobactam": "Ceftol-|tazo", "cefiderocol": "Cefide-|rocol",
    "sulbactam-durlobactam": "Sulb-|durlo", "meropenem-vaborbactam": "Mero-|vabor", "amikacin": "Ami-|kacin",
    "polymyxin-b": "Poly-|myxin B", "tigecycline": "Tige-|cycline", "levofloxacin": "Levo-|floxacin",
    "co-trimoxazole": "Co-tri-|moxazole", "vancomycin": "Vanco-|mycin", "linezolid": "Line-|zolid", "daptomycin": "Dapto-|mycin",
}
_GROUP = {"enterobacterales": "Enterobacterales", "non-fermenters": "Non-fermenters", "gram-positive": "Gram-positives"}


def _load(name):
    with open(os.path.join(_cfg.ABX_CARDS_DIR, name), encoding="utf-8") as f:
        return json.load(f)


def _src(refs):
    return [[r["id"], r.get("at") or ""] for r in refs or []]


def payload(include_unsigned=False):
    """{bugs, drugs, cells: {bug: {drug: [row]}}, src}. Ungraded pairs are left out."""
    bugs, cells, drugs, sources = (_load(n) for n in ("bugs.json", "cells.json", "drugs.json", "sources.json"))
    if not include_unsigned:
        bugs = [b for b in bugs if b["signoff"]["by"] and b["signoff"]["on"]]
    keep = {b["id"] for b in bugs}
    out, used = {}, set()
    for c in cells:
        if c["bug"] not in keep or c["verdict"] == "ungraded":
            continue
        row = {"s": c["site"], "in": c["sites_checked"], "v": c["verdict"], "r": c["reason"], "src": _src(c["src"])}
        if c["needs_partner"]:
            row["p"] = c["needs_partner"]
        if c["only_if"]:
            row["if"] = c["only_if"]
        out.setdefault(c["bug"], {}).setdefault(c["drug"], []).append(row)
        used.update(x[0] for x in row["src"])
    rows = []
    for b in bugs:
        name, tag = _BUG[b["id"]]
        why = {"q": b["why"]["stem"], "o": b["why"]["options"], "k": b["why"]["key"], "src": _src(b["why"]["src"])}
        used.update(x[0] for x in why["src"])
        rows.append({"id": b["id"], "n": name, "t": tag, "full": b["organism"], "g": _GROUP[b["group"]],
                     "site": b["lead_site"], "mech": b["mechanism"], "lab": b["lab_clue"]["text"],
                     "india": (b["india"] or {}).get("text", ""), "alt": (b["if_unavailable"] or {}).get("text", ""),
                     "pairs": b["pairs"], "why": why, "take": b["take_home"],
                     "signed": bool(b["signoff"]["by"] and b["signoff"]["on"])})
    return {
        "bugs": rows,
        "drugs": [{"id": d["id"], "n": d["name"], "s": _DRUG[d["id"]].split("|"), "c": d["class"], "a": d["aware"] or ""}
                  for d in drugs],
        "cells": out,
        "src": {k: {"t": sources[k]["title"], "u": sources[k]["url"] or ""} for k in sorted(used)},
    }
