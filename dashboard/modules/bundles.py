"""Note-bundle console module (kind "bundles"): list / edit / preview / export / re-project note bundles.

A bundle is `note_bundles/<uid>/{topic.md, items.json, meta.json, history.jsonl}` (Practical: `practical_bundles/`, Guidelines: `guideline_bundles/`) (docs/NOTE_BUNDLE_SPEC.md).
The console never writes a bundle-owned flashcard / MCQ / pearl straight into the stores: every edit goes
through `acumen_core.note_bundle.ingest.ingest_texts` (the same validation + projection the drop-folder ingester
runs), so the console and the watcher cannot disagree about what a bundle may contain.

Concurrency: there is no lock against the watcher. An edit must carry the `rev` it was loaded at; a stale `rev`
is refused, and `Store.write` is an atomic folder swap, so a race ends as "stale, reload" and never as a mix.

Item id = the bundle uid.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional

from acumen_core import config as _cfg
from acumen_core.note_bundle import ingest, parse, project, render, spec
from acumen_core.note_bundle.store import Store, canonical_items
from acumen_core.note_bundle import validate as _validate

from . import ModuleSpec, ItemNotFound
from ..storage import REPO_ROOT, audit

HISTORY_SHOWN = 15


# ---------------------------------------------------------------- seams (tests point these at a temp store)
def _root() -> str:
    return os.path.abspath(os.environ.get("NOTE_BUNDLES_DIR") or _cfg.NOTE_BUNDLES_DIR)


def _store() -> Store:
    return Store(_root())


def _practical_root() -> str:
    return os.path.abspath(os.environ.get("PRACTICAL_BUNDLES_DIR") or _cfg.PRACTICAL_BUNDLES_DIR)


def _pstore() -> Store:
    return Store(_practical_root(), kind="practical")


def _guideline_root() -> str:
    return os.path.abspath(os.environ.get("GUIDELINE_BUNDLES_DIR") or _cfg.GUIDELINE_BUNDLES_DIR)


def _gstore() -> Store:
    return Store(_guideline_root(), kind="guideline")


def _store_for(uid: Any) -> Store:
    """The store that holds this uid: practical or guideline when one has it, else the theory store (uids never collide)."""
    return next((s for s in (_pstore(), _gstore()) if s.exists(str(uid))), None) or _store()


def _targets() -> project.Targets:
    return project.real_targets()


def _rel_repo(p: Any) -> str:
    try:
        return str(Path(p).resolve().relative_to(REPO_ROOT)).replace("\\", "/")
    except ValueError:
        return str(p)


# ---------------------------------------------------------------- helpers
def _load(uid: str) -> Dict[str, Any]:
    b = _store_for(uid).load(str(uid))
    if not b:
        raise ItemNotFound(f"bundles/{uid}")
    return b


def _plan_summary(plan: Optional[project.Plan]) -> Dict[str, Any]:
    if plan is None:
        return {"counts": {}, "conflicts": [], "refused": None, "ops": 0}
    return {"counts": plan.counts(), "conflicts": list(plan.conflicts), "refused": plan.refused, "ops": len(plan.ops)}


def _dry_plan(uid: str) -> Dict[str, Any]:
    """What a projection of the stored bundle would change in the stores right now (never writes)."""
    try:
        plans, _ = project.project_bundles(_store_for(uid), [uid], _targets(), dry_run=True, persist_ids=False)
        return _plan_summary(plans[0])
    except Exception as e:                                   # noqa: BLE001 - a broken store must not break the editor
        return {"counts": {}, "conflicts": [], "refused": "dry run failed: %s" % e, "ops": 0}


def _texts(b: Dict[str, Any], fields: Dict[str, Any]):
    """Topic and items text for an edit: the submitted ones (or the stored ones for what was not submitted), with the
    identity headers forced to the stored uid / rev / slug, so an editor can never change them."""
    meta = b["meta"]
    slug, uid, rev = meta["slug"], meta["uid"], meta.get("rev", 0)
    topic = fields.get("topic")
    topic = b["topic"] if topic is None else parse.normalize(str(topic))[0]
    lines = topic.split("\n")
    first = parse.parse_header(lines[0]) if lines else None
    if first:
        lines[0] = parse.make_header(slug, uid, rev)
    else:                                                    # a draft that lost its header line: restore it
        lines.insert(0, parse.make_header(slug, uid, rev))
    topic = "\n".join(lines)
    items = fields.get("items")
    if items is None:
        items_d = json.loads(json.dumps(b["items"]))
    elif isinstance(items, str):
        try:
            items_d = json.loads(parse.normalize(items)[0])
        except ValueError as e:
            raise ValueError("items.json is not valid JSON: %s" % e)
    elif isinstance(items, dict):
        items_d = json.loads(json.dumps(items))
    else:
        raise ValueError("items must be JSON text or an object")
    if not isinstance(items_d, dict):
        raise ValueError("items.json must be a JSON object")
    items_d.update({"_bundle": slug, "uid": uid, "rev": rev, "dialect": spec.DIALECT})
    return topic, json.dumps(items_d, ensure_ascii=False, indent=1) + "\n"


# ---------------------------------------------------------------- list / get
def list_items(filters: Optional[Dict[str, str]] = None) -> List[Dict[str, Any]]:
    rows = []
    for m in list(_store().scan()) + list(_pstore().scan()) + list(_gstore().scan()):
        leg = m.get("legacy") or {}
        c = m.get("counts") or {}
        rows.append({
            "id": m["uid"], "uid": m["uid"], "slug": m.get("slug"), "title": m.get("title") or m.get("slug"),
            "system": m.get("system") or "", "subtopic": m.get("subtopic") or "", "rev": m.get("rev", 0),
            "cards": c.get("cards", 0), "mcqs": c.get("mcqs", 0), "pearls": c.get("pearls", 0),
            "updated_at": m.get("updated_at") or "", "legacy_id": leg.get("id") or "",
            "seed": bool(m.get("seed")),
            "kind": m.get("kind") or "theory", "order": m.get("order") if isinstance(m.get("order"), int) else 0,
        })
    rows.sort(key=lambda r: ({"theory": 0, "practical": 1}.get(r["kind"], 2), r["order"] if r["kind"] == "practical" else 0, r["system"], r["subtopic"], str(r["title"]).lower()))
    f = filters or {}
    if f.get("system"):
        rows = [r for r in rows if r["system"] == f["system"]]
    if f.get("kind"):
        rows = [r for r in rows if r["kind"] == f["kind"]]
    return rows


def get_item(uid: str) -> Dict[str, Any]:
    b = _load(uid)
    meta = b["meta"]
    store = _store_for(uid)
    hist = store.history(uid)[-HISTORY_SHOWN:]
    return {
        "id": uid, "uid": uid, "meta": meta, "topic": b["topic"], "items": canonical_items(b["items"]),
        "history": list(reversed(hist)), "projection": _dry_plan(uid),
    }


# ---------------------------------------------------------------- edit
def update_item(uid: str, fields: Dict[str, Any]) -> Dict[str, Any]:
    """fields: {rev (required, int), topic?, items?, allow_churn?}. Raises ValueError (-> HTTP 400) with the
    rejection report when the edit does not validate; nothing is written then."""
    b = _load(uid)
    meta = b["meta"]
    if "rev" not in fields:
        raise ValueError("rev is required: send the rev this edit was loaded at")
    try:
        rev_in = int(fields["rev"])
    except (TypeError, ValueError):
        raise ValueError("rev must be an integer")
    if rev_in != meta.get("rev", 0):
        raise ValueError("stale edit: this note is now at rev %s (you loaded rev %s). Reload it and redo the change."
                         % (meta.get("rev", 0), rev_in))
    if fields.get("topic") is None and fields.get("items") is None:
        raise ValueError("nothing to save: send topic and/or items")
    topic_text, items_text = _texts(b, fields)
    out = ingest.ingest_texts(meta["slug"], topic_text, items_text, _store_for(uid), _targets(),
                              allow_churn=bool(fields.get("allow_churn")))
    if not out.ok:
        raise ValueError(ingest.reject_report(meta["slug"], out.report, [out.message] if out.message and not out.report else None)
                         .replace("Paste this whole message into the chat that wrote the files, ask for a corrected pair, and drop both files again.",
                                  "Fix the text and save again."))
    base = Path(_store_for(uid).root) / uid
    paths = [_rel_repo(base / n) for n in ("topic.md", "items.json", "meta.json", "history.jsonl")] if out.action not in ("noop",) else []
    paths += [_rel_repo(p) for p in out.written]
    audit("bundles", uid, "update", {k: 1 for k in fields if k in ("topic", "items")}, note="%s rev %s" % (out.action, out.rev))
    warns = [i.as_dict() for i in (out.report.warnings if out.report else [])][:40]
    return {"id": uid, "updated": out.action != "noop", "action": out.action, "rev": out.rev,
            "affected_paths": sorted(set(paths)), "plan": _plan_summary(out.plan), "warnings": warns, "message": out.message}


def delete_item(uid: str) -> Dict[str, Any]:
    raise ValueError("bundles cannot be deleted from the console (retire a note by hand in the repo, see docs/NOTE_BUNDLE_SPEC.md)")


# ---------------------------------------------------------------- extra operations (routes live in dashboard/app.py)
def preview(uid: str, fields: Dict[str, Any]) -> Dict[str, Any]:
    """Validate a draft (nothing is stored) and render it with the portal's template."""
    b = _load(uid)
    topic_text, items_text = _texts(b, fields)
    rep = _validate.validate_bundle(topic_text, items_text, mode=ingest.validation_mode(topic_text, _store_for(uid)), store=_store_for(uid),
                                    allow_churn=bool(fields.get("allow_churn")) or None)
    html = None
    render_error = None
    if rep.topic is not None:
        try:
            html = render.render_page(rep.topic, rep.items, allow_raw=bool(b["meta"].get("seed") or b["meta"].get("raw_ok")))
        except (parse.RenderError, ValueError) as e:
            render_error = str(e)
    return {"id": uid, "ok": rep.ok, "html": html, "render_error": render_error, "report": rep.as_dict(),
            "text": rep.render(), "stats": rep.stats}


def export_pair(uid: str) -> Dict[str, Any]:
    """The two files as they would be dropped for an edit (headers filled with the current uid / rev)."""
    b = _load(uid)
    meta = b["meta"]
    return {"id": uid, "slug": meta["slug"], "rev": meta.get("rev", 0),
            "files": [{"name": "%s.topic.md" % meta["slug"], "text": b["topic"]},
                      {"name": "%s.items.json" % meta["slug"], "text": canonical_items(b["items"])}]}


def project_now(uid: str, dry_run: bool = True, allow_churn: bool = False) -> Dict[str, Any]:
    """Re-run the projection of a stored bundle (crash recovery / after a store file was changed by hand)."""
    _load(uid)
    plans, written = project.project_bundles(_store_for(uid), [uid], _targets(), dry_run=bool(dry_run),
                                             allow_churn=bool(allow_churn), persist_ids=True)
    base = Path(_store_for(uid).root) / uid
    paths = [] if dry_run else [_rel_repo(base / "items.json"), _rel_repo(base / "meta.json"), _rel_repo(base / "history.jsonl")] + [_rel_repo(p) for p in written]
    if not dry_run:
        audit("bundles", uid, "project", None, note="%d store files" % len(written))
    return {"id": uid, "dry_run": bool(dry_run), "plan": _plan_summary(plans[0]), "written": [_rel_repo(p) for p in written],
            "affected_paths": sorted(set(paths)) if written else []}


# ---------------------------------------------------------------- owned-item guards (used by the store editors)
BUNDLE_OWNED_MSG = ("This item belongs to note bundle %s. Edit it in Console → Bundles (items editor); "
                    "a direct edit would be overwritten by the next projection.")


def owner_of(item: Optional[Dict[str, Any]]) -> Optional[str]:
    """Bundle uid that owns a flashcard / MCQ / pearl row, else None."""
    if not isinstance(item, dict):
        return None
    return item.get("bundle_uid") or (item.get("data") or {}).get("bundle_uid") or None


def refuse_if_owned(item: Optional[Dict[str, Any]]) -> None:
    uid = owner_of(item)
    if uid:
        raise ValueError(BUNDLE_OWNED_MSG % uid)


def bundle_for_rel(rel: str) -> Optional[str]:
    """uid of the bundle that replaced the file note with this `rel` (its own legacy.rel or an alias), else None."""
    if not rel:
        return None
    try:
        for m in _store().scan():
            leg = m.get("legacy") or {}
            if leg.get("rel") == rel or any(isinstance(a, dict) and a.get("rel") == rel for a in leg.get("aliases") or []):
                return m["uid"]
    except OSError:
        return None
    return None


SPEC = ModuleSpec(
    name="Bundles",
    kind="bundles",
    id_field="uid",
    list_fn=list_items,
    get_fn=get_item,
    update_fn=update_item,
    delete_fn=delete_item,
    list_columns=[
        {"key": "title", "label": "Title"}, {"key": "kind", "label": "Kind"}, {"key": "system", "label": "System / tile"}, {"key": "rev", "label": "Rev"},
    ],
    drawer_fields=[],
    has_visibility_flag=False,
)
