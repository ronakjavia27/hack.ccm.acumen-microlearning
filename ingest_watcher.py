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
    if not n.endswith((".md",) + HTML_EXT):
        return False
    if name.startswith(("~$", ".", ".~lock")) or n.endswith((".tmp", ".crdownload")):
        return False
    return True


_warned_dupes = set()


def scan_drop_folder():
    """{abs path: (size, mtime)} for every candidate .md in DROP_FOLDER (recursive).
    Notes are keyed by file name, so a second file with the same name in another
    subfolder is ignored (with a one-time warning)."""
    found, names = {}, {}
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
# push
# ---------------------------------------------------------------------------

def publish_paths():
    """Pipeline outputs only. Code, .env and anything else on this PC is never pushed."""
    cands = [
        cfg.THEORY_MDS_DIR, cfg.FLASHCARDS_DIR, cfg.FLASHCARDS_INDEX_FILE,
        os.path.join(cfg.OUTPUT_DIR, "mcqs"), cfg.RELATED_LINKS_FILE, cfg.PEARLS_JSON,
        cfg.FLASHCARDS_LEDGER_FILE, os.path.join(PROJECT_DIR, "mcq_ledger.json"),
        cfg.THEORY_PEARLS_LEDGER_FILE, cfg.LINKS_LEDGER_FILE,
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
    if args.dry_run or args.no_preflight:
        return True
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
    if not require_drop_folder() or not run_preflight(args) or not acquire_lock():
        return 1
    try:
        ledger = load_ledger()
        if args.file:
            p = args.file if os.path.isfile(args.file) else os.path.join(cfg.DROP_FOLDER, args.file)
            if not os.path.isfile(p):
                print(f"[X] File not found: {args.file}")
                return 1
            files = [p]
        else:
            files = pending_files(ledger, args.force)
        if not files:
            log("[~] Nothing to do.")
            return 0
        processed, failed = process_batch(files, args, ledger)
        if processed and want_push(args):
            if push(args, processed):
                delete_published_sources([p for p in files if os.path.basename(p) in processed], ledger, args)
        log(f"Done: {len(processed)} ok, {len(failed)} failed.")
        return 1 if failed else 0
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
            elif (batch_names and last_activity and want_push(args)
                  and now - last_activity >= cfg.INGEST_QUIET_SECONDS):
                if push(args, batch_names):
                    delete_published_sources(list(batch_paths.values()), ledger, args)
                    batch_names, batch_paths, last_activity = [], {}, None
                else:
                    last_activity = time.time()     # retry after another quiet window
            wake.wait(timeout=cfg.POLL_INTERVAL)
            wake.clear()
    except KeyboardInterrupt:
        log("Stopping...")
        if batch_names and want_push(args):
            if push(args, batch_names):
                delete_published_sources(list(batch_paths.values()), ledger, args)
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
        if e.get("blocked") or e.get("attempts"):
            for k in ("blocked", "attempts", "retry_after"):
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
