"""Portal read side of the note bundles (stdlib only): bundle -> the note row the portal already serves.

`rows(root)` returns one dict per bundle with exactly the keys `portal.loaders.load_theory_notes` produces for a
file note (id, title, md, system, subtopic, rel, date_added, fmt, html_rel) plus `uid`, so the SPA, the
bootstrap index, the print route and the engines need no change. `render_html(uid, root)` renders the page on
request. Both are cached in-process by the bundle's content hashes (a changed bundle is re-read, an unchanged
one never is). Nothing here writes anything.

Compatibility (docs/NOTE_BUNDLE_SPEC.md): `meta.legacy = {id, rel, aliases[]}` keeps the old ids; a bundle
without it is addressed by its uid (`id = rel = uid`). A migrated note whose shape was a plain Markdown file
(`meta.shape` md / md-extensionless) stays `fmt: "md"` with `md` = its plain text, so the SPA renders it as before.
"""

import os
import threading

from . import parse, plain, render
from .store import Store

_LOCK = threading.Lock()
_ROWS = {}    # (root, uid) -> (sig, row)
_HTML = {}    # (root, uid) -> (sig, html)


def _sig(meta):
    return (meta.get("topic_sha"), meta.get("items_sha"), meta.get("template"), meta.get("rev"), meta.get("title"),
            meta.get("system"), meta.get("subtopic"), meta.get("date_added"), str(meta.get("legacy")), meta.get("kind"), meta.get("order"),
            meta.get("source_file"), meta.get("year"), meta.get("doi"))


def _read(root, uid, name):
    with open(os.path.join(root, uid, name), encoding="utf-8") as f:
        return f.read()


def _row(root, meta):
    uid = meta["uid"]
    topic = parse.parse_topic(_read(root, uid, "topic.md"), "topic.md")
    try:
        items = parse.parse_items(_read(root, uid, "items.json"), "items.json")
    except OSError:
        items = None
    leg = meta.get("legacy") or {}
    shape = str(meta.get("shape") or "html")
    row = {
        "id": leg.get("id") or uid,
        "title": meta.get("title") or topic.fm.get("title") or uid,
        "md": plain.to_plain(topic, items),
        "system": meta.get("system") or topic.fm.get("system") or "General",
        "subtopic": meta.get("subtopic") or topic.fm.get("subtopic") or "General",
        "rel": leg.get("rel") or uid,
        "date_added": meta.get("date_added") or topic.fm.get("date_added") or (meta.get("created_at") or "")[:10],
        "fmt": "md" if shape in ("md", "md-extensionless") else "html",
        "html_rel": "",
        "uid": uid,
    }
    if meta.get("kind") == "practical":               # theory rows stay exactly as before (golden-snapshot invariance)
        row["kind"] = "practical"
        row["order"] = meta.get("order") if isinstance(meta.get("order"), int) else 0
    if meta.get("kind") == "guideline":
        row.update({"kind": "guideline", "source_file": meta.get("source_file") or "", "year": meta.get("year") or "",
                    "doi": meta.get("doi") or "", "issued_by": (topic.fm.get("chips") or [""])[0],
                    "short": topic.fm.get("h1") or "", "brief": topic.fm.get("subtitle") or ""})
    return row


def rows(root):
    """[note row] for every readable bundle under `root`, unsorted; a broken bundle is skipped, never raised."""
    root = os.path.abspath(root)
    out = []
    for meta in Store(root).scan():
        key = (root, meta["uid"])
        sig = _sig(meta)
        hit = _ROWS.get(key)
        if hit and hit[0] == sig:
            out.append(hit[1])
            continue
        try:
            row = _row(root, meta)
        except (OSError, ValueError, parse.RenderError):
            continue
        with _LOCK:
            _ROWS[key] = (sig, row)
        out.append(row)
    return out


def aliases(root):
    """{old id or old rel: surviving note id} for the notes that were retired into a bundle."""
    root = os.path.abspath(root)
    out = {}
    for meta in Store(root).scan():
        leg = meta.get("legacy") or {}
        survivor = leg.get("id") or meta["uid"]
        for a in leg.get("aliases") or []:
            if isinstance(a, dict):
                for k in ("id", "rel"):
                    if a.get(k):
                        out[a[k]] = survivor
    return out


def retired_rels(root):
    """Legacy `rel` values that a bundle replaces (its own legacy.rel and every alias rel)."""
    root = os.path.abspath(root)
    out = set()
    for meta in Store(root).scan():
        leg = meta.get("legacy") or {}
        if leg.get("rel"):
            out.add(leg["rel"])
        for a in leg.get("aliases") or []:
            if isinstance(a, dict) and a.get("rel"):
                out.add(a["rel"])
    return out


def render_html(uid, root):
    """Full HTML page of one bundle, or None if it is missing or does not render."""
    root = os.path.abspath(root)
    store = Store(root)
    meta = next((m for m in store.scan() if m.get("uid") == uid), None)
    if not meta:
        return None
    key = (root, uid)
    sig = _sig(meta)
    hit = _HTML.get(key)
    if hit and hit[0] == sig:
        return hit[1]
    try:
        topic = parse.parse_topic(_read(root, uid, "topic.md"), "topic.md")
        items = parse.parse_items(_read(root, uid, "items.json"), "items.json")
        page = render.render_page(topic, items, allow_raw=bool(meta.get("seed") or meta.get("raw_ok")))
    except (OSError, ValueError, parse.RenderError):
        return None
    with _LOCK:
        _HTML[key] = (sig, page)
    return page
