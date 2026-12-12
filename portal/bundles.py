"""Note bundles in the portal (read path). Everything here is inert unless NOTE_BUNDLES=1.

`merge_notes(file_notes)` is the single place where bundle rows join the file notes; the loaders, the note
route, the print route, the linker and the progress/bookmark alias mapping all go through it, so
NOTE_BUNDLES=0 can only ever mean "the file notes, untouched".
"""

import copy
import os

from acumen_core import config as _cfg
from acumen_core.note_bundle import read as _read


def enabled():
    return _cfg.note_bundles_enabled()


def _root():
    return os.path.abspath(_cfg.NOTE_BUNDLES_DIR)


def merge_notes(file_notes):
    """File notes + bundle notes. A bundle replaces the file note with the same rel and hides the notes that were
    retired into it (their ids resolve through alias_map). Sorted like the file loader."""
    if not enabled():
        return file_notes
    brows = _read.rows(_root())
    if not brows:
        return file_notes
    hidden = _read.retired_rels(_root())
    ids = {b["id"] for b in brows}
    notes = [n for n in file_notes if n.get("rel") not in hidden and n.get("id") not in ids] + brows
    notes.sort(key=lambda n: (n.get("system") or "", n.get("subtopic") or "", n["title"].lower()))
    return notes


def alias_map():
    """{retired id or rel: surviving note id}; empty when the flag is off."""
    return _read.aliases(_root()) if enabled() else {}


def page_html(note):
    """Rendered page of a bundle note row (None for a file note or a bundle that does not render)."""
    uid = note.get("uid") if enabled() else None
    return _read.render_html(uid, _root()) if uid else None


def remap_progress(data):
    """Progress read: entries kept under a retired note id are shown on the surviving note (merged, not deleted)."""
    amap = alias_map()
    if not amap or not isinstance(data, dict):
        return data
    data = copy.deepcopy(data)                       # never mutate what the KV layer may have cached
    notes = data.get("notes")
    if isinstance(notes, dict):
        for old, new in amap.items():
            v = notes.get(old)
            if isinstance(v, dict) and old != new:
                cur = dict(notes.get(new) or {})
                cur["p"] = max(int(v.get("p") or 0), int(cur.get("p") or 0))
                if v.get("r") and not cur.get("r"):
                    cur["r"] = v["r"]
                notes[new] = cur
    last = data.get("last")
    if isinstance(last, dict) and last.get("note") in amap:
        last["note"] = amap[last["note"]]
    return data


def remap_bookmarks(data):
    """Bookmark read: a `note:<retired id>` bookmark resolves to the surviving note."""
    amap = alias_map()
    if not amap or not isinstance(data, dict) or not isinstance(data.get("items"), dict):
        return data
    data = copy.deepcopy(data)
    items = data["items"]
    for ref in [r for r in items if r.startswith("note:") and r[5:] in amap]:
        new_ref = "note:" + amap[ref[5:]]
        it = items.pop(ref)
        if new_ref not in items and isinstance(it, dict):
            items[new_ref] = dict(it, ref=new_ref)
    return data
