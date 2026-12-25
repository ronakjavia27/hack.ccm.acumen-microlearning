"""
ingest_watcher.py - drop-folder pipeline for theory notes.

Drop a .md (or interactive .html) file into DROP_FOLDER (set in .env). The watcher waits until the file
is stable, then runs, one file at a time:

    1. place   copy into output_files/Theory MDs/ (overwrites an already-placed copy)
               An interactive .html topic (see .claude/skills/hackccm-html-topic) is
               validated (acumen_core.html_topic_check), converted locally to a .md
               sidecar (acumen_core.html_to_md), and both land together; every later
               step reads the .md, the portal shows the .html.
    2. classify  classify_theory.py  -> Theory MDs/{System}/{Subtopic}/
    3. flashcards  flashcard_engine.py --file <rel>   (two-tier cards, validated)
    4. pearls    theory_pearls.py                              -> pearls.json
    5. mcqs      mcq_generator.py                              (auto-published)
    6. link      acumen_core.linker (incremental)
    7. push      ONE batched git push (syncer.git_sync mode=data) after a quiet window

Every step is idempotent (hash ledgers in the underlying scripts + ingest_ledger.json),
so re-saving an unchanged file is a no-op and an edited file updates in place.
Failed files are copied to quarantine/{date}/errors/ and logged to the monthly
master_error_list; a later run retries only the failed steps.

Usage:
    python ingest_watcher.py                 # watch DROP_FOLDER (default command)
    python ingest_watcher.py once            # process what's there now, push, exit
    python ingest_watcher.py retry           # clear "blocked" flags (after fixing a key) and process again
    python ingest_watcher.py status          # provider/models, pending drops, failures, blocked files
    python ingest_watcher.py once --file notes.md   # one file (name or path in the drop folder)

    Note bundles (INGEST_MODE=bundle|both, default both): drop <slug>.topic.md + <slug>.items.json (the pair the
    hackccm-note-bundle chat skill writes). They are validated (acumen_core.note_bundle.validate, ingest mode),
    stored in note_bundles/<uid>/, and their cards/MCQs/pearls are projected into the existing stores. No LLM, no
    preflight, no linker (unless INGEST_LINK=1). A bad pair is rejected with <slug>.reject.txt next to it; nothing
    is written. --allow-churn accepts an update that drops many items.

    --dry-run        print the plan, run nothing
    --no-push        process but do not git push (also: INGEST_AUTO_PUSH=0)
    --llm openrouter|gemini   provider for EVERY step incl. classification (default: PIPELINE_LLM in .env)
    --no-preflight   skip the startup key check
    --force          re-run all steps even if unchanged
    --verbose        also print each step's full output (progress lines always show)
"""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from datetime import datetime

from acumen_core import config as cfg
from acumen_core import llm_profiles as lp
from acumen_core.errors import write_error
from acumen_core.tracking import load_json_safe, save_json_atomic

PROJECT_DIR = cfg.PROJECT_DIR
THEORY_DIR = cfg.THEORY_MDS_DIR
STEPS = ("place", "classify", "flashcards", "pearls", "mcqs")
PY = sys.executable
MAX_ATTEMPTS = 3   # failed attempts per file content before giving up (until edited / `retry`)
CHILD_ENV = None   # env for pipeline subprocesses (carries PIPELINE_LLM)
DRY_RUN = False   # set from --dry-run: no log file writes

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


# ---------------------------------------------------------------------------
# logging / ledger / lock
# ---------------------------------------------------------------------------

def log(msg, args=None, always=True):
    line = f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  {msg}"
    if always or (args and args.verbose):
        print(line, flush=True)
    if DRY_RUN:
        return
    try:
        with open(cfg.INGEST_LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass


def load_ledger():
    d = load_json_safe(cfg.INGEST_LEDGER_FILE, {})
    return d if isinstance(d, dict) else {}


def save_ledger(ledger):
    save_json_atomic(cfg.INGEST_LEDGER_FILE, ledger)


def _pid_alive(pid):
    """Windows-safe liveness check (os.kill(pid, 0) is not valid on Windows)."""
    if pid <= 0:
        return False
    from acumen_core.linker import _pid_alive as alive
    return alive(pid)


def acquire_lock():
    """Single watcher per repo. Returns True when this process owns the lock."""
    try:
        if os.path.exists(cfg.INGEST_LOCK_FILE):
            try:
                with open(cfg.INGEST_LOCK_FILE, "r", encoding="utf-8") as f:
                    holder = json.load(f)
                if _pid_alive(int(holder.get("pid") or 0)) and int(holder["pid"]) != os.getpid():
                    print(f"Another ingest run is active (PID {holder['pid']}). Exiting.")
                    return False
            except (OSError, ValueError, KeyError, json.JSONDecodeError):
                pass
        with open(cfg.INGEST_LOCK_FILE, "w", encoding="utf-8") as f:
            json.dump({"pid": os.getpid(), "start": time.time()}, f)
    except OSError:
        pass
    return True


def release_lock():
    try:
        os.remove(cfg.INGEST_LOCK_FILE)
    except OSError:
        pass


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


HTML_EXT = (".html", ".htm")


def is_html(name):
    return name.lower().endswith(HTML_EXT)


def md_name(name):
    """Pipeline key for a drop: the .md a note is stored/processed as (html -> its sidecar)."""
    return os.path.splitext(name)[0] + ".md" if is_html(name) else name


def is_candidate(name):
    n = name.lower()
    if not n.endswith((".md",) + HTML_EXT) or n.endswith(".topic.md"):    # *.topic.md belongs to the bundle path
        return False
    if name.startswith(("~$", ".", ".~lock")) or n.endswith((".tmp", ".crdownload")):
        return False
    return True


_warned_dupes = set()


def legacy_enabled():
    return cfg.INGEST_MODE in ("legacy", "both")


def bundles_enabled():
    return cfg.INGEST_MODE in ("bundle", "both")


def scan_drop_folder():
    """{abs path: (size, mtime)} for every candidate .md in DROP_FOLDER (recursive).
    Notes are keyed by file name, so a second file with the same name in another
    subfolder is ignored (with a one-time warning)."""
    found, names = {}, {}
    if not legacy_enabled():
        return found
    for root, dirs, files in os.walk(cfg.DROP_FOLDER):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for fn in sorted(files):
            if is_candidate(fn):
                p = os.path.join(root, fn)
                key = md_name(fn)
                if key in names:
                    if p not in _warned_dupes:
                        _warned_dupes.add(p)
                        log(f"[!] Duplicate file name ignored: {p} (already using {names[key]}). Rename it to ingest.")
                    continue
                names[key] = p
                try:
                    st = os.stat(p)
                    found[p] = (st.st_size, st.st_mtime)
                except OSError:
                    pass
    return found


def find_placed(name):
    """Existing classified copy of `name` under Theory MDs (BOOKS excluded) -> abs path or None."""
    best = None
    for root, dirs, files in os.walk(THEORY_DIR):
        dirs[:] = [d for d in dirs if d != cfg.THEORY_BOOKS_FOLDER and not d.startswith(".")]
        if root == THEORY_DIR:
            continue            # flat files are unclassified
        if name in files:
            p = os.path.join(root, name)
            if best is None or os.path.getmtime(p) > os.path.getmtime(best):
                best = p
    return best


def rel_theory(path):
    return os.path.relpath(path, THEORY_DIR).replace("\\", "/")


def run(cmd, args, label):
    """Run one pipeline script with live progress. Prints a start line, a heartbeat every
    INGEST_HEARTBEAT_SECONDS (elapsed + the script's last output line) and an OK/X line with
    the duration, so a long LLM step never looks stuck. Returns (ok, tail_of_output)."""
    log(f"    [..] {label}")
    log(f"    $ {' '.join(os.path.basename(c) if c == PY else c for c in cmd)}", args, always=False)
    t0 = time.time()
    try:
        p = subprocess.Popen(cmd, cwd=PROJECT_DIR, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             text=True, encoding="utf-8", errors="replace", env=CHILD_ENV)
    except OSError as e:
        return False, str(e)
    buf, last = [], [""]

    def pump():
        for line in p.stdout:
            buf.append(line)
            if line.strip():
                last[0] = line.strip()[:110]
    reader = threading.Thread(target=pump, daemon=True)
    reader.start()
    deadline = t0 + cfg.INGEST_STEP_TIMEOUT
    while True:
        try:
            p.wait(timeout=max(1, min(cfg.INGEST_HEARTBEAT_SECONDS, deadline - time.time())))
            break
        except subprocess.TimeoutExpired:
            if time.time() >= deadline:
                p.kill()
                reader.join(5)
                log(f"    [X] {label} timed out after {cfg.INGEST_STEP_TIMEOUT}s")
                return False, f"step timed out after {cfg.INGEST_STEP_TIMEOUT}s (stuck LLM call?)"
            log(f"    [..] {label} still running ({int(time.time() - t0)}s)" + (f" | {last[0]}" if last[0] else ""))
    reader.join(10)
    out = "".join(buf)
    secs = int(time.time() - t0)
    log(f"    [OK] {label} ({secs}s)" if p.returncode == 0 else f"    [X] {label} exit {p.returncode} ({secs}s)")
    if args.verbose:
        print(out)
    try:
        with open(cfg.INGEST_LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"--- {label} (exit {p.returncode}) ---\n{out[-4000:]}\n")
    except OSError:
        pass
    # Success = exit code only. Scripts print "[X] ..." for recovered problems (e.g. a 401 on the
    # primary Gemini key before the backup succeeds), so output text is never used to judge success.
    return p.returncode == 0, out[-500:]


# ---------------------------------------------------------------------------
# per-file pipeline
# ---------------------------------------------------------------------------

def note_failure(entry, step, msg):
    """Count a failed attempt; an auth/quota error blocks retries until the file is edited
    or `retry`/--force is used (so a bad key can never cause an endless retry loop)."""
    att = entry.setdefault("attempts", {})
    att[step] = att.get(step, 0) + 1
    entry["last_error"] = f"{step}: {msg}"[:500]
    if lp.is_hard_auth_error(msg):
        entry["blocked"] = f"{step}: API key/quota problem - fix .env, then run `python ingest_watcher.py retry`"
    elif att[step] >= MAX_ATTEMPTS:
        entry["blocked"] = f"{step}: failed {att[step]} times - check ingest.log, then run `python ingest_watcher.py retry`"


def is_blocked(entry):
    return bool(entry.get("blocked"))


def process_file(path, args, ledger):
    """Run every step for one dropped file. Returns True when all steps are ok."""
    name = os.path.basename(path)
    html = is_html(name)
    mdn = md_name(name)               # the .md every step after "place" works on
    digest = sha256_file(path)
    entry = ledger.get(name, {})
    changed = entry.get("sha256") != digest
    prior_rel = entry.get("rel")
    if changed:
        entry = {"sha256": digest, "steps": {}, "first_seen": entry.get("first_seen") or datetime.now().isoformat(timespec="seconds")}
    steps = entry.setdefault("steps", {})
    if not args.force and not changed and is_blocked(entry):
        log(f"[!] Skipping {name}: {entry['blocked']}")
        return False
    if not args.force and not changed and all(steps.get(s) == "ok" for s in STEPS):
        log(f"[~] Unchanged, skipping: {name}", args, always=False)
        return True
    force = args.force or (changed and bool(prior_rel))       # edited note -> regenerate derived content
    log(f"[>] {name}{'  (changed)' if changed and prior_rel else ''}")
    llm = ["--llm", args.llm]

    if args.dry_run:
        for s in STEPS:
            log(f"    [o] would run: {s}")
        return True

    def fail(step, msg):
        steps[step] = "failed"
        note_failure(entry, step, msg)
        entry["updated"] = datetime.now().isoformat(timespec="seconds")
        ledger[name] = entry
        save_ledger(ledger)
        write_error(name, f"ingest_{step}", msg[:500], action="log_only")
        log(f"    [X] {step} failed: {msg[:200]}")
        quarantine_dir = os.path.join(PROJECT_DIR, "quarantine", datetime.now().strftime("%Y-%m-%d"), "errors")
        try:
            os.makedirs(quarantine_dir, exist_ok=True)
            shutil.copy2(path, os.path.join(quarantine_dir, name))
        except OSError:
            pass
        return False

    # 1. place ------------------------------------------------------------
    if args.force or changed or steps.get("place") != "ok":
        log(f"    [..] place ({'validate + convert HTML' if html else 'copy'})")
        placed = find_placed(mdn)
        dest = placed or os.path.join(THEORY_DIR, mdn)
        try:
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            if html:
                from acumen_core.html_to_md import html_to_md
                from acumen_core.html_topic_check import check
                with open(path, "r", encoding="utf-8", errors="replace") as f:
                    src_html = f.read()
                errs, warns = check(src_html)
                for w in warns:
                    log(f"    [!] {name}: {w}")
                if errs:
                    entry["blocked"] = "place: HTML contract errors - edit the file (python scripts/validate_topic_html.py), then re-drop"
                    return fail("place", "HTML topic contract: " + "; ".join(errs))
                sidecar = html_to_md(src_html, name)
                if len(sidecar.split()) < 150 or "\n## " not in sidecar:
                    entry["blocked"] = "place: HTML produced an empty/thin .md sidecar - check headings and text content"
                    return fail("place", "HTML sidecar too thin (<150 words or no '##' sections)")
                tmp = dest + ".tmp"
                with open(tmp, "w", encoding="utf-8", newline="\n") as f:
                    f.write(sidecar)
                os.replace(tmp, dest)
            else:
                shutil.copy2(path, dest)
        except Exception as e:
            return fail("place", str(e))
        if html and placed:                    # already classified: refresh the HTML beside its sidecar
            try:
                shutil.copy2(path, os.path.splitext(placed)[0] + os.path.splitext(name)[1].lower())
            except OSError as e:
                return fail("place", str(e))
        steps["place"] = "ok"
        log("    [OK] place")
        if placed:
            steps["classify"] = "ok"          # already classified; content overwritten in place

    # 2. classify ---------------------------------------------------------
    placed = find_placed(mdn)
    if placed is None or steps.get("classify") != "ok":
        ok, tail = run([PY, "classify_theory.py", "--file", mdn, "--provider", args.llm], args, f"classify {mdn}")
        placed = find_placed(mdn)
        if not ok or placed is None:
            flat = os.path.join(THEORY_DIR, mdn)
            if placed is None and os.path.exists(flat):
                try:
                    os.remove(flat)            # never leave an unclassified note on the portal
                except OSError:
                    pass
            return fail("classify", tail or "note was not placed in a System/Subtopic folder")
        steps["classify"] = "ok"
    if html:                                   # the HTML always sits beside its classified sidecar
        target = os.path.splitext(placed)[0] + os.path.splitext(name)[1].lower()
        try:
            if not os.path.exists(target) or sha256_file(target) != digest:
                shutil.copy2(path, target)
        except OSError as e:
            return fail("classify", f"could not place HTML beside its sidecar: {e}")
    rel = rel_theory(placed)
    entry["rel"] = rel

    # 3-5. derived content ------------------------------------------------
    # Three independent engines (own script, model and output validation); they write different
    # stores, so they run concurrently. A failure only retries that engine.
    plan = [
        ("flashcards", [PY, "flashcard_engine.py", "--file", rel, "--llm", args.llm]
         + (["--force"] if force else [])),
        ("pearls", [PY, "theory_pearls.py", "--file", rel, "--llm", args.llm]
         + (["--force"] if force else [])),
        ("mcqs", [PY, "mcq_generator.py", "--source", "theory", "--file", rel, "--llm", args.llm,
                  "--per-source", str(cfg.MCQ_PER_NOTE)]
         + (["--force"] if force else [])),
    ]
    todo = [(st, cmd) for st, cmd in plan if not (steps.get(st) == "ok" and not force)]
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=max(1, min(3, len(todo)))) as ex:
        results = list(ex.map(lambda sc: (sc[0],) + run(sc[1], args, f"{sc[0]} {rel}"), todo))
    all_ok = True
    for step, ok, tail in results:
        if ok:
            steps[step] = "ok"
        else:
            steps[step] = "failed"
            note_failure(entry, step, tail)
            write_error(name, f"ingest_{step}", tail[:500], action="log_only")
            log(f"    [X] {step} failed (will retry next run): {tail[-160:]!r}")
            all_ok = False

    entry["updated"] = datetime.now().isoformat(timespec="seconds")
    if all_ok:
        for k in ("last_error", "blocked", "attempts"):
            entry.pop(k, None)
    ledger[name] = entry
    save_ledger(ledger)
    if all_ok:
        log(f"[OK] {name} -> {rel}")
    return all_ok


def link_catalog(args):
    log("LINKING...  (cross-linking the whole catalog; this can take a few minutes)")
    ok, tail = run([PY, "-m", "acumen_core.linker", "--llm", args.llm, "--no-prompt"], args, "LINKING")
    if not ok:
        log(f"    [!] LINKING did not complete: {tail[-120:]!r}")


# ---------------------------------------------------------------------------
# note bundles (<slug>.topic.md + <slug>.items.json) - logic in acumen_core.note_bundle.ingest
# ---------------------------------------------------------------------------

def _bundle_ing():
    from acumen_core.note_bundle import ingest as ing
    return ing


def _bundle_store():
    from acumen_core.note_bundle.store import Store
    return Store(cfg.NOTE_BUNDLES_DIR)


def _practical_store():
    from acumen_core.note_bundle.store import Store
    return Store(cfg.PRACTICAL_BUNDLES_DIR, kind="practical")


def _guideline_store():
    from acumen_core.note_bundle.store import Store
    return Store(cfg.GUIDELINE_BUNDLES_DIR, kind="guideline")


def _store_for_ent(ent):
    """Theory pairs go to NOTE_BUNDLES_DIR; `kind: "practical"` goes to PRACTICAL_BUNDLES_DIR, `kind: "guideline"` to GUIDELINE_BUNDLES_DIR."""
    return _bundle_ing().store_for_ent(ent, _bundle_store(), _practical_store(), _guideline_store())


def _bundle_targets():
    from acumen_core.note_bundle import project
    return project.real_targets()


def bundle_files(ent):
    return [ent[k] for k in ("topic", "items") if ent.get(k)] + list(ent.get("dupes") or [])


def bundle_shas(ent):
    return {k: sha256_file(ent[k]) for k in ("topic", "items") if ent.get(k)}


def bundle_done(entry):
    return all(entry.get("steps", {}).get(s) == "ok" for s in ("validate", "write", "project"))


def pending_bundles(ledger, force=False):
    """Bundle pairs that need work: new/changed content, or an unfinished (not rejected, not blocked) earlier run."""
    if not bundles_enabled():
        return []
    out = []
    for slug, ent in sorted(_bundle_ing().scan(cfg.DROP_FOLDER).items()):
        e = ledger.get("bundle:" + slug, {})
        changed = e.get("files") != bundle_shas(ent)
        if force or changed or (not bundle_done(e) and not is_blocked(e) and not e.get("rejected")):
            out.append(ent)
    return out


def process_bundle(ent, args, ledger):
    """One pair through validate -> write -> project. Returns "ok", "failed", "wait" or "skip"."""
    ing = _bundle_ing()
    slug = ent["slug"]
    key = "bundle:" + slug
    shas = bundle_shas(ent)
    entry = ledger.get(key, {})
    changed = entry.get("files") != shas
    if changed:
        entry = {"files": shas, "steps": {}, "first_seen": entry.get("first_seen") or datetime.now().isoformat(timespec="seconds")}
        if ledger.get(key, {}).get("published") and ledger[key].get("files") == shas:
            entry["published"] = ledger[key]["published"]
    if not args.force and not changed:
        if entry.get("rejected"):
            return "skip"
        if is_blocked(entry):
            log(f"[!] Skipping {slug}: {entry['blocked']}")
            return "skip"
        if bundle_done(entry):
            return "skip"
    log(f"[>] bundle {slug}")
    allow = 1.0 if getattr(args, "allow_churn", False) else None
    try:
        out = ing.ingest_pair(ent, _store_for_ent(ent), _bundle_targets(), dry_run=args.dry_run, allow_churn=allow)
    except Exception as e:                     # bundle may be written but not projected: the next run completes it
        entry.setdefault("steps", {})["project"] = "failed"
        note_failure(entry, "project", str(e))
        entry["updated"] = datetime.now().isoformat(timespec="seconds")
        ledger[key] = entry
        save_ledger(ledger)
        write_error(slug, "ingest_bundle", str(e)[:500], action="log_only")
        log(f"    [X] bundle {slug}: unexpected error: {e}")
        return "failed"
    if out.action == "wait":
        now = time.time()
        entry["waiting_since"] = entry.get("waiting_since") or now
        if now - entry["waiting_since"] >= cfg.INGEST_PAIR_WAIT and not entry.get("wait_logged"):
            entry["wait_logged"] = True
            log(f"[!] {slug}: {out.message} (more than {cfg.INGEST_PAIR_WAIT}s). Drop the missing file, or the exported pair for an update.")
        ledger[key] = entry
        if not args.dry_run:
            save_ledger(ledger)
        return "wait"
    if out.action == "reject":
        text = ing.reject_report(slug, out.report, [out.message] if not out.report else None)
        qdir = os.path.join(PROJECT_DIR, "quarantine", datetime.now().strftime("%Y-%m-%d"), "errors")
        if not args.dry_run:
            rp = ing.write_reject(ent, text, qdir)
            entry["steps"] = {"validate": "failed"}
            entry["rejected"] = True
            entry["last_error"] = out.message[:500]
            entry["updated"] = datetime.now().isoformat(timespec="seconds")
            ledger[key] = entry
            save_ledger(ledger)
            write_error(slug, "ingest_bundle", ("rejected: " + out.message)[:500], action="log_only")
        log(f"    [X] bundle {slug} rejected: {out.message[:200]}")
        log(f"        see {slug}.reject.txt next to the dropped file; paste it into the chat and drop the corrected pair")
        return "failed"
    if args.dry_run:
        c = out.plan.counts() if out.plan else {}
        log(f"    [o] would {out.action} {slug} -> {c}")
        return "ok"
    entry["steps"] = {"validate": "ok", "write": "ok", "project": "ok"}
    entry.update({"uid": out.uid, "rev": out.rev, "action": out.action, "updated": datetime.now().isoformat(timespec="seconds")})
    for k in ("last_error", "blocked", "attempts", "rejected", "waiting_since", "wait_logged", "retry_after"):
        entry.pop(k, None)
    ledger[key] = entry
    save_ledger(ledger)
    ing.clear_reject(ent)
    c = out.plan.counts() if out.plan else {}
    held = len(out.plan.conflicts) if out.plan else 0
    log(f"[OK] bundle {slug} -> {out.uid} rev {out.rev} ({out.action}) {c}" + (f"  [!] {held} item(s) held: edited in the console, see the plan" if held else ""))
    if out.message and out.action in ("noop", "reproject"):
        log(f"    {out.message}", args, always=False)
    return "ok"


def process_bundle_batch(ents, args, ledger):
    done, failed, waiting = [], [], []
    for ent in ents:
        try:
            r = process_bundle(ent, args, ledger)
        except Exception as e:
            log(f"[X] bundle {ent['slug']}: unexpected error: {e}")
            write_error(ent["slug"], "ingest_bundle", str(e), action="log_only")
            r = "failed"
        (done if r == "ok" else failed if r == "failed" else waiting if r == "wait" else []).append(ent)
    if done and cfg.INGEST_LINK and not args.dry_run:
        link_catalog(args)
    return done, failed, waiting


def _bundle_delete_blocker(ent, entry):
    """Why the dropped pair must NOT be deleted yet (None = safe: stored, committed, pushed, files unchanged)."""
    if not bundle_done(entry) or is_blocked(entry) or entry.get("rejected"):
        return "not fully ingested"
    if entry.get("files") != bundle_shas(ent):
        return "files changed since they were ingested"
    uid = entry.get("uid")
    root = _store_for_ent(ent).root
    if not uid or not os.path.isdir(os.path.join(root, uid)):
        return "bundle folder not found"
    rel = os.path.relpath(os.path.join(root, uid), PROJECT_DIR).replace("\\", "/")
    if git("ls-files", "--error-unmatch", "--", rel + "/meta.json").returncode != 0:
        return f"{rel} is not tracked by git"
    if git("diff", "--quiet", "HEAD", "--", rel).returncode != 0:
        return f"{rel} has uncommitted changes"
    if unpushed_count() != 0:
        return "commits not pushed yet"
    return None


def delete_published_bundles(ents, ledger, args):
    if not cfg.INGEST_DELETE_SOURCE or args.dry_run:
        return 0
    n = 0
    for ent in ents:
        key = "bundle:" + ent["slug"]
        entry = ledger.get(key, {})
        why = _bundle_delete_blocker(ent, entry)
        if why:
            log(f"[~] Kept in drop folder: {ent['slug']} ({why})")
            continue
        for p in bundle_files(ent):
            try:
                os.remove(p)
            except OSError as e:
                log(f"[!] Could not delete {os.path.basename(p)} from the drop folder: {e}")
        entry["published"] = True
        ledger[key] = entry
        save_ledger(ledger)
        log(f"[OK] Removed from drop folder (published): {ent['slug']}")
        n += 1
    return n


# ---------------------------------------------------------------------------
# push
# ---------------------------------------------------------------------------

def publish_paths():
    """Pipeline outputs only. Code, .env and anything else on this PC is never pushed."""
    cands = [
        cfg.THEORY_MDS_DIR, cfg.FLASHCARDS_DIR, cfg.FLASHCARDS_INDEX_FILE,
        os.path.join(cfg.OUTPUT_DIR, "mcqs"), cfg.RELATED_LINKS_FILE, cfg.PEARLS_JSON,
        cfg.FLASHCARDS_LEDGER_FILE, os.path.join(PROJECT_DIR, "mcq_ledger.json"),
        cfg.THEORY_PEARLS_LEDGER_FILE, cfg.LINKS_LEDGER_FILE,
        cfg.NOTE_BUNDLES_DIR, cfg.PRACTICAL_BUNDLES_DIR, cfg.GUIDELINE_BUNDLES_DIR,
    ]
    return [os.path.relpath(p, PROJECT_DIR).replace("\\", "/") for p in cands if os.path.exists(p)]


def git(*a):
    return subprocess.run(["git", *a], cwd=PROJECT_DIR, capture_output=True, text=True)


def unpushed_count():
    r = git("rev-list", "--count", "origin/main..HEAD")
    return int(r.stdout.strip()) if r.returncode == 0 and r.stdout.strip().isdigit() else -1


def push(args, names):
    """Stage ONLY pipeline outputs, commit, rebase onto origin/main, push, verify.
    Returns True only when nothing is left unpushed."""
    note = "ingest: " + ", ".join(names[:5]) + (f" +{len(names) - 5} more" if len(names) > 5 else "")
    paths = publish_paths()
    if args.dry_run:
        log(f"[o] would commit+push ({note}): {', '.join(paths)}")
        return True
    r = git("add", "-A", "--", *paths)
    if r.returncode != 0:
        log(f"[X] git add failed: {r.stderr.strip()[:300]}")
        return False
    if git("diff", "--cached", "--quiet").returncode != 0:
        msg = f"hack.CCM Ingest - {datetime.now().strftime('%Y-%m-%d %H:%M')} {note}"
        r = git("commit", "-m", msg)
        if r.returncode != 0:
            log(f"[X] git commit failed: {(r.stderr or r.stdout).strip()[:300]}")
            return False
        log(f"[OK] committed: {msg}")
    git("fetch", "origin", "main")
    if unpushed_count() == 0:
        log("[~] Nothing to push.")
        return True
    r = git("pull", "--rebase", "--autostash", "origin", "main")
    if r.returncode != 0:
        git("rebase", "--abort")
        log(f"[X] rebase onto origin/main failed (conflict?), nothing pushed: {(r.stderr or r.stdout).strip()[:300]}")
        return False
    for attempt in range(3):             # the console's push worker may briefly hold .git/index.lock
        r = git("push", "origin", "HEAD:main")
        if r.returncode == 0 and unpushed_count() == 0:
            log("[OK] pushed to origin/main")
            return True
        log(f"[X] push attempt {attempt + 1} failed: {(r.stderr or r.stdout).strip()[:200]}")
        time.sleep(5 * (attempt + 1))
    log("[X] push failed after retries; commit stays local and will be retried")
    return False


def _delete_blocker(path, name, entry):
    """Why a dropped file must NOT be deleted yet (None = safe: published and identical)."""
    if not all(entry.get("steps", {}).get(s) == "ok" for s in STEPS) or entry.get("blocked"):
        return "not all steps ok"
    digest = sha256_file(path)
    if entry.get("sha256") != digest:
        return "file changed since it was processed"
    placed = find_placed(md_name(name))
    if placed is None:
        return "placed note not found"
    mine = placed if not is_html(name) else os.path.splitext(placed)[0] + os.path.splitext(name)[1].lower()
    if not os.path.isfile(mine) or sha256_file(mine) != digest:
        return "placed copy differs from the dropped file"
    paths = [mine] + ([placed] if is_html(name) else [])
    for q in paths:
        rel = os.path.relpath(q, PROJECT_DIR).replace("\\", "/")
        if git("ls-files", "--error-unmatch", "--", rel).returncode != 0:
            return f"{rel} is not tracked by git"
        if git("diff", "--quiet", "HEAD", "--", rel).returncode != 0:
            return f"{rel} has uncommitted changes"
    if unpushed_count() != 0:
        return "commits not pushed yet"
    return None


def delete_published_sources(paths, ledger, args):
    """After a successful push remove each dropped file whose note (html + md) is placed,
    identical and on origin/main. Anything unverified stays in DROP_FOLDER and is logged."""
    if not cfg.INGEST_DELETE_SOURCE or args.dry_run:
        return 0
    n = 0
    for p in paths:
        name = os.path.basename(p)
        if not os.path.isfile(p):
            continue
        entry = ledger.get(name, {})
        why = _delete_blocker(p, name, entry)
        if why:
            log(f"[~] Kept in drop folder: {name} ({why})")
            continue
        try:
            os.remove(p)
        except OSError as e:
            log(f"[!] Could not delete {name} from the drop folder: {e}")
            continue
        entry["published"] = entry.get("sha256")
        ledger[name] = entry
        save_ledger(ledger)
        log(f"[OK] Removed from drop folder (published): {name}")
        n += 1
    return n


# ---------------------------------------------------------------------------
# commands
# ---------------------------------------------------------------------------

def run_preflight(args):
    """Fail fast on missing/invalid keys for the chosen provider. Returns True when ready."""
    if args.dry_run or args.no_preflight or not legacy_enabled():
        return True                          # bundle-only mode never calls an LLM
    prof = lp.profile(args.llm)
    print(f"Provider: {args.llm}")
    for t in lp.PIPELINE_TASKS:
        print(f"  {t:<11} {prof[t]}")
    if prof["flashcards"] == prof["summary"]:
        print("  (note: flashcards/fronts/MCQs use the summary model - set a cheaper one, see .env.example)")
    problems, warnings = lp.preflight(args.llm, live=True)
    for w in warnings:
        print("  [!] could not verify (continuing):", w)
    if problems:
        print("\n[X] Not starting - fix these in .env first (nothing was processed):")
        for p in problems:
            print("   -", p)
        print("    (use --no-preflight to skip this check)")
        return False
    print("  [OK] keys verified\n")
    return True


def require_drop_folder():
    if not cfg.DROP_FOLDER:
        print("[X] DROP_FOLDER is not set. Add DROP_FOLDER=<path> to .env.")
        return False
    if not os.path.isdir(cfg.DROP_FOLDER):
        print(f"[X] DROP_FOLDER does not exist: {cfg.DROP_FOLDER}")
        return False
    return True


def pending_files(ledger, force=False):
    out = []
    for p in sorted(scan_drop_folder()):
        e = ledger.get(os.path.basename(p), {})
        done = all(e.get("steps", {}).get(s) == "ok" for s in STEPS)
        changed = e.get("sha256") != sha256_file(p)
        if force or changed or (not done and not is_blocked(e)):
            out.append(p)
    return out


def process_batch(files, args, ledger):
    processed, failed = [], []
    for p in files:
        try:
            ok = process_file(p, args, ledger)
        except Exception as e:                      # one bad file must not stop the queue
            log(f"[X] {os.path.basename(p)}: unexpected error: {e}")
            write_error(os.path.basename(p), "ingest", str(e), action="log_only")
            ok = False
        (processed if ok else failed).append(os.path.basename(p))
    if processed and not args.dry_run:
        link_catalog(args)
    return processed, failed


def cmd_once(args):
    if not require_drop_folder() or not acquire_lock():
        return 1
    try:
        ledger = load_ledger()
        bundles = []
        if args.file:
            p = args.file if os.path.isfile(args.file) else os.path.join(cfg.DROP_FOLDER, args.file)
            if not os.path.isfile(p):
                print(f"[X] File not found: {args.file}")
                return 1
            if _bundle_ing().is_bundle_file(os.path.basename(p)):
                files = []
                bundles = [e for e in _bundle_ing().scan(cfg.DROP_FOLDER).values() if os.path.abspath(p) in [os.path.abspath(x) for x in bundle_files(e)]]
            else:
                files = [p]
        else:
            files = pending_files(ledger, args.force)
            bundles = pending_bundles(ledger, args.force)
        if not files and not bundles:
            log("[~] Nothing to do.")
            return 0
        if files and not run_preflight(args):        # only legacy notes call an LLM
            return 1
        processed, failed = process_batch(files, args, ledger) if files else ([], [])
        bdone, bfailed, bwait = process_bundle_batch(bundles, args, ledger)
        if processed or bdone:
            if want_push(args) and push(args, processed + ["bundle:" + e["slug"] for e in bdone]):
                delete_published_sources([p for p in files if os.path.basename(p) in processed], ledger, args)
                delete_published_bundles(bdone, ledger, args)
        for e in bwait:
            log(f"[~] {e['slug']}: waiting for the partner file (nothing was ingested)")
        log(f"Done: {len(processed) + len(bdone)} ok, {len(failed) + len(bfailed)} failed" + (f", {len(bwait)} waiting." if bwait else "."))
        return 1 if (failed or bfailed) else 0
    finally:
        release_lock()


def want_push(args):
    return cfg.INGEST_AUTO_PUSH and not args.no_push


def cmd_watch(args):
    if not require_drop_folder() or not run_preflight(args) or not acquire_lock():
        return 1
    wake = threading.Event()
    try:
        from watchdog.events import FileSystemEventHandler
        from watchdog.observers import Observer

        class H(FileSystemEventHandler):
            def on_any_event(self, event):
                if not event.is_directory:
                    wake.set()
        obs = Observer()
        obs.schedule(H(), cfg.DROP_FOLDER, recursive=True)
        obs.start()
        mode = "watchdog + polling"
    except Exception:
        obs, mode = None, "polling only (pip install watchdog for instant detection)"
    log(f"Watching {cfg.DROP_FOLDER}  [{mode}]  push={'on' if want_push(args) else 'off'}  quiet={cfg.INGEST_QUIET_SECONDS}s")

    ledger = load_ledger()
    stable = {}                 # path -> (signature, first time seen with that signature)
    batch_names, batch_paths, last_activity = [], {}, None
    batch_bundles = {}          # slug -> pair, processed this batch (dropped files deleted after the push)
    bstable = {}                # slug -> (signature, first time seen with that signature)
    try:
        while True:
            now = time.time()
            current = scan_drop_folder()
            ready = []
            if not batch_names:         # identical re-drop of an already published note: just clean up
                stale = [p for p in current if ledger.get(os.path.basename(p), {}).get("published")
                         and ledger[os.path.basename(p)].get("published") == ledger[os.path.basename(p)].get("sha256")]
                if stale:
                    delete_published_sources(stale, ledger, args)
                    current = scan_drop_folder()
            for p, sig in current.items():
                if stable.get(p, (None, 0))[0] != sig:
                    stable[p] = (sig, now)
                    continue
                if now - stable[p][1] >= cfg.FILE_STABILITY_WAIT:
                    e = ledger.get(os.path.basename(p), {})
                    done = all(e.get("steps", {}).get(s) == "ok" for s in STEPS)
                    changed = e.get("sha256") != sha256_file(p)
                    if changed or (not done and not is_blocked(e)):
                        if e.get("retry_after", 0) <= now:
                            ready.append(p)
            for p in list(stable):
                if p not in current:
                    stable.pop(p)
            if ready:
                processed, failed = process_batch(ready, args, ledger)
                batch_names += processed
                batch_paths.update({os.path.basename(p): p for p in ready if os.path.basename(p) in processed})
                last_activity = time.time()
                for p in ready:     # back off retries of failed files (10 min)
                    n = os.path.basename(p)
                    if n in failed:
                        ledger.setdefault(n, {})["retry_after"] = time.time() + 600
            if bundles_enabled():
                bready = []
                pairs = _bundle_ing().scan(cfg.DROP_FOLDER)
                for slug, ent in pairs.items():
                    sig = _bundle_ing().pair_signature(ent)
                    if bstable.get(slug, (None, 0))[0] != sig:
                        bstable[slug] = (sig, now)
                        continue
                    if now - bstable[slug][1] < cfg.FILE_STABILITY_WAIT:
                        continue
                    e = ledger.get("bundle:" + slug, {})
                    changed = e.get("files") != bundle_shas(ent)
                    if (changed or (not bundle_done(e) and not is_blocked(e) and not e.get("rejected"))) and e.get("retry_after", 0) <= now:
                        bready.append(ent)
                for slug in list(bstable):
                    if slug not in pairs:
                        bstable.pop(slug)
                if not batch_bundles and not batch_names:       # identical re-drop of a published pair: clean up
                    stale = [ent for slug, ent in pairs.items() if ledger.get("bundle:" + slug, {}).get("published")
                             and ledger["bundle:" + slug].get("files") == bundle_shas(ent)]
                    if stale:
                        delete_published_bundles(stale, ledger, args)
                if bready:
                    bdone, bfailed, bwait = process_bundle_batch(bready, args, ledger)
                    for ent in bdone:
                        batch_names.append("bundle:" + ent["slug"])
                        batch_bundles[ent["slug"]] = ent
                    for ent in bfailed:
                        ledger.setdefault("bundle:" + ent["slug"], {})["retry_after"] = time.time() + 600
                    if bdone:
                        last_activity = time.time()
            if (not ready and batch_names and last_activity and want_push(args)
                    and now - last_activity >= cfg.INGEST_QUIET_SECONDS):
                if push(args, batch_names):
                    delete_published_sources(list(batch_paths.values()), ledger, args)
                    delete_published_bundles(list(batch_bundles.values()), ledger, args)
                    batch_names, batch_paths, batch_bundles, last_activity = [], {}, {}, None
                else:
                    last_activity = time.time()     # retry after another quiet window
            wake.wait(timeout=cfg.POLL_INTERVAL)
            wake.clear()
    except KeyboardInterrupt:
        log("Stopping...")
        if batch_names and want_push(args):
            if push(args, batch_names):
                delete_published_sources(list(batch_paths.values()), ledger, args)
                delete_published_bundles(list(batch_bundles.values()), ledger, args)
        return 0
    finally:
        if obs:
            obs.stop()
        release_lock()


def cmd_retry(args):
    """Clear blocked/attempt flags on incomplete files, then process them."""
    ledger = load_ledger()
    n = 0
    for e in ledger.values():
        if e.get("blocked") or e.get("attempts") or e.get("rejected"):
            for k in ("blocked", "attempts", "retry_after", "rejected"):
                e.pop(k, None)
            n += 1
    save_ledger(ledger)
    print(f"Cleared retry blocks on {n} file(s).")
    return cmd_once(args)


def cmd_status(args):
    ledger = load_ledger()
    print(f"DROP_FOLDER: {cfg.DROP_FOLDER or '(not set)'}")
    print(f"Provider: {args.llm}  " + ", ".join(f"{t}={lp.model_for(t, args.llm)}" for t in lp.PIPELINE_TASKS))
    if cfg.DROP_FOLDER and os.path.isdir(cfg.DROP_FOLDER):
        pend = pending_files(ledger)
        print(f"Pending drops: {len(pend)}")
        for p in pend:
            print(f"  - {os.path.basename(p)}")
    bl = {n: e for n, e in ledger.items() if n.startswith("bundle:")}
    ledger = {n: e for n, e in ledger.items() if not n.startswith("bundle:")}
    print(f"Mode: INGEST_MODE={cfg.INGEST_MODE}  bundles in store: {len(_bundle_store().scan())}")
    if bundles_enabled() and cfg.DROP_FOLDER and os.path.isdir(cfg.DROP_FOLDER):
        pairs = _bundle_ing().scan(cfg.DROP_FOLDER)
        pend = pending_bundles(load_ledger())
        print(f"Bundle drops: {len(pairs)} pair(s) in the folder, {len(pend)} pending")
        for slug, ent in sorted(pairs.items()):
            e = bl.get("bundle:" + slug, {})
            note = ("REJECTED: " + e.get("last_error", "")[:100] if e.get("rejected") else "waiting for partner" if not (ent["topic"] and ent["items"]) and not e.get("steps") else "done" if bundle_done(e) else "pending")
            print(f"  - {slug}: {note}")
        bad_b = {n: e for n, e in bl.items() if not bundle_done(e) and not e.get("rejected")}
        for n, e in sorted(bad_b.items()):
            print(f"  ! {n}: {e.get('last_error', 'incomplete')}")
            if e.get("blocked"):
                print(f"      BLOCKED: {e['blocked']}")
    ok = [n for n, e in ledger.items() if all(e.get("steps", {}).get(s) == "ok" for s in STEPS)]
    bad = {n: e for n, e in ledger.items() if n not in ok}
    print(f"Ledger: {len(ok)} complete, {len(bad)} incomplete")
    for n, e in sorted(bad.items()):
        print(f"  ! {n}: {e.get('last_error', 'incomplete')}")
        if e.get("blocked"):
            print(f"      BLOCKED: {e['blocked']}")
    recent = sorted(ledger.items(), key=lambda kv: kv[1].get("updated", ""), reverse=True)[:5]
    if recent:
        print("Recent:")
        for n, e in recent:
            print(f"  {e.get('updated', '?')}  {n} -> {e.get('rel', '?')}")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Drop-folder ingest pipeline for theory notes")
    ap.add_argument("command", nargs="?", default="watch", choices=["watch", "once", "retry", "status"])
    ap.add_argument("--file", help="(once) one file: name inside DROP_FOLDER or a path")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-push", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--llm", choices=["openrouter", "gemini"], default=None,
                    help="provider for the WHOLE pipeline (default: PIPELINE_LLM from .env)")
    ap.add_argument("--allow-churn", action="store_true", help="(bundles) accept an update that drops more than 30%% of a note's items")
    ap.add_argument("--no-preflight", action="store_true", help="skip the startup key check")
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()
    global DRY_RUN, CHILD_ENV
    DRY_RUN = args.dry_run
    args.llm = lp.provider(args.llm)
    cfg.PIPELINE_LLM = args.llm
    CHILD_ENV = {**os.environ, "PIPELINE_LLM": args.llm}      # every pipeline script runs the same profile
    return {"watch": cmd_watch, "once": cmd_once, "retry": cmd_retry, "status": cmd_status}[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
