"""Portal data loaders (summaries, pearls, trials, flashcards, theory notes, related links)
with the in-memory loader cache."""

import os
import json
import re
from datetime import datetime
from html.parser import HTMLParser

from portal.settings import CONDENSED_TRIALS_DIR, ESBICM_INDEX_PATH, JSON_TRACKER_FILE, OUTPUT_DIR, PEARLS_JSON


# ---------------------------------------------------------------------------
# Loader cache. Content files only change on deploy (Vercel's filesystem is
# read-only), so each loader's result is kept in memory and reused. Locally the
# console and pipelines edit files in place, so the cache is keyed on the
# (path, mtime, size) of every file the loader reads and reloads on any change.
# Cached values are shared between requests: callers must not mutate them.
# ---------------------------------------------------------------------------
import functools
import threading

_LOADER_CACHE = {}
_LOADER_LOCK = threading.Lock()
_READONLY_FS = bool(os.environ.get("VERCEL"))


def _files_sig(files=(), dirs=()):
    sig = []
    for path in files:
        try:
            st = os.stat(path)
            sig.append((path, st.st_mtime_ns, st.st_size))
        except OSError:
            sig.append((path, None, None))
    for base in dirs:
        for root, _, fnames in os.walk(base):
            for fn in fnames:
                fp = os.path.join(root, fn)
                try:
                    st = os.stat(fp)
                except OSError:
                    continue
                sig.append((fp, st.st_mtime_ns, st.st_size))
    return tuple(sorted(sig, key=lambda x: x[0]))


def _cached_loader(files=(), dirs=()):
    """Cache a no-argument loader; files/dirs are callables or sequences of
    paths it reads (resolved at call time so env/config overrides apply)."""
    def deco(fn):
        key = fn.__name__

        @functools.wraps(fn)
        def wrapper():
            hit = _LOADER_CACHE.get(key)
            if hit is not None and _READONLY_FS:
                return hit[1]
            f = files() if callable(files) else files
            d = dirs() if callable(dirs) else dirs
            sig = _files_sig(f, d)
            if hit is not None and hit[0] == sig:
                return hit[1]
            with _LOADER_LOCK:
                hit = _LOADER_CACHE.get(key)
                if hit is not None and hit[0] == sig:
                    return hit[1]
                val = fn()
                _LOADER_CACHE[key] = (sig, val)
                return val
        wrapper.uncached = fn
        return wrapper
    return deco


from acumen_core.config import (  # noqa: E402
    FLASHCARDS_DIR as _FLASHCARD_DIR,
    FLASHCARDS_INDEX_FILE as _FLASHCARD_INDEX,
    THEORY_MDS_DIR as _THEORY_DIR,
    UNIFIED_TRIALS_DIR as _UNIFIED_TRIALS_DIR,
    UNIFIED_TRIALS_INDEX_FILE as _UNIFIED_TRIALS_INDEX,
)

@_cached_loader(files=lambda: [JSON_TRACKER_FILE])
def load_approved_ledger():
    if not os.path.exists(JSON_TRACKER_FILE):
        return []
    try:
        with open(JSON_TRACKER_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, Exception):
        return []

@_cached_loader(files=lambda: [PEARLS_JSON, JSON_TRACKER_FILE])
def load_pearls():
    if not os.path.exists(PEARLS_JSON):
        return []
    try:
        with open(PEARLS_JSON, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            return []
        expected = ["id", "timestamp", "source_paper", "doi", "author", "system", "type", "pearl", "remarks", "file_name", "topic"]
        for entry in data:
            for k in expected:
                if k not in entry:
                    entry[k] = ""
        # Backfill system from source summaries
        try:
            with open(JSON_TRACKER_FILE, "r", encoding="utf-8") as f:
                summaries = json.load(f)
            summary_map = {}
            for s in summaries:
                fn = str(s.get("file_name", "")).strip()
                sys = str(s.get("system", "")).strip()
                if fn and sys:
                    summary_map[fn] = sys
            for p in data:
                fn = str(p.get("file_name", "")).strip()
                fn_pdf = fn[:-5] + ".pdf" if fn.endswith(".json") else fn
                cur = str(p.get("system", "")).strip()
                if fn_pdf in summary_map and not cur:
                    p["system"] = summary_map[fn_pdf]
        except Exception:
            pass
        return data
    except (json.JSONDecodeError, Exception):
        return []

@_cached_loader(files=lambda: [ESBICM_INDEX_PATH])
def load_trial_index():
    if not os.path.exists(ESBICM_INDEX_PATH):
        return []
    try:
        with open(ESBICM_INDEX_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, Exception):
        return []

@_cached_loader(files=lambda: [_UNIFIED_TRIALS_INDEX])
def load_unified_trial_index():
    """Rows of the unified trial store (hackccm.trial/v1, built by scripts/unify_trials.py).
    [] when the store has not been built, so callers can fall back to the ESBICM index."""
    try:
        with open(_UNIFIED_TRIALS_INDEX, "r", encoding="utf-8") as f:
            rows = json.load(f)
        return rows if isinstance(rows, list) else []
    except (OSError, ValueError):
        return []


def _unified_lookup(rows):
    by = {}
    for r in rows:
        by.setdefault(r.get("id", ""), r)
    for r in rows:  # legacy ESBICM slugs and aliases resolve to the unified record
        for s in r.get("esbicm") or []:
            by.setdefault(s, r)
    return by


def find_unified_trial(key):
    """Index row for a unified id or a legacy ESBICM slug/alias, else None."""
    rows = load_unified_trial_index()
    return _unified_lookup(rows).get(key) if rows and key else None


def find_unified_trial_by_condensed(system, name):
    """Index row whose legacy condensed refs include "System/Name", else None."""
    ref = f"{system}/{name}"
    return next((r for r in load_unified_trial_index() if ref in (r.get("cond") or [])), None)


def unified_trial_visible(row, trials_on, condensed_on):
    """A unified trial is shown when a flag covers one of its sources: `trials` covers
    ESBICM-derived records, `condensed_trials` covers condensed-derived ones. This only
    combines the two existing flags; the flag rules themselves stay in auth/redefined_ui/accounts."""
    src = row.get("src") or []
    return bool((trials_on and "esbicm" in src) or (condensed_on and "condensed" in src))


def load_unified_trial(row):
    """Full record for an index row (path is relative to the unified store)."""
    rel = str(row.get("path") or "")
    target = os.path.normpath(os.path.join(_UNIFIED_TRIALS_DIR, rel))
    if not rel or not target.startswith(os.path.normpath(_UNIFIED_TRIALS_DIR) + os.sep) or not os.path.exists(target):
        return None
    with open(target, "r", encoding="utf-8") as f:
        return json.load(f)


@_cached_loader(files=lambda: [_FLASHCARD_INDEX], dirs=lambda: [_FLASHCARD_DIR])
def load_flashcard_decks():
    """Load flashcard decks from the unified store (output_files/flashcards/).
    One deck per (system, subtopic) file; cards carry explicit front/back."""
    try:
        from acumen_core import flashcards as fc
    except Exception:
        return []
    decks = []
    try:
        idx = fc.load_flashcards_index()
    except Exception:
        return []
    for system in idx.get("systems", {}):
        for subtopic in idx["systems"][system]:
            data = fc.load_subtopic_file(system, subtopic)
            if not data or not data.get("cards"):
                continue
            cards = []
            for c in data["cards"]:
                if not isinstance(c, dict):
                    continue
                cards.append({
                    "id": str(c.get("id", "")),
                    "subtopic": str((c.get("data") or {}).get("original_subtopic") or c.get("subtopic", "")),
                    "front": str(c.get("front", "")),
                    "back": str(c.get("back", "")),
                    "status": str(c.get("status", "pending")),
                    "tags": sorted({str(t) for t in (c.get("tags") or []) if isinstance(t, str) and str(t).strip()}),
                })
            if cards:
                decks.append({
                    "id": f"{system}/{subtopic}",
                    "specialty": system,
                    "title": subtopic,
                    "cards": cards,
                    "subtopics": sorted({t for c in cards for t in c["tags"]}),
                })
    return decks


_HTML_EXT = (".html", ".htm")


class _TextOnly(HTMLParser):
    """Stdlib fallback for an interactive .html topic that has no .md sidecar yet:
    visible text + title, headings as markdown. (The pipeline writes the real
    sidecar with acumen_core.html_to_md; this only keeps the portal from breaking.)"""
    _SKIP = {"script", "style", "noscript", "svg", "head", "template", "nav", "button"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.title, self._skip, self._in_title = [], "", 0, False

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self._in_title = True
        if tag in self._SKIP:
            self._skip += 1
        elif tag in ("h1", "h2", "h3", "h4"):
            self.out.append("\n\n" + "#" * int(tag[1]) + " ")
        elif tag in ("p", "li", "tr", "div", "section", "br", "details", "summary"):
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag in self._SKIP and self._skip:
            self._skip -= 1
        elif tag in ("h1", "h2", "h3", "h4"):
            self.out.append("\n\n")

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        elif not self._skip:
            self.out.append(data)


def _html_to_text(html):
    p = _TextOnly()
    try:
        p.feed(html)
    except Exception:
        pass
    text = re.sub(r"[ \t\xa0]+", " ", "".join(p.out))
    text = re.sub(r"\n\s*\n+", "\n\n", text).strip()
    return re.sub(r"\s+", " ", p.title).strip(), text


@_cached_loader(dirs=lambda: [_THEORY_DIR])
def load_theory_notes():
    """Load Theory Topics: every file under output_files/Theory MDs/ (any
    extension) rendered as markdown by the portal. Notes are organized into
    {Specialty}/{Subtopic}/ subfolders (see classify_theory.py); a sidecar
    theory_notes_meta.json provides clean titles + taxonomy overrides.

    An interactive topic is Name.html plus a generated Name.md sidecar
    (acumen_core/html_to_md): one note, id = the .md filename, fmt="html",
    html_rel = the .html path. The portal shows the HTML; every pipeline step
    reads the .md. An .html with no sidecar yet is still listed (text fallback)."""
    notes = []
    base = os.path.join(OUTPUT_DIR, "Theory MDs")
    if not os.path.isdir(base):
        return notes
    meta = {}
    meta_path = os.path.join(base, "theory_notes_meta.json")
    if os.path.exists(meta_path):
        try:
            with open(meta_path, "r", encoding="utf-8") as f:
                meta = json.load(f)
        except Exception:
            meta = {}
    for root, dirs, fnames in os.walk(base):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        if root == base:
            fnames = [f for f in fnames if f != "theory_notes_meta.json"]
        stems = {os.path.splitext(f)[0] for f in fnames if not f.lower().endswith(_HTML_EXT)}
        for fn in sorted(fnames):
            path = os.path.join(root, fn)
            if not os.path.isfile(path):
                continue
            is_html = fn.lower().endswith(_HTML_EXT)
            if is_html and os.path.splitext(fn)[0] in stems:
                continue                      # paired with its .md sidecar: that row carries it
            try:
                with open(path, "r", encoding="utf-8", errors="replace") as f:
                    md_in = f.read()
            except Exception:
                continue
            html_path, html_title = "", ""
            if is_html:                       # orphan HTML (sidecar not generated yet)
                html_path = path
                html_title, md_in = _html_to_text(md_in)
            else:
                for ext in _HTML_EXT:
                    cand = os.path.splitext(path)[0] + ext
                    if os.path.isfile(cand):
                        html_path = cand
                        break
            rel = os.path.relpath(path, base)
            rel_slash = rel.replace(os.sep, "/")
            # The reserved BOOKS/ subfolder (chaptered books) is quarantined from
            # the portal for now — skip it so books don't surface as notes.
            if rel_slash.upper().startswith("BOOKS/"):
                continue
            m_entry = meta.get(rel_slash) or {}
            # folder-derived taxonomy (ground truth = folder structure)
            parts = rel.split(os.sep)
            system = m_entry.get("system") or (parts[0] if len(parts) > 1 else "General")
            subtopic = m_entry.get("subtopic") or (parts[1] if len(parts) > 1 else "General")
            # title: manifest > first heading (any level, after any leading img) > cleaned filename
            title = m_entry.get("title") or html_title or ""
            if not title:
                body_head = md_in
                if body_head.startswith("<img") and "\n" in body_head:
                    body_head = body_head.split("\n", 1)[1]
                mm = re.search(r"^\s*#{1,6}\s+(.+?)\s*$", body_head, re.M)
                title = mm.group(1).strip() if mm else ""
            if not title:
                title = os.path.splitext(fn)[0].replace("_", " ")
            processed_at = m_entry.get("processed_at") or ""
            date_added = processed_at[:10] if processed_at else datetime.fromtimestamp(os.path.getmtime(path)).strftime("%Y-%m-%d")
            notes.append({
                "id": fn,
                "title": title,
                "md": md_in,
                "system": system,
                "subtopic": subtopic,
                "rel": rel_slash,
                "date_added": date_added,
                "fmt": "html" if html_path else "md",
                "html_rel": os.path.relpath(html_path, base).replace(os.sep, "/") if html_path else "",
            })
    notes.sort(key=lambda n: (n.get("system") or "", n.get("subtopic") or "", n["title"].lower()))
    return notes

@_cached_loader(files=lambda: [JSON_TRACKER_FILE], dirs=lambda: [OUTPUT_DIR])
def load_related_links():
    """Load output_files/related_links.json (precomputed by acumen_core/linker.py).

    Returns {catalog, index, generated_at, entity_count}:
      catalog = [{id, kind, system, type, subtopic, title, tags}] for every
                known entity — built from the full entity catalog so entries
                that haven't been linked yet still resolve; stored tags from
                the links file are merged in.
      index   = {entity_id: [{to, kind, reason, weight}]} — forward + reverse
                edges merged per entity so both directions resolve instantly."""
    from acumen_core.linking import entity_catalog
    path = os.path.join(OUTPUT_DIR, "related_links.json")
    empty = {"catalog": [], "index": {}, "generated_at": "", "entity_count": 0}
    if not os.path.exists(path):
        return empty
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, Exception):
        return empty
    entities = data.get("entities") or {}
    if not isinstance(entities, dict):
        return empty

    # Full catalog: every known entity (complete even mid-run); merge stored tags
    catalog = []
    try:
        base_catalog = entity_catalog()
    except Exception:
        base_catalog = []
    if base_catalog:
        for ent in base_catalog:
            eid = ent["id"]
            stored = entities.get(eid) or {}
            catalog.append({
                "id": eid,
                "kind": stored.get("kind") or ent.get("kind", ""),
                "system": stored.get("system") or ent.get("system", ""),
                "type": stored.get("type") or ent.get("type", ""),
                "subtopic": stored.get("subtopic") or ent.get("subtopic", ""),
                "title": stored.get("title") or ent.get("title", "") or eid,
                "tags": stored.get("tags") or [],
            })
    else:
        for eid, ent in entities.items():
            catalog.append({
                "id": eid,
                "kind": ent.get("kind", ""),
                "system": ent.get("system", ""),
                "type": ent.get("type", ""),
                "subtopic": ent.get("subtopic", ""),
                "title": ent.get("title", "") or eid,
                "tags": ent.get("tags") or [],
            })
    catalog_ids = {c["id"] for c in catalog}

    index = {}
    for eid, ent in entities.items():
        if eid not in catalog_ids:
            continue
        index.setdefault(eid, [])
        for lb in ent.get("links") or []:
            t = lb.get("to")
            if not t or t == eid or t not in catalog_ids:
                continue
            edge = {
                "to": t,
                "kind": lb.get("kind", ""),
                "reason": lb.get("reason", "same topic"),
                "weight": lb.get("weight", 0.5),
            }
            index.setdefault(eid, []).append(edge)
            index.setdefault(t, []).append(dict(edge, to=eid, kind=ent.get("kind", "")))
    for eid, lst in index.items():
        dedup = {}
        for lb in lst:
            cur = dedup.get(lb["to"])
            if cur is None or (lb.get("weight") or 0) > (cur.get("weight") or 0):
                dedup[lb["to"]] = lb
        index[eid] = sorted(dedup.values(), key=lambda x: -(x.get("weight") or 0))
    return {
        "catalog": catalog,
        "index": index,
        "generated_at": data.get("generated_at", ""),
        "entity_count": data.get("entity_count", 0),
    }

@_cached_loader(dirs=lambda: [CONDENSED_TRIALS_DIR])
def load_condensed_trial_index():
    if not os.path.exists(CONDENSED_TRIALS_DIR):
        return []
    index = []
    for root, dirs, fnames in os.walk(CONDENSED_TRIALS_DIR):
        for fname in fnames:
            if not fname.endswith(".json"):
                continue
            rel = os.path.relpath(os.path.join(root, fname), CONDENSED_TRIALS_DIR)
            parts = rel.split(os.sep)
            system = parts[0] if len(parts) > 1 else "Other"
            name = os.path.splitext(fname)[0]
            entry = {"system": system, "name": name, "file_rel": rel}
            try:
                with open(os.path.join(root, fname), "r", encoding="utf-8") as f:
                    payload = json.load(f)
                entry["trial_name"] = payload.get("trial_name", "")
                entry["one_liner"] = payload.get("one_liner", "")
                entry["trial_type"] = payload.get("trial_type", "")
                entry["result_category"] = payload.get("result_category", "")
                entry["sample_size"] = payload.get("sample_size", "")
                y = payload.get("year", "")
                entry["year"] = int(y) if y and str(y).isdigit() else 0
                keywords = payload.get("keywords", [])
                entry["keywords_str"] = " ".join(keywords) if isinstance(keywords, list) else str(keywords)
            except Exception:
                pass
            index.append(entry)
    return sorted(index, key=lambda x: x["name"])

def load_condensed_trial(system, name):
    target = os.path.join(CONDENSED_TRIALS_DIR, system, f"{name}.json")
    if not os.path.exists(target):
        return None
    with open(target, "r", encoding="utf-8") as f:
        return json.load(f)
