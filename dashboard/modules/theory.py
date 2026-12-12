"""Theory content module — notes in output_files/Theory MDs/ (what the portal shows).

Item id = path relative to Theory MDs/ (e.g. "Cardiology/Shock/Septic Shock.md").
Taxonomy matches revamped_webapp.load_theory_notes(): folder = {System}/{Subtopic}/,
theory_notes_meta.json can override title/system/subtopic; BOOKS/ is skipped.

The console can edit a note's markdown/title, move it to another system/subtopic,
delete it, see which notes have flashcards / MCQs generated from them, and kick
off generation (flashcard_engine.py / mcq_generator.py) for selected notes.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
import threading
import time
import uuid
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from acumen_core import config as _cfg

from . import ModuleSpec, ItemNotFound
from ..storage import REPO_ROOT, read_json, write_json_atomic, audit

THEORY_DIR = Path(os.getenv("THEORY_MDS_DIR") or _cfg.THEORY_MDS_DIR)
META_NAME = "theory_notes_meta.json"
BOOKS = getattr(_cfg, "THEORY_BOOKS_FOLDER", "BOOKS").upper()
FLASHCARDS_DIR = Path(_cfg.FLASHCARDS_DIR)
MCQ_DIR = Path(os.getenv("MCQ_DIR") or (Path(_cfg.OUTPUT_DIR) / "mcqs"))
_BAD = re.compile(r'[<>:"|?*\x00-\x1f]')


# ---------------------------------------------------------------- helpers
def _rel_repo(p: Path) -> str:
    try:
        return str(p.resolve().relative_to(REPO_ROOT)).replace("\\", "/")
    except ValueError:
        return str(p)


def _meta() -> Dict[str, Any]:
    m = read_json(THEORY_DIR / META_NAME, default={})
    return m if isinstance(m, dict) else {}


def _resolve(item_id: str) -> Path:
    base = THEORY_DIR.resolve()
    p = (base / item_id).resolve()
    if base not in p.parents or not p.is_file():
        raise ItemNotFound(f"theory/{item_id}")
    return p


def _title_of(text: str, fn: str, entry: Dict[str, Any]) -> str:
    if entry.get("title"):
        return entry["title"]
    body = text
    if body.startswith("<img") and "\n" in body:
        body = body.split("\n", 1)[1]
    m = re.search(r"^\s*#{1,6}\s+(.+?)\s*$", body, re.M)
    if m and m.group(1).strip():
        return m.group(1).strip()
    return os.path.splitext(fn)[0].replace("_", " ")


def _read(p: Path) -> str:
    with open(p, "r", encoding="utf-8", errors="replace") as f:
        return f.read()


def _coverage() -> Dict[str, Any]:
    """Direct links (cards/questions generated from a note) + subtopic-level totals."""
    fc_direct: Dict[str, int] = {}
    fc_sub: Dict[tuple, int] = {}
    if FLASHCARDS_DIR.is_dir():
        for p in FLASHCARDS_DIR.rglob("*.json"):
            d = read_json(p, default={}) or {}
            cards = d.get("cards") or []
            key = (d.get("system", ""), d.get("subtopic", ""))
            fc_sub[key] = fc_sub.get(key, 0) + len(cards)
            for c in cards:
                sf = c.get("source_file")
                if sf:
                    fc_direct[sf] = fc_direct.get(sf, 0) + 1
    mcq_direct: Dict[str, int] = {}
    mcq_sub: Dict[tuple, int] = {}
    if MCQ_DIR.is_dir():
        for p in MCQ_DIR.rglob("*.json"):
            d = read_json(p, default={}) or {}
            key = (d.get("system", ""), d.get("subtopic", ""))
            for q in d.get("questions") or []:
                mcq_sub[key] = mcq_sub.get(key, 0) + 1
                src = q.get("source") or {}
                if src.get("kind") == "theory" and src.get("ref"):
                    mcq_direct[src["ref"]] = mcq_direct.get(src["ref"], 0) + 1
    return {"fc": fc_direct, "fc_sub": fc_sub, "mcq": mcq_direct, "mcq_sub": mcq_sub}


_HTML_EXT = (".html", ".htm")


def _sibling_html(path: Path) -> Optional[Path]:
    """The interactive HTML that a generated .md sidecar belongs to (None for a plain note)."""
    for ext in _HTML_EXT:
        cand = path.with_suffix(ext)
        if cand.is_file():
            return cand
    return None


def _notes(with_md: bool = False) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    if not THEORY_DIR.is_dir():
        return out
    meta = _meta()
    cov = _coverage()
    brels = _bundle_rels()
    for root, dirs, fnames in os.walk(THEORY_DIR):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for fn in sorted(fnames):
            path = Path(root) / fn
            rel = path.relative_to(THEORY_DIR)
            rel_s = str(rel).replace("\\", "/")
            if rel_s == META_NAME or rel_s.upper().startswith(BOOKS + "/") or fn.startswith("."):
                continue
            if fn.lower().endswith(_HTML_EXT):
                continue                  # an interactive topic is listed once, through its .md sidecar
            entry = meta.get(rel_s) or {}
            parts = rel.parts
            system = entry.get("system") or (parts[0] if len(parts) > 1 else "General")
            # same taxonomy rule as the portal (revamped_webapp.load_theory_notes)
            subtopic = entry.get("subtopic") or (parts[1] if len(parts) > 1 else "General")
            text = _read(path)
            item = {
                "id": rel_s,
                "title": _title_of(text, fn, entry),
                "system": system, "specialty": system, "subtopic": subtopic,
                "words": len(text.split()),
                "updated": datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d"),
                "fmt": "html" if _sibling_html(path) else "md",
                "fc_count": cov["fc"].get(rel_s, 0),
                "mcq_count": cov["mcq"].get(rel_s, 0),
                "fc_subtopic": cov["fc_sub"].get((system, subtopic), 0),
                "mcq_subtopic": cov["mcq_sub"].get((system, subtopic), 0),
            }
            if with_md:
                item["md"] = text
            if rel_s in brels:
                item["bundle_uid"] = brels[rel_s]
            out.append(item)
    return out


# ---------------------------------------------------------------- bundles
def _bundle_rels() -> Dict[str, str]:
    """{legacy rel (own or alias): bundle uid} for every note bundle (empty when there are none)."""
    out: Dict[str, str] = {}
    try:
        from . import bundles as _b
        for m in _b._store().scan():
            leg = m.get("legacy") or {}
            if leg.get("rel"):
                out[leg["rel"]] = m["uid"]
            for a in leg.get("aliases") or []:
                if isinstance(a, dict) and a.get("rel"):
                    out.setdefault(a["rel"], m["uid"])
    except Exception:                                  # noqa: BLE001 - the Theory list must load without bundles
        return {}
    return out


def _refuse_bundled(item_id: str, what: str) -> None:
    uid = _bundle_rels().get(item_id)
    if uid:
        raise ValueError(f"{item_id} now lives in note bundle {uid}: {what} it in Console \u2192 Bundles. "
                         "The file note is retired and is not what the portal shows once bundles are on.")


# ---------------------------------------------------------------- CRUD
def list_items(filters: Optional[Dict[str, str]] = None) -> List[Dict[str, Any]]:
    f = filters or {}
    kw = (f.get("q") or "").lower().strip()
    rows = _notes()
    if f.get("system"):
        rows = [r for r in rows if r["system"] == f["system"]]
    if kw:
        rows = [r for r in rows if kw in (r["title"] + " " + r["id"] + " " + r["subtopic"]).lower()]
    return rows


def get_item(item_id: str) -> Dict[str, Any]:
    p = _resolve(item_id)
    rows = {r["id"]: r for r in _notes(with_md=True)}
    if item_id not in rows:
        raise ItemNotFound(f"theory/{item_id}")
    return rows[item_id]


def _safe(name: str) -> str:
    name = _BAD.sub("", str(name)).strip().strip(".")
    if not name or name in (".", "..") or "/" in name or "\\" in name:
        raise ValueError(f"invalid folder name: {name!r}")
    return name


def update_item(item_id: str, fields: Dict[str, Any]) -> Dict[str, Any]:
    _refuse_bundled(item_id, "edit")
    cur = get_item(item_id)
    path = _resolve(item_id)
    paths: List[str] = []
    changed = False
    meta = _meta()
    meta_dirty = False
    new_id = item_id

    sib = _sibling_html(path)
    if "md" in fields and isinstance(fields["md"], str) and fields["md"] != cur["md"]:
        if sib is not None:
            raise ValueError(f"{path.name} is generated from {sib.name}; edit the HTML and re-ingest "
                             "(python -m acumen_core.html_to_md --file ...), not the markdown")
        tmp = path.with_suffix(path.suffix + ".tmp")
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            f.write(fields["md"])
        os.replace(tmp, path)
        paths.append(_rel_repo(path))
        changed = True

    title = fields.get("title")
    if isinstance(title, str) and title.strip() and title.strip() != cur["title"]:
        meta.setdefault(item_id, {})["title"] = title.strip()
        meta_dirty = True

    sys_new = str(fields.get("system") or cur["system"]).strip()
    sub_new = str(fields.get("subtopic") or cur["subtopic"]).strip()
    if (sys_new, sub_new) != (cur["system"], cur["subtopic"]):
        dest_dir = THEORY_DIR / _safe(sys_new) / _safe(sub_new)
        dest = dest_dir / path.name
        if dest.exists():
            raise ValueError(f"a note named {path.name!r} already exists in {sys_new}/{sub_new}")
        dest_dir.mkdir(parents=True, exist_ok=True)
        old_path = path
        if sib is not None:
            if (dest_dir / sib.name).exists():
                raise ValueError(f"{sib.name!r} already exists in {sys_new}/{sub_new}")
            os.replace(sib, dest_dir / sib.name)
            paths += [_rel_repo(sib), _rel_repo(dest_dir / sib.name)]
        os.replace(path, dest)
        new_id = str(dest.relative_to(THEORY_DIR)).replace("\\", "/")
        entry = meta.pop(item_id, {})
        entry.update(system=sys_new, subtopic=sub_new)
        meta[new_id] = entry
        meta_dirty = True
        paths += [_rel_repo(old_path), _rel_repo(dest)]
        path = dest
        changed = True
        parent = old_path.parent
        while parent != THEORY_DIR and parent.is_dir() and not any(parent.iterdir()):
            parent.rmdir()
            parent = parent.parent

    if meta_dirty:
        write_json_atomic(THEORY_DIR / META_NAME, meta)
        paths.append(_rel_repo(THEORY_DIR / META_NAME))
        changed = True

    if changed:
        audit("theory", new_id, "update", fields={k: 1 for k in fields if k != "md"} | ({"md": 1} if "md" in fields else {}))
    return {"id": new_id, "updated": changed, "affected_paths": list(dict.fromkeys(paths))}


def delete_item(item_id: str) -> Dict[str, Any]:
    _refuse_bundled(item_id, "retire")
    path = _resolve(item_id)
    meta = _meta()
    sib = _sibling_html(path)
    path.unlink()
    paths = [_rel_repo(path)]
    if sib is not None:
        sib.unlink()
        paths.append(_rel_repo(sib))
    if meta.pop(item_id, None) is not None:
        write_json_atomic(THEORY_DIR / META_NAME, meta)
        paths.append(_rel_repo(THEORY_DIR / META_NAME))
    parent = path.parent
    while parent != THEORY_DIR and parent.is_dir() and not any(parent.iterdir()):
        parent.rmdir()
        parent = parent.parent
    audit("theory", item_id, "delete")
    return {"deleted": True, "affected_paths": paths}


def bulk_delete(ids: List[str]) -> Dict[str, Any]:
    for i in ids:
        _refuse_bundled(i, "retire")                   # refuse the whole request before anything is deleted
    n, paths = 0, []
    for i in ids:
        try:
            r = delete_item(i)
            n += 1
            paths += r["affected_paths"]
        except ItemNotFound:
            pass
    return {"deleted": n, "affected_paths": list(dict.fromkeys(paths))}


# ---------------------------------------------------------------- generation job
JOBS: Dict[str, Dict[str, Any]] = {}
_LOCK = threading.Lock()


def start_generate(ids: List[str], what: List[str], per_source: int = 8,
                   regenerate: bool = False, gemini: bool = False) -> Dict[str, Any]:
    what = [w for w in what if w in ("flashcards", "mcqs")]
    if not ids or not what:
        raise ValueError("ids and what (flashcards|mcqs) required")
    for i in ids:
        _resolve(i)  # 404 early
        _refuse_bundled(i, "regenerate")             # a bundle's cards / MCQs come from its items.json, not the engines
    with _LOCK:
        if any(j["status"] == "running" for j in JOBS.values()):
            raise RuntimeError("a generation job is already running")
        tasks = []
        for i in ids:
            for w in what:
                if w == "flashcards":
                    cmd = [sys.executable, "flashcard_engine.py", "--file", i]
                else:
                    cmd = [sys.executable, "mcq_generator.py", "--source", "theory", "--file", i,
                           "--per-source", str(int(per_source))]
                if regenerate:
                    cmd.append("--force")
                if gemini:
                    cmd.append("--gemini")
                tasks.append({"id": i, "what": w, "status": "pending", "log": "", "cmd": cmd})
        job = {"job_id": uuid.uuid4().hex[:12], "status": "running", "total": len(tasks), "done": 0,
               "tasks": tasks, "started_at": time.time(), "finished_at": 0}
        JOBS[job["job_id"]] = job

    def run():
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        for t in tasks:
            t["status"] = "running"
            try:
                r = subprocess.run(t["cmd"], cwd=str(REPO_ROOT), capture_output=True, text=True,
                                   encoding="utf-8", errors="replace", timeout=1800, env=env)
                t["log"] = ((r.stdout or "") + (r.stderr or ""))[-1500:]
                bad = r.returncode != 0 or "LLM error" in t["log"] or "[X]" in t["log"]
                t["status"] = "failed" if bad else "done"
            except Exception as e:  # noqa: BLE001
                t["log"] = str(e)
                t["status"] = "failed"
            job["done"] += 1
        job["status"] = "failed" if all(t["status"] == "failed" for t in tasks) else "done"
        job["finished_at"] = time.time()
        audit("theory", job["job_id"], "generate", note=f"{len(ids)} notes: {','.join(what)} -> {job['status']}")

    threading.Thread(target=run, daemon=True).start()
    return public_job(job)


def public_job(job: Dict[str, Any]) -> Dict[str, Any]:
    j = {k: v for k, v in job.items() if k != "tasks"}
    j["tasks"] = [{k: v for k, v in t.items() if k != "cmd"} for t in job["tasks"]]
    return j


def job_status(job_id: str) -> Dict[str, Any]:
    if job_id not in JOBS:
        raise ItemNotFound(job_id)
    return public_job(JOBS[job_id])


SPEC = ModuleSpec(
    name="Theory",
    kind="theory",
    id_field="id",
    list_fn=list_items,
    get_fn=get_item,
    update_fn=update_item,
    delete_fn=delete_item,
    bulk_delete_fn=bulk_delete,
    has_visibility_flag=False,
)
