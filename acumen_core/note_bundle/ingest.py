"""Drop-folder ingest of note bundles (no LLM, no network, no git): the logic `ingest_watcher.py` calls.

A bundle is dropped as TWO files, `<slug>.topic.md` + `<slug>.items.json` (any folder under DROP_FOLDER). Pairing is by
the slug in the first-line header (file names are only a fallback when a header cannot be read).

    scan -> pair -> (stable: the watcher's job) -> validate (ingest mode) -> decide -> write bundle -> project items

Decisions (`decide`):
    new         header uid "-"            -> new uid, rev 0
    update      uid + rev match the store -> rev + 1 (topic and/or items changed)
    items-only  only items.json dropped, uid + rev match -> stored topic is re-used (items re-validated)
    topic-only  only topic.md dropped, uid + rev match   -> stored items are re-used (re-validated against the new topic)
    noop        both files identical to the stored bundle (after header normalisation)
    reject      any E-code: nothing is written; `<slug>.reject.txt` next to the dropped file lists the codes
    wait        a lone file without a usable uid/rev: waits INGEST_PAIR_WAIT seconds for its partner, then reports once

All-or-nothing: the whole pair is validated and the projection is planned in memory before any file is written. The
bundle is written first (atomic folder swap), then the stores; a crash in between leaves a complete bundle and a
ledger entry whose `project` step is not ok, so the next run re-projects (idempotent).
"""

import json
import os
import re
import shutil
from datetime import date, datetime

from . import parse, project, spec, validate
from .store import Store, canonical_items, sha256_text

TOPIC_SUFFIX = ".topic.md"
ITEMS_SUFFIX = ".items.json"
STEPS = ("validate", "write", "project")


def is_bundle_file(name):
    n = name.lower()
    return n.endswith(TOPIC_SUFFIX) or n.endswith(ITEMS_SUFFIX)


def _read_text(path):
    with open(path, "rb") as f:
        raw = f.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        text = raw.decode("utf-8", errors="replace")
    return parse.normalize(text)[0]


def _file_sha(path):
    import hashlib
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def _header_of(path, kind):
    """-> dict(slug, uid, rev) from the file's own header, or None."""
    try:
        text = _read_text(path)
    except OSError:
        return None
    if kind == "topic":
        return parse.parse_header(text.split("\n", 1)[0])
    try:
        d = json.loads(text)
    except ValueError:
        return None
    if not isinstance(d, dict) or not isinstance(d.get("_bundle"), str):
        return None
    return {"slug": d["_bundle"], "uid": d.get("uid") or None, "rev": d.get("rev") if isinstance(d.get("rev"), int) else 0}


def scan(drop_folder):
    """{pair key: {"slug","topic": path|None,"items": path|None,"dupes": [paths]}} for every bundle file under the folder.
    Key = header slug (file-name stem when the header is unreadable)."""
    pairs = {}
    if not drop_folder or not os.path.isdir(drop_folder):
        return pairs
    for root, dirs, files in os.walk(drop_folder):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for fn in sorted(files):
            if not is_bundle_file(fn) or fn.startswith(("~$", ".")):
                continue
            p = os.path.join(root, fn)
            kind = "topic" if fn.lower().endswith(TOPIC_SUFFIX) else "items"
            stem = fn[: -len(TOPIC_SUFFIX)] if kind == "topic" else fn[: -len(ITEMS_SUFFIX)]
            h = _header_of(p, kind)
            key = h["slug"] if h else stem
            ent = pairs.setdefault(key, {"slug": key, "topic": None, "items": None, "dupes": []})
            if ent[kind] is None:
                ent[kind] = p
            else:
                ent["dupes"].append(p)
    return pairs


def store_for_ent(ent, theory_store, practical_store, guideline_store=None):
    """Which store a dropped pair belongs to: the topic's frontmatter `kind` (practical / guideline -> that store, else
    theory); an items-only drop is routed by the uid in its header (whichever store holds it). Never raises."""
    by_kind = {"practical": practical_store, "guideline": guideline_store}
    tp = ent.get("topic")
    if tp:
        try:
            kind = parse.parse_topic(_read_text(tp), "topic.md").fm.get("kind")
            return (by_kind.get(kind) if isinstance(kind, str) else None) or theory_store
        except OSError:
            pass
    ip = ent.get("items")
    if ip:
        h = _header_of(ip, "items")
        if h and h["uid"]:
            for st in by_kind.values():
                if st is not None and st.exists(h["uid"]):
                    return st
    return theory_store


def pair_signature(ent):
    """Stability signature of a pair (sizes + mtimes of its files)."""
    sig = []
    for k in ("topic", "items"):
        p = ent.get(k)
        if p and os.path.exists(p):
            st = os.stat(p)
            sig.append((p, st.st_size, st.st_mtime_ns))
    return tuple(sig)


# --------------------------------------------------------------------------- reports
def reject_report(slug, rep=None, lines=None):
    out = ["Bundle %r was NOT ingested. Nothing was written to the store." % slug, ""]
    if rep is not None:
        for i in rep.errors:
            out.append("  %s  %s%s" % (i.code, i.msg, (" (%s line %s)" % (i.file, i.line)) if i.file else ""))
        w = [i for i in rep.warnings]
        if w:
            out += ["", "Warnings:"] + ["  %s  %s" % (i.code, i.msg) for i in w[:20]]
    for ln in lines or []:
        out.append("  " + ln)
    out += ["", "Paste this whole message into the chat that wrote the files, ask for a corrected pair, and drop both files again."]
    return "\n".join(out) + "\n"


def write_reject(ent, text, quarantine_dir=None):
    """`<slug>.reject.txt` next to the dropped topic (or items) file, plus a copy of the files in quarantine."""
    anchor = ent.get("topic") or ent.get("items")
    path = os.path.join(os.path.dirname(anchor), ent["slug"] + ".reject.txt")
    try:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        path = None
    if quarantine_dir:
        try:
            os.makedirs(quarantine_dir, exist_ok=True)
            for k in ("topic", "items"):
                if ent.get(k) and os.path.exists(ent[k]):
                    shutil.copy2(ent[k], os.path.join(quarantine_dir, os.path.basename(ent[k])))
            with open(os.path.join(quarantine_dir, ent["slug"] + ".reject.txt"), "w", encoding="utf-8") as f:
                f.write(text)
        except OSError:
            pass
    return path


def clear_reject(ent):
    anchor = ent.get("topic") or ent.get("items")
    p = os.path.join(os.path.dirname(anchor), ent["slug"] + ".reject.txt")
    if os.path.isfile(p):
        try:
            os.remove(p)
        except OSError:
            pass


# --------------------------------------------------------------------------- core
class Outcome:
    def __init__(self, action, slug, uid=None, rev=None, report=None, plan=None, message="", written=()):
        self.action, self.slug, self.uid, self.rev = action, slug, uid, rev
        self.report, self.plan, self.message, self.written = report, plan, message, list(written)

    @property
    def ok(self):
        return self.action in ("new", "update", "items-only", "topic-only", "noop", "reproject")

    def __repr__(self):
        return "Outcome(%s %s uid=%s rev=%s %s)" % (self.action, self.slug, self.uid, self.rev, self.message)


def _stored_texts(stored):
    """Header-normalised stored files, as they were written."""
    return stored["topic"], canonical_items(stored["items"])


def _with_headers(topic_text, items_dict, slug, uid, rev):
    lines = topic_text.split("\n")
    lines[0] = parse.make_header(slug, uid, rev)
    items = dict(items_dict)
    items["uid"], items["rev"] = uid, rev
    items["_bundle"], items["dialect"] = slug, spec.DIALECT
    return "\n".join(lines), items


def _meta_for(rep, slug, uid, rev, stored_meta, today=None):
    fm = rep.topic.fm
    meta = dict(stored_meta or {})
    meta.update({"uid": uid, "slug": slug, "rev": rev, "title": fm.get("title") or slug,
                 "system": fm.get("system"), "subtopic": fm.get("subtopic")})
    if fm.get("kind") == "practical":
        meta.update({"kind": "practical", "order": fm.get("order")})
    if fm.get("kind") == "guideline":
        meta.update({"kind": "guideline", "source_file": fm.get("source_file"), "year": fm.get("year"), "doi": fm.get("doi") or ""})
    if not stored_meta:
        meta.update({"template": {"practical": "p1", "guideline": "g1"}.get(fm.get("kind"), "v2"), "shape": "html", "legacy": None,
                     "date_added": (today or date.today()).isoformat()})
    return meta


def ingest_pair(ent, store, targets, dry_run=False, allow_churn=False, config=None, now=None):
    """Validate, decide, write and project one pair. Never raises for bad input (returns a `reject` Outcome)."""
    slug = ent["slug"]
    tp, ip = ent.get("topic"), ent.get("items")
    th = _header_of(tp, "topic") if tp else None
    ih = _header_of(ip, "items") if ip else None
    if ent.get("dupes"):
        return Outcome("reject", slug, message="duplicate files for this slug: %s" % ", ".join(os.path.basename(d) for d in ent["dupes"]),
                       report=None, plan=None)
    stored = None
    hdr = th or ih
    if hdr and hdr["uid"]:
        stored = store.load(hdr["uid"])
    # lone file: only allowed as an items-only / topic-only update of a known note at the matching rev
    if not (tp and ip):
        lone_kind = "topic" if tp else "items"
        if stored is None or hdr["rev"] != stored["meta"].get("rev") or stored["meta"].get("slug") != slug:
            return Outcome("wait", slug, message="only %s.%s dropped; waiting for its partner" % (slug, "topic.md" if tp else "items.json"))
        if lone_kind == "items":
            topic_text, items_text = stored["topic"], _read_text(ip)
        else:
            topic_text, items_text = _read_text(tp), canonical_items(stored["items"])
        kind_hint = "items-only" if lone_kind == "items" else "topic-only"
    else:
        topic_text, items_text = _read_text(tp), _read_text(ip)
        kind_hint = None
    return ingest_texts(slug, topic_text, items_text, store, targets, kind_hint=kind_hint, dry_run=dry_run,
                        allow_churn=allow_churn, config=config)


def validation_mode(topic_text, store):
    """"migrate" for an edit of a bundle that was migrated from an old note (`meta.seed`): its legacy items were
    never held to the item-quality rules, so those findings stay warnings; everything else is "ingest" (strict)."""
    h = parse.parse_header(topic_text.split("\n", 1)[0])
    if h and h["uid"]:
        stored = store.load(h["uid"])
        if stored and stored["meta"].get("seed"):
            return "migrate"
    return "ingest"


def ingest_texts(slug, topic_text, items_text, store, targets, kind_hint=None, dry_run=False, allow_churn=False, config=None):
    """The file-free core of `ingest_pair` (the console calls it with the texts it edited): normalised texts in,
    Outcome out; the same validation, decision, write and projection."""
    # an identical re-drop of a note that is already in the store (header uid "-"): nothing to do except making sure
    # the projection is complete (crash recovery); never an E-SLUG error
    h0 = parse.parse_header(topic_text.split("\n", 1)[0])
    if h0 and h0["uid"] is None and store.find_by_slug(h0["slug"]):
        uid0 = store.find_by_slug(h0["slug"])
        st0 = store.load(uid0)
        try:
            same = st0 and _same_ignoring_ids(topic_text, json.loads(items_text), st0)
        except ValueError:
            same = False
        if same:
            return _noop(slug, uid0, st0, store, targets, dry_run)

    rep = validate.validate_bundle(topic_text, items_text, mode=validation_mode(topic_text, store), store=store, config=config,
                                   allow_churn=allow_churn or None)
    if not rep.ok:
        return Outcome("reject", slug, report=rep, message="; ".join(rep.codes()))
    hdr = rep.topic.header
    uid_in, rev_in = hdr["uid"], hdr["rev"]
    stored = store.load(uid_in) if uid_in else None

    items_dict = json.loads(items_text)
    if uid_in is None:
        action, uid, rev = "new", store.new_uid(), 0
    else:
        uid = uid_in
        new_topic, new_items = _with_headers(rep.topic_text, items_dict, slug, uid, rev_in)
        same_topic = new_topic == stored["topic"]
        same_items = canonical_items(new_items) == canonical_items(stored["items"])
        if same_topic and same_items:
            return _noop(slug, uid, stored, store, targets, dry_run, rep)
        action = kind_hint or ("items-only" if same_topic else "topic-only" if same_items else "update")
        rev = rev_in + 1

    topic_out, items_out = _with_headers(rep.topic_text, items_dict, slug, uid, rev)
    meta = _meta_for(rep, slug, uid, rev, stored["meta"] if stored else None)
    # plan the projection in memory (assigns ids) before anything is written
    st = project.State(targets)
    plan = project.plan_bundle(st, meta, items_out, allow_churn=bool(allow_churn))
    if plan.refused:
        return Outcome("reject", slug, report=rep, message=plan.refused, plan=plan)
    if dry_run:
        return Outcome(action, slug, uid=uid, rev=rev, report=rep, plan=plan, message="dry run: nothing written")
    store.write(uid, meta, topic_out, plan.items, action if action != "new" else "create", "ingest")
    written = project.apply_state(st)
    return Outcome(action, slug, uid=uid, rev=rev, report=rep, plan=plan, written=written)


def _strip_ids(items):
    d = json.loads(json.dumps(items))
    for k in ("cards", "mcqs", "pearls"):
        for it in d.get(k) or []:
            it["id"] = None
    return d


def _same_ignoring_ids(topic_text, items_dict, stored):
    m = stored["meta"]
    t, i = _with_headers(topic_text, items_dict, m["slug"], m["uid"], m.get("rev", 0))
    return t == stored["topic"] and canonical_items(_strip_ids(i)) == canonical_items(_strip_ids(stored["items"]))


def _noop(slug, uid, stored, store, targets, dry_run, rep=None):
    """The bundle is already stored: make sure its projection is complete (crash recovery), else report no-op."""
    st = project.State(targets)
    plan = project.plan_bundle(st, stored["meta"], stored["items"])
    if plan.refused or not plan.ops:
        return Outcome("noop", slug, uid=uid, rev=stored["meta"].get("rev"), report=rep, plan=plan,
                       message="identical to the stored bundle" + ("; " + plan.refused if plan.refused else ""))
    if dry_run:
        return Outcome("reproject", slug, uid=uid, rev=stored["meta"].get("rev"), report=rep, plan=plan, message="dry run: projection incomplete")
    written = project.apply_state(st)
    return Outcome("reproject", slug, uid=uid, rev=stored["meta"].get("rev"), report=rep, plan=plan, written=written,
                   message="stored bundle was identical; projection completed")


def reproject(uid, store, targets, allow_churn=False):
    """Re-run the projection of a stored bundle (crash recovery). Returns the Plan."""
    plans, written = project.project_bundles(store, [uid], targets, dry_run=False, allow_churn=allow_churn)
    return plans[0], written
