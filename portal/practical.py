"""Practical topics in the portal (read path). Independent of NOTE_BUNDLES: the store root is separate
(`PRACTICAL_BUNDLES_DIR`), so Theory loaders/scanners never see these notes.

`tiles()` is the bootstrap payload (metadata only); `find(id)` and `page_html(row)` serve one reader page.
"""

import os

from acumen_core import config as _cfg
from acumen_core.note_bundle import read as _read


def _root():
    return os.path.abspath(_cfg.PRACTICAL_BUNDLES_DIR)


def _rows():
    if not os.path.isdir(_root()):
        return []
    return [r for r in _read.rows(_root()) if r.get("kind") == "practical"]


def tiles():
    """[{title, order, topics:[{id, title, subtopic, order, words}]}] sorted by order (tile = bundle `system`)."""
    by = {}
    for r in _rows():
        t = by.setdefault(r["system"], {"title": r["system"], "order": r["order"], "topics": []})
        t["order"] = min(t["order"], r["order"])
        t["topics"].append({"id": r["id"], "title": r["title"], "subtopic": r.get("subtopic") or "",
                            "order": r["order"], "words": len(str(r.get("md") or "").split())})
    out = sorted(by.values(), key=lambda t: (t["order"], t["title"]))
    for t in out:
        t["topics"].sort(key=lambda x: (x["order"], x["title"]))
    return out


def find(note_id):
    return next((r for r in _rows() if r["id"] == note_id or r.get("rel") == note_id), None)


def page_html(row):
    return _read.render_html(row["uid"], _root()) if row and row.get("uid") else None
