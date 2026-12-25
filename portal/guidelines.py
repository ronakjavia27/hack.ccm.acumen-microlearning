"""Interactive guideline pages in the portal (read path). Independent of NOTE_BUNDLES, like portal/practical.py.

A page is a bundle under GUIDELINE_BUNDLES_DIR (kind "guideline"). Its `source_file` is matched to the saved ledger row by
file stem, so the row keeps its id and file name (saved bookmarks, pearls and links still resolve) and only gains `page`.
A page without a ledger row becomes a row of its own, id `g-<uid>`.
"""

import os
import re

from acumen_core import config as _cfg
from acumen_core.note_bundle import read as _read

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;500;600'
         '&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap">')


def _root():
    return os.path.abspath(_cfg.GUIDELINE_BUNDLES_DIR)


def stem(name):
    return re.sub(r"\.[A-Za-z0-9]+$", "", str(name or "")).strip()


def _rows():
    if not os.path.isdir(_root()):
        return []
    return [r for r in _read.rows(_root()) if r.get("kind") == "guideline" and r.get("source_file")]


def find(file_name):
    s = stem(file_name)
    return next((r for r in _rows() if stem(r["source_file"]) == s), None) if s else None


def merge(articles):
    """Ledger rows (redefined_ui._articles) with `page: true` on those that have an interactive page, plus page-only rows."""
    pages = {stem(r["source_file"]): r for r in _rows()}
    if not pages:
        return articles
    out, seen = [], set()
    for a in articles:
        r = pages.get(stem(a.get("file_name"))) if str(a.get("type", "")).lower() == "guideline" else None
        if r:
            seen.add(stem(r["source_file"]))
            a = dict(a, page=True, title=r["title"], system=r["system"], subtopic=r["subtopic"],
                     year=a.get("year") or str(r["year"] or ""), short=r["short"], brief=r["brief"])
        out.append(a)
    for s, r in sorted(pages.items()):
        if s in seen:
            continue
        doi = r["doi"]
        out.append({"id": "g-" + r["uid"], "title": r["title"], "authors": "", "journal": r["issued_by"], "year": str(r["year"] or ""),
                    "system": r["system"], "subtopic": r["subtopic"], "type": "Guideline",
                    "doi": doi if not doi or doi.startswith("http") else "https://doi.org/" + doi,
                    "file_name": r["source_file"], "date_added": str(r.get("date_added") or ""), "page": True,
                    "short": r["short"], "brief": r["brief"]})
    return out


def page_html(row):
    """The full page, or None when it does not render (the caller then falls back to the saved summary)."""
    return _read.render_html(row["uid"], _root()) if row and row.get("uid") else None


def print_html(row):
    """The page with its web fonts and an automatic print dialog; its own print styles show every section."""
    page = page_html(row)
    if page is None:
        return None
    script = "<script>addEventListener('load',function(){document.fonts.ready.then(function(){setTimeout(print,300)})})</script>"
    page = page.replace("</head>", FONTS + "</head>", 1)
    k = page.rindex("</body>")
    return page[:k] + script + page[k:]
