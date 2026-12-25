"""Antibiotics page (read path): the card files in `ABX_CARDS_DIR` turned into what `portal_static/abx.js` draws.

The files are generator output, so edit the generator and copy them in again rather than editing them by hand.
Cards without a signature are sent to admins only; everyone else with Topics access gets the signed cards.
Per-user scores (`progress`) and wrong-verdict reports are validated and merged here; the routes are in `redefined_ui.py`.
"""

import json
import os
import re

from acumen_core import config as _cfg

_GROUP = {"enterobacterales": "Enterobacterales", "non-fermenters": "Non-fermenters", "gram-positive": "Gram-positives",
          "anaerobes": "Anaerobes", "other": "Atypical and others"}

# The wheel spins one deck at a time. Every playable bug the generator knows belongs to exactly one deck,
# so a new card needs no change here; test_abx.py checks that.
_DECKS = [
    ("everyday", "Everyday", ["eco-wt", "sma-wt", "pmp-wt", "pae-wt", "sau-mssa", "efa-wt", "spn-s", "spy-wt", "bfr-wt", "cdi-wt"]),
    ("enterobacterales", "Resistant Enterobacterales", ["eco-esbl", "eco-ndm", "kpn-esbl", "kpn-oxa48", "kpn-ndm", "kpn-kpc",
                                                        "kpn-ndm-oxa48", "kpn-ncp", "kpn-cre-pmbr", "ecl-ampc"]),
    ("nonfermenters", "Non-fermenters", ["pae-dtr", "pae-mbl", "aba-wt", "aba-oxa23", "aba-ndm", "stm-wt", "bcc-wt"]),
    ("grampositive", "ICU Gram-positives", ["sau-mrsa", "efm-vana", "cns-mr", "spn-r", "lmo-wt"]),
    ("atypical", "Atypical and tropical", ["sty-cipr", "bps-wt", "nme-wt", "leg-wt", "mpn-wt", "ots-wt", "lep-wt", "noc-spp"]),
]
_BET = 8  # a round offers this many drugs, so a bug needs as many graded at its own site to go on the wheel
_SMALL = 4  # a deck with fewer bugs than this shares one "Mixed ICU bugs" wheel until it fills


def decks(bug_ids):
    """[{id, n, bugs}] for the bugs given. Empty decks are left out. Small decks are joined as "Mixed ICU bugs",
    and a lone small deck joins the smallest of the others, so that no wheel has only two or three bugs."""
    have = set(bug_ids)
    out = [{"id": key, "n": name, "bugs": [b for b in ids if b in have]} for key, name, ids in _DECKS]
    out = [d for d in out if d["bugs"]]
    small = [d for d in out if len(d["bugs"]) < _SMALL]
    if len(small) == 1 and len(out) > 1:
        small.append(min((d for d in out if d not in small), key=lambda d: len(d["bugs"])))
    if len(small) < 2:
        return out
    mixed = {"id": "mixed", "n": "Mixed ICU bugs", "bugs": [b for d in out if d in small for b in d["bugs"]]}
    return [d for d in out if d not in small] + [mixed]


def _load(name):
    with open(os.path.join(_cfg.ABX_CARDS_DIR, name), encoding="utf-8") as f:
        return json.load(f)


def _src(refs):
    return [[r["id"], r.get("at") or ""] for r in refs or []]


def _graded(by_drug, site):
    """How many drugs have a graded row at this site (a "no cover at any site" row counts if that site was checked)."""
    return sum(any(r["s"] == site or (r["s"] == "any" and site in r["in"]) for r in rows) for rows in by_drug.values())


def payload(include_unsigned=False):
    """{bugs, drugs, cells: {bug: {drug: [row]}}, decks, src}. Ungraded pairs are left out."""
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
        why = {"q": b["why"]["stem"], "o": b["why"]["options"], "k": b["why"]["key"], "src": _src(b["why"]["src"])}
        used.update(x[0] for x in why["src"])
        rows.append({"id": b["id"], "n": b["label"], "t": b["tag"], "play": b.get("playable", True) and _graded(out.get(b["id"], {}), b["lead_site"]) >= _BET, "full": b["organism"], "g": _GROUP[b["group"]],
                     "site": b["lead_site"], "mech": b["mechanism"], "lab": b["lab_clue"]["text"],
                     "india": (b["india"] or {}).get("text", ""), "alt": (b["if_unavailable"] or {}).get("text", ""),
                     "pairs": b["pairs"], "why": why, "take": b["take_home"],
                     "signed": bool(b["signoff"]["by"] and b["signoff"]["on"])})
    return {
        "bugs": rows,
        "drugs": [{"id": d["id"], "n": d["name"], "s": d["column"], "c": d["class"], "a": d["aware"] or ""}
                  for d in drugs],
        "cells": out,
        "decks": decks(b["id"] for b in rows if b["play"]),
        "src": {k: {"t": sources[k]["title"], "u": sources[k]["url"] or ""} for k in sorted(used)},
    }


# ---------------------------------------------------------------------------
# Per-user progress and wrong-verdict reports (stored in the KV by redefined_ui.py)
# ---------------------------------------------------------------------------

PROGRESS_KEY = "abx_progress"
_DAY_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_DAYS_KEPT = 400
_DUE_KEPT = 12
_SCORE_MAX = {"best": 10, "days": 10, "spin": 8, "fill": 8}
_SITE_RE = re.compile(r"^[a-z]{2,20}$")


def known_ids():
    """({every bug id in the card files}, {every drug id}, {signed bug ids})."""
    bugs = _load("bugs.json")
    return ({b["id"] for b in bugs}, {d["id"] for d in _load("drugs.json")},
            {b["id"] for b in bugs if b["signoff"]["by"] and b["signoff"]["on"]})


def empty_progress():
    return {"best": {}, "days": {}, "spin": {}, "fill": {}, "due": []}


def _score(v, top):
    try:
        return max(0, min(int(v), top))
    except (TypeError, ValueError):
        return None


def clean_progress(data):
    """A stored or incoming progress dict cut down to known ids, whole-number scores and sane sizes."""
    bugs, drugs, _ = known_ids()
    data = data if isinstance(data, dict) else {}
    out = empty_progress()
    for key, ids in (("best", bugs), ("fill", bugs), ("spin", drugs)):
        for k, v in (data.get(key) if isinstance(data.get(key), dict) else {}).items():
            s = _score(v, _SCORE_MAX[key])
            if k in ids and s is not None:
                out[key][k] = s
    days = data.get("days") if isinstance(data.get("days"), dict) else {}
    for k, v in days.items():
        if isinstance(k, str) and _DAY_RE.match(k) and isinstance(v, dict):
            s = _score(v.get("t"), _SCORE_MAX["days"])
            if v.get("b") in bugs and s is not None:
                out["days"][k] = {"b": v["b"], "t": s}
    for k in sorted(out["days"])[:-_DAYS_KEPT]:
        out["days"].pop(k)
    due = data.get("due") if isinstance(data.get("due"), list) else []
    out["due"] = list(dict.fromkeys(b for b in due if b in bugs))[:_DUE_KEPT]
    return out


def merge_progress(stored, body):
    """Scores keep the higher value, days are added (the first result for a date stands), the missed-bug list is replaced
    when the body carries one, and {"reset": true} starts again."""
    if isinstance(body, dict) and body.get("reset") is True:
        return empty_progress()
    cur, inc = clean_progress(stored), clean_progress(body)
    for key in ("best", "fill", "spin"):
        for k, v in inc[key].items():
            cur[key][k] = max(cur[key].get(k, 0), v)
    for k, v in inc["days"].items():
        cur["days"].setdefault(k, v)
    for k in sorted(cur["days"])[:-_DAYS_KEPT]:
        cur["days"].pop(k)
    if isinstance(body, dict) and isinstance(body.get("due"), list):
        cur["due"] = inc["due"]
    return cur


def report_row(bug, drug, site, signed_only):
    """The card row a learner is reporting, or None when no such row exists (or the bug is unsigned and the caller
    may only see signed ones). Only graded rows can be reported."""
    bugs, drugs, signed = known_ids()
    if bug not in bugs or drug not in drugs or not isinstance(site, str) or not _SITE_RE.match(site):
        return None
    if signed_only and bug not in signed:
        return None
    for c in _load("cells.json"):
        if c["bug"] == bug and c["drug"] == drug and c["verdict"] != "ungraded" and (
                c["site"] == site or (c["site"] == "any" and site in c["sites_checked"])):
            return c
    return None
