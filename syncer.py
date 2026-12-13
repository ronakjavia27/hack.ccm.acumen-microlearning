#!/usr/bin/env python3
"""
syncer.py - safe two-way git sync between this checkout (your laptop) and the cloud branch.

Stdlib only, cross-platform (Windows / macOS / Linux). Never force-pushes, never discards
work silently: every file it has to move aside is copied to .sync_backup/<timestamp>/.

    python syncer.py status                   # where am I vs the cloud? (read-only)
    python syncer.py pull                     # download cloud changes   (alias: down)
    python syncer.py push -m "message"        # upload local changes     (alias: up)
    python syncer.py sync                     # pull, then push

PULL (download). Handles automatically, in this order:
  * stale .git/index.lock left by a crashed git (removed when no git process runs)
  * local edits: stashed first, re-applied afterwards (also untracked files)
  * cloud ADDED a file that exists locally and untracked ("untracked working tree files
    would be overwritten"): identical copy is dropped, a different copy goes to the backup
  * cloud DELETED a file you modified locally: your version goes to the backup, deletion wins
  * cloud DELETED a file that is gitignored now (logs, ledgers, ...): the local copy is kept
  * a local edit that conflicts with the cloud edit: cloud version wins, yours goes to the backup
  * local unpushed commits that conflict with the cloud: nothing is changed (rebase aborted)
    and the conflicting files are listed (retry with --merge or --cloud-wins)

PUSH (upload). Refuses (exit 2) or asks before anything destructive:
  * the cloud branch has commits you do not have (it is NEWER): the upload is rejected;
    with a terminal you are asked whether to pull first, or use --pull-first
  * deleting tracked files asks for confirmation (more than --max-deletions needs
    --allow-mass-delete); nothing is ever force-pushed
  * pushing to main/master is refused unless --allow-main (a push to main redeploys production)
  * secret-looking files/lines (.env, key files, API keys, hard-coded passwords) and files
    over 90 MB are refused
  * a running ingest_watcher.py (ingest.lock) blocks both directions (--ignore-watcher)

Exit codes: 0 ok / nothing to do, 1 error, 2 refused for safety, 3 conflicts need you.
"""
from __future__ import annotations

import argparse
import datetime as dt
import fnmatch
import json
import os
import re
import shutil
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
BACKUP_NAME = ".sync_backup"
PROTECTED_BRANCHES = ("main", "master")
MAX_FILE_MB = 90
EXIT_OK, EXIT_ERR, EXIT_REFUSED, EXIT_CONFLICT = 0, 1, 2, 3

NET_ERR = re.compile(
    r"(Could not resolve host|Connection (reset|timed out|refused)|unable to access|early EOF|"
    r"RPC failed|hung up unexpectedly|Failed to connect|SSL_|TLS|HTTP/2 stream|\b50[234]\b)", re.I)
UNMERGED = {"DD", "AU", "UD", "UA", "DU", "AA", "UU"}

SECRET_NAMES = [".env", ".env.*", "*.pem", "*.key", "*.p12", "*.pfx", "id_rsa*", "id_ed25519*",
                "local_kv.json", "API keys.txt", "*credentials*.json", "service_account*.json"]
SECRET_CONTENT = [
    ("OpenRouter key", re.compile(r"sk-or-v1-[A-Za-z0-9]{20,}")),
    ("Google API key", re.compile(r"AIza[0-9A-Za-z_\-]{30,}")),
    ("GitHub token", re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}")),
    ("private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("hard-coded mail password", re.compile(r"(?i)\b(app[_ ]?password|smtp[_ ]?pass(word)?)\b\s*[:=]\s*['\"][^'\"\s]{8,}['\"]")),
]


class SyncError(Exception):
    def __init__(self, msg, code=EXIT_ERR):
        super().__init__(msg)
        self.code = code


class ConflictAbort(SyncError):
    def __init__(self, files, detail=""):
        super().__init__("Cloud and local commits conflict; nothing was changed.", EXIT_CONFLICT)
        self.files, self.detail = files, detail


def say(msg=""):
    print(msg, flush=True)


# ---------------------------------------------------------------- git plumbing
class R:
    def __init__(self, rc, out, err, raw):
        self.rc, self.out, self.err, self.raw = rc, out, err, raw


def git(*args, check=True, env_extra=None):
    cmd = ["git", "-c", "core.quotepath=off", "-c", "core.longpaths=true", *args]
    env = dict(os.environ, GIT_EDITOR="true", GIT_MERGE_AUTOEDIT="no", LC_ALL="C")
    if env_extra:
        env.update(env_extra)
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, env=env)
    r = R(p.returncode, p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace"), p.stdout)
    if check and r.rc != 0:
        raise SyncError(f"git {' '.join(args[:2])} failed: {(r.err or r.out).strip()[:600]}")
    return r


def git_retry(*args, tries=4):
    delay = 2
    for i in range(tries):
        r = git(*args, check=False)
        if r.rc == 0 or i == tries - 1 or not NET_ERR.search(r.err):
            return r
        say(f"  network problem, retrying in {delay}s ...")
        time.sleep(delay)
        delay *= 2
    return r


def name_status(*revspec):
    out = git("diff", "--name-status", "-z", "--no-renames", *revspec).out
    toks, res, i = out.split("\0"), [], 0
    while i + 1 < len(toks) and toks[i]:
        res.append((toks[i][0], toks[i + 1]))
        i += 2
    return res


def porcelain():
    out = git("status", "--porcelain=v1", "-z", "--no-renames", "--untracked-files=all").out
    return [(t[:2], t[3:]) for t in out.split("\0") if len(t) > 3]


def rev(ref):
    r = git("rev-parse", "--verify", "-q", ref, check=False)
    return r.out.strip() if r.rc == 0 else None


def is_tracked(path):
    return git("ls-files", "--error-unmatch", "--", path, check=False).rc == 0


def is_ignored(path):
    return git("check-ignore", "--no-index", "-q", "--", path, check=False).rc == 0


def counts(ref):
    a, b = git("rev-list", "--left-right", "--count", f"HEAD...{ref}").out.split()
    return int(a), int(b)


# ---------------------------------------------------------------- backups
class Backup:
    def __init__(self):
        self.dir, self.items = None, []

    def _base(self):
        if not self.dir:
            self.dir = os.path.join(ROOT, BACKUP_NAME, dt.datetime.now().strftime("%Y%m%d-%H%M%S"))
        return self.dir

    def save(self, rel, data, why):
        dest = os.path.join(self._base(), *rel.split("/"))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "wb") as f:
            f.write(data)
        self.items.append((rel, why))

    def save_disk(self, rel, why):
        full = os.path.join(ROOT, *rel.split("/"))
        if os.path.isfile(full):
            with open(full, "rb") as f:
                self.save(rel, f.read(), why)


def write_file(rel, data):
    full = os.path.join(ROOT, *rel.split("/"))
    os.makedirs(os.path.dirname(full) or ROOT, exist_ok=True)
    with open(full, "wb") as f:
        f.write(data)


# ---------------------------------------------------------------- environment checks
def pid_alive(pid):
    if pid <= 0:
        return False
    try:
        if os.name == "nt":
            out = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH"], capture_output=True, text=True).stdout
            return str(pid) in out
        os.kill(pid, 0)
        return True
    except PermissionError:
        return True
    except Exception:
        return False


def git_process_running():
    try:
        if os.name == "nt":
            out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq git.exe", "/NH"], capture_output=True, text=True).stdout
            return "git.exe" in out.lower()
        return subprocess.run(["pgrep", "-x", "git"], capture_output=True).returncode == 0
    except Exception:
        return None


def clear_stale_locks():
    gd = git("rev-parse", "--absolute-git-dir").out.strip()
    for name in ("index.lock", "HEAD.lock", "shallow.lock", "packed-refs.lock"):
        p = os.path.join(gd, name)
        if not os.path.exists(p):
            continue
        age = time.time() - os.path.getmtime(p)
        running = git_process_running()
        if running:  # an editor may be running a quick git status: wait a little
            for _ in range(10):
                time.sleep(1)
                if not os.path.exists(p):
                    break
                running = git_process_running()
                if not running:
                    break
        if not os.path.exists(p):
            continue
        if running is False and age >= 20 or running is None and age >= 600:
            os.remove(p)
            say(f"  removed stale {name} (left by a crashed git, no git process running)")
        else:
            raise SyncError(f"{name} exists and another git process seems active. Close other git tools "
                            f"(IDE, GUI) and retry.", EXIT_REFUSED)


def in_progress_op():
    gd = git("rev-parse", "--absolute-git-dir").out.strip()
    for marker, label, fix in (("rebase-merge", "rebase", "git rebase --abort"), ("rebase-apply", "rebase", "git rebase --abort"),
                               ("MERGE_HEAD", "merge", "git merge --abort"), ("CHERRY_PICK_HEAD", "cherry-pick", "git cherry-pick --abort")):
        if os.path.exists(os.path.join(gd, marker)):
            return label, fix
    return None


def preflight(opts):
    if not shutil.which("git"):
        raise SyncError("git is not installed or not on PATH.")
    if git("rev-parse", "--is-inside-work-tree", check=False).out.strip() != "true":
        raise SyncError(f"{ROOT} is not a git repository.")
    clear_stale_locks()
    op = in_progress_op()
    if op:
        raise SyncError(f"A {op[0]} is already in progress in this checkout. Finish it or run `{op[1]}`, then retry.", EXIT_REFUSED)
    if git("symbolic-ref", "-q", "HEAD", check=False).rc != 0:
        raise SyncError("HEAD is detached. Check out a branch first (git switch <branch>).", EXIT_REFUSED)
    if git("remote", "get-url", opts.remote, check=False).rc != 0:
        raise SyncError(f"Remote '{opts.remote}' is not configured (git remote -v).")
    lock = os.path.join(ROOT, "ingest.lock")
    if not opts.ignore_watcher and os.path.exists(lock):
        try:
            with open(lock, encoding="utf-8") as f:
                pid = int(json.load(f).get("pid") or 0)
        except Exception:
            pid = 0
        if pid_alive(pid) and pid != os.getpid():
            raise SyncError(f"ingest_watcher.py is running (PID {pid}) and may be writing files or pushing. "
                            f"Stop it first, or pass --ignore-watcher.", EXIT_REFUSED)


def fetch(opts):
    say(f"Fetching {opts.remote} ...")
    r = git_retry("fetch", "--prune", opts.remote)
    if r.rc != 0:
        raise SyncError(f"fetch failed: {r.err.strip()[:500]}")


def resolve_target(opts):
    branch = git("symbolic-ref", "--short", "HEAD").out.strip()
    target = opts.branch or branch
    ref = f"{opts.remote}/{target}"
    return branch, target, ref, rev(f"refs/remotes/{ref}") is not None


def preview(items, limit=12, indent="    "):
    for st, p in items[:limit]:
        say(f"{indent}{st} {p}")
    if len(items) > limit:
        say(f"{indent}... and {len(items) - limit} more")


def ask(question, opts, auto=True):
    """auto=False: --yes does not answer this one (used for pulling in newer cloud changes)."""
    if auto and opts.yes:
        say(f"{question} [auto-yes]")
        return True
    if not sys.stdin.isatty():
        return False
    return input(f"{question} [y/N] ").strip().lower() in ("y", "yes")


# ---------------------------------------------------------------- pull
def parse_overwrite(text):
    m = re.search(r"untracked working tree files would be overwritten by \w+:\n((?:\t.*\n?)+)", text)
    return [l.strip() for l in m.group(1).splitlines() if l.strip()] if m else []


def clear_collisions(incoming, ref, bk):
    """Cloud adds a path that exists locally as an untracked/ignored file: drop or back it up."""
    for st, path in incoming:
        full = os.path.join(ROOT, *path.split("/"))
        if st != "A" or not os.path.isfile(full) or is_tracked(path):
            continue
        cloud = git("show", f"{ref}:{path}", check=False)
        with open(full, "rb") as f:
            local = f.read()
        if cloud.rc == 0 and cloud.raw == local:
            os.remove(full)
            continue
        bk.save(path, local, "local copy differed from the file the cloud added")
        os.remove(full)


def stash_push():
    if not porcelain():
        return False
    before = rev("refs/stash")
    git("stash", "push", "--include-untracked", "-m", f"syncer-autostash {dt.datetime.now():%Y%m%d-%H%M%S}")
    return rev("refs/stash") != before


def integrate(ref, ahead, opts, strategy, bk):
    if ahead == 0:
        args = ["merge", "--ff-only", ref]
    elif strategy == "rebase":
        args = ["rebase", *(["-X", "ours"] if opts.cloud_wins else []), ref]
    else:
        args = ["merge", "--no-edit", *(["-X", "theirs"] if opts.cloud_wins else []), ref]
    r = None
    for attempt in range(4):
        r = git(*args, check=False)
        if r.rc == 0:
            return
        blocked = parse_overwrite(r.out + r.err)
        if not blocked or attempt == 3:
            break
        for p in blocked:  # untracked/ignored file in the way: back up, remove, retry
            bk.save_disk(p, "was in the way of a file coming from the cloud")
            full = os.path.join(ROOT, *p.split("/"))
            if os.path.isfile(full):
                os.remove(full)
    files = [p for c, p in porcelain() if c in UNMERGED]
    git("rebase" if args[0] == "rebase" else "merge", "--abort", check=False)
    if "unrelated histories" in (r.err + r.out):
        raise SyncError("Local and cloud histories are unrelated (different repositories?).")
    if files or "conflict" in (r.err + r.out).lower():
        raise ConflictAbort(files, (r.out + r.err).strip()[-500:])
    raise SyncError(f"{args[0]} failed: {(r.err or r.out).strip()[:600]}")


def resolve_pop_conflicts(bk, notes):
    """After a conflicted `git stash pop`: cloud version wins, the user's version is backed up."""
    for code, path in [(c, p) for c, p in porcelain() if c in UNMERGED]:
        mine = git("show", f"stash@{{0}}:{path}", check=False)
        if code == "DU":  # cloud deleted it, you modified it
            if is_ignored(path):
                git("rm", "-q", "--cached", "--", path, check=False)
                if mine.rc == 0:
                    write_file(path, mine.raw)
                notes.append(f"kept your local copy of {path} (cloud removed it from git and it is gitignored now)")
            else:
                if mine.rc == 0:
                    bk.save(path, mine.raw, "you modified it, cloud deleted it")
                git("rm", "-q", "-f", "--", path, check=False)
                notes.append(f"{path}: deleted in the cloud, your modified copy is in the backup")
            continue
        if code == "UA":  # you added it, cloud has no such file: keep yours
            git("checkout", "--theirs", "--", path, check=False)
            git("reset", "-q", "--", path, check=False)
            continue
        if code == "DD":
            git("rm", "-q", "-f", "--", path, check=False)
            continue
        if mine.rc == 0:
            bk.save(path, mine.raw, "conflicted with a cloud edit")
        git("checkout", "--ours", "--", path, check=False)
        git("reset", "-q", "--", path, check=False)
        notes.append(f"{path}: cloud version kept, your version is in the backup")


def stash_pop(bk, notes):
    r = git("stash", "pop", check=False)
    if r.rc == 0:
        return
    if [1 for c, _ in porcelain() if c in UNMERGED]:
        resolve_pop_conflicts(bk, notes)
        notes.append("your pre-pull state is also kept as `git stash list` entry stash@{0} (drop it when happy)")
    else:
        notes.append(f"could not re-apply your local changes automatically ({(r.err or r.out).strip()[:200]}); "
                     f"they are safe in `git stash list` stash@{{0}}: run `git stash pop` after checking")


def restore_ignored_deletions(incoming, old_head):
    kept = []
    for st, path in incoming:
        full = os.path.join(ROOT, *path.split("/"))
        if st == "D" and not os.path.exists(full) and is_ignored(path):
            old = git("show", f"{old_head}:{path}", check=False)
            if old.rc == 0:
                write_file(path, old.raw)
                kept.append(path)
    return kept


def cmd_pull(opts):
    preflight(opts)
    fetch(opts)
    branch, target, ref, exists = resolve_target(opts)
    if not exists:
        raise SyncError(f"{ref} does not exist on the remote; nothing to pull.", EXIT_REFUSED)
    ahead, behind = counts(ref)
    if behind == 0:
        say(f"Already up to date with {ref}" + (f" ({ahead} local commit(s) not uploaded yet)." if ahead else "."))
        return EXIT_OK
    incoming = name_status(f"HEAD...{ref}")
    n = {k: sum(1 for s, _ in incoming if s == k) for k in "AMD"}
    say(f"Cloud has {behind} new commit(s): {n['A']} added, {n['M']} modified, {n['D']} deleted file(s).")
    preview(incoming)
    strategy = "merge" if (opts.merge or target != branch) else "rebase"
    dirty = porcelain()
    if dirty:
        say(f"Local uncommitted changes ({len(dirty)}) will be set aside and re-applied.")
    if opts.dry_run:
        say(f"[dry-run] would {'fast-forward' if ahead == 0 else strategy} onto {ref}; nothing changed.")
        return EXIT_OK

    bk, notes, old_head = Backup(), [], rev("HEAD")
    clear_collisions(incoming, ref, bk)
    stashed = stash_push()
    try:
        integrate(ref, ahead, opts, strategy, bk)
    except SyncError:
        if stashed:
            git("stash", "pop", check=False)
        raise
    if stashed:
        stash_pop(bk, notes)
    kept = restore_ignored_deletions(incoming, old_head)
    if kept:
        notes.append(f"kept {len(kept)} local file(s) the cloud stopped tracking because they are gitignored now (e.g. {kept[0]})")

    say(f"Pulled: now at {rev('HEAD')[:8]} ({ref}).")
    for note in notes:
        say(f"  note: {note}")
    if bk.items:
        say(f"  {len(bk.items)} file(s) were moved aside to {os.path.relpath(bk.dir, ROOT)}{os.sep}:")
        for rel, why in bk.items[:15]:
            say(f"    {rel}   ({why})")
    return EXIT_OK


# ---------------------------------------------------------------- push
def secret_name(path):
    base = os.path.basename(path)
    if base.endswith(".example"):
        return None
    return next((pat for pat in SECRET_NAMES if fnmatch.fnmatch(base, pat)), None)


def scan_staged():
    problems = []
    for st, path in name_status("--cached"):
        if st in "AM":
            if secret_name(path):
                problems.append(f"{path}: file name looks like a secret/credential file")
            full = os.path.join(ROOT, *path.split("/"))
            if os.path.isfile(full) and os.path.getsize(full) > MAX_FILE_MB * 1024 * 1024:
                problems.append(f"{path}: larger than {MAX_FILE_MB} MB (GitHub rejects 100 MB)")
    cur = None
    for line in git("diff", "--cached", "-U0", "--no-color").out.splitlines():
        if line.startswith("+++ b/"):
            cur = line[6:]
        elif line.startswith("+") and not line.startswith("+++"):
            for label, rx in SECRET_CONTENT:
                if rx.search(line):
                    problems.append(f"{cur}: contains a {label} (value not shown)")
    return sorted(set(problems))


def cloud_ahead_report(ref, incoming, dirty, ahead):
    last = git("log", "-1", "--format=%an, %ad, %s", "--date=short", ref).out.strip()
    mine = git("log", "-1", "--format=%ad", "--date=short", "HEAD").out.strip()
    n_del = sum(1 for s, _ in incoming if s == "D")
    say(f"Cloud branch {ref} is NEWER than your copy: {len(incoming)} file(s) differ, {n_del} deleted there.")
    say(f"  cloud tip : {last}")
    say(f"  your tip  : {mine}  ({ahead} commit(s) not uploaded)")
    inc = {p for _, p in incoming}
    overlap = sorted(inc & ({p for _, p in dirty} | {p for _, p in name_status(f"{ref}...HEAD")}))
    if overlap:
        say(f"  files changed on BOTH sides ({len(overlap)}), pushing blindly would overwrite the cloud edits:")
        preview([("!", p) for p in overlap])
    if n_del:
        say("  files the cloud deleted:")
        preview([i for i in incoming if i[0] == "D"])


def cmd_push(opts):
    preflight(opts)
    fetch(opts)
    branch, target, ref, exists = resolve_target(opts)
    if target in PROTECTED_BRANCHES and not opts.allow_main:
        raise SyncError(f"Refusing to push to '{target}': a push to main redeploys production. "
                        f"Push a work branch, or pass --allow-main if you really mean it.", EXIT_REFUSED)
    if exists:
        ahead, behind = counts(ref)
        if behind:
            incoming = name_status(f"HEAD...{ref}")
            cloud_ahead_report(ref, incoming, porcelain(), ahead)
            if opts.dry_run:
                say("[dry-run] the upload would be REJECTED until you pull.")
                return EXIT_REFUSED
            if opts.pull_first or ask("Pull the cloud changes first (safe: your edits are stashed, deletions and "
                                      "conflicts are handled automatically) and then upload?", opts, auto=False):
                rc = cmd_pull(opts)
                if rc:
                    return rc
                if counts(ref)[1]:
                    raise SyncError("Still behind the cloud after pulling; upload rejected.", EXIT_REFUSED)
            else:
                raise SyncError("Upload rejected: the cloud has newer changes. Run `python syncer.py pull` "
                                "(or push --pull-first). Nothing was uploaded.", EXIT_REFUSED)

    dirty = porcelain()
    if opts.dry_run:
        ahead = counts(ref)[0] if exists else "?"
        say(f"[dry-run] {len(dirty)} uncommitted file(s), {ahead} unpushed commit(s) for {ref}; nothing changed.")
        preview([(c.strip() or "?", p) for c, p in dirty])
        return EXIT_OK
    staged_here = False
    if dirty and not opts.no_commit:
        git("add", "-A")
        staged_here = True
        problems = [] if opts.skip_secret_scan else scan_staged()
        if problems:
            git("reset", "-q", check=False)
            say("Upload refused, nothing was committed:")
            for p in problems:
                say(f"  - {p}")
            say("Remove/ignore those, or review and re-run with --skip-secret-scan.")
            return EXIT_REFUSED
    base = ref if exists else next((f"{opts.remote}/{b}" for b in PROTECTED_BRANCHES if rev(f"refs/remotes/{opts.remote}/{b}")), None)
    if base:
        outgoing = name_status("--cached", base) if staged_here else name_status(base, "HEAD")
    else:
        outgoing = []
    deletions = [i for i in outgoing if i[0] == "D"]
    unpushed = counts(ref)[0] if exists else 1
    if unpushed == 0 and not (staged_here and outgoing):
        say("Nothing to upload: no local changes and no unpushed commits.")
        if staged_here:
            git("reset", "-q", check=False)
        return EXIT_OK
    say(f"Uploading to {ref}: {len(outgoing)} file(s) changed vs the cloud, {len(deletions)} deletion(s).")
    preview(outgoing)
    if deletions:
        if len(deletions) > opts.max_deletions and not opts.allow_mass_delete:
            git("reset", "-q", check=False)
            raise SyncError(f"{len(deletions)} deletions exceed --max-deletions {opts.max_deletions}. "
                            f"Review, then re-run with --allow-mass-delete.", EXIT_REFUSED)
        say("These tracked files will be DELETED in the cloud branch:")
        preview(deletions, 20)
    if (deletions or not opts.yes) and not ask(f"Upload these changes to {ref}?" if not deletions else
                                               f"Upload, deleting {len(deletions)} tracked file(s) in the cloud?", opts):
        if staged_here:
            git("reset", "-q", check=False)
        raise SyncError("Upload cancelled (no confirmation). Nothing was committed or pushed.", EXIT_REFUSED)
    if staged_here:
        msg = opts.message or f"Sync from laptop {dt.datetime.now():%Y-%m-%d %H:%M}"
        r = git("commit", "-q", "-m", msg, check=False)
        if r.rc != 0:
            git("reset", "-q", check=False)
            hint = " Set your identity: git config user.name / user.email." if "tell me who you are" in r.err else ""
            raise SyncError(f"commit failed: {(r.err or r.out).strip()[:300]}{hint}")
    args = ["push", *(["-u"] if target == branch and not exists else []), opts.remote, f"HEAD:refs/heads/{target}"]
    r = git_retry(*args)
    if r.rc != 0:
        text = r.err + r.out
        if re.search(r"non-fast-forward|fetch first|rejected", text):
            raise SyncError("The cloud branch moved while uploading; git refused (nothing was overwritten). "
                            "Run `python syncer.py pull`, then push again.", EXIT_REFUSED)
        if re.search(r"GH006|protected branch", text):
            raise SyncError("The branch is protected on GitHub; push a work branch instead.", EXIT_REFUSED)
        if re.search(r"Authentication|denied|403|could not read Username", text, re.I):
            raise SyncError("GitHub rejected the credentials; sign in again (git credential manager / gh auth login).")
        raise SyncError(f"push failed: {text.strip()[:500]}")
    git("fetch", opts.remote, target, check=False)
    ok = rev(f"refs/remotes/{ref}") == rev("HEAD")
    say(f"Uploaded: {ref} is now at {rev('HEAD')[:8]}." if ok else "Push finished, but the remote tip does not match HEAD yet; run `status`.")
    return EXIT_OK


def cmd_status(opts):
    preflight(opts)
    fetch(opts)
    branch, target, ref, exists = resolve_target(opts)
    say(f"Repo    : {ROOT}")
    say(f"Branch  : {branch}  <->  {ref}" + ("" if exists else "  (not on the remote yet)"))
    if exists:
        ahead, behind = counts(ref)
        say(f"Position: {ahead} commit(s) to upload, {behind} to download")
        if behind:
            incoming = name_status(f"HEAD...{ref}")
            say(f"Incoming: {len(incoming)} file(s), {sum(1 for s, _ in incoming if s == 'D')} deletion(s)")
            preview(incoming)
    dirty = porcelain()
    say(f"Local   : {len(dirty)} uncommitted file(s)")
    preview([(c.strip() or "?", p) for c, p in dirty])
    stashes = git("stash", "list", check=False).out.strip().splitlines()
    if stashes:
        say(f"Stashes : {len(stashes)} (newest: {stashes[0][:80]})")
    bdir = os.path.join(ROOT, BACKUP_NAME)
    if os.path.isdir(bdir):
        say(f"Backups : {len(os.listdir(bdir))} folder(s) in {BACKUP_NAME}/ (delete when no longer needed)")
    return EXIT_OK


def cmd_sync(opts):
    rc = cmd_pull(opts)
    return rc if rc else cmd_push(opts)


def add_common(parser, sub=False):
    """Options accepted both before and after the command. On the sub-parsers the defaults are
    SUPPRESSed, otherwise argparse would overwrite a value given before the command."""
    def d(value):
        return argparse.SUPPRESS if sub else value
    parser.add_argument("--repo", default=d(None), help="repository folder (default: the folder of syncer.py)")
    parser.add_argument("--remote", default=d("origin"))
    parser.add_argument("--branch", default=d(None), help="remote branch to sync with (default: the current branch's name)")
    parser.add_argument("--ignore-watcher", action="store_true", default=d(False), help="do not stop for a running ingest_watcher.py")
    parser.add_argument("--dry-run", action="store_true", default=d(False), help="show what would happen, change nothing")
    parser.add_argument("--yes", "-y", action="store_true", default=d(False), help="auto-confirm questions (never pulls newer cloud changes by itself)")
    parser.add_argument("--merge", action="store_true", default=d(False), help="pull: merge instead of rebasing local commits")
    parser.add_argument("--cloud-wins", action="store_true", default=d(False), help="pull: on conflicting hunks between local commits and the cloud, take the cloud")
    parser.add_argument("-m", "--message", default=d(None), help="push: commit message")
    parser.add_argument("--pull-first", action="store_true", default=d(False), help="push: pull newer cloud changes automatically, then upload")
    parser.add_argument("--no-commit", action="store_true", default=d(False), help="push: only push existing commits, do not commit local edits")
    parser.add_argument("--allow-main", action="store_true", default=d(False), help="push: allow pushing to main/master (redeploys production)")
    parser.add_argument("--max-deletions", type=int, default=d(25))
    parser.add_argument("--allow-mass-delete", action="store_true", default=d(False))
    parser.add_argument("--skip-secret-scan", action="store_true", default=d(False))


def build_parser():
    p = argparse.ArgumentParser(description="Safe git sync between your laptop and the cloud branch.")
    add_common(p)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name, helptxt in (("status", "show position vs the cloud"), ("pull", "download"), ("down", "alias of pull"),
                          ("push", "upload"), ("up", "alias of push"), ("sync", "pull then push")):
        add_common(sub.add_parser(name, help=helptxt), sub=True)
    return p


def main(argv=None):
    global ROOT
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
        sys.stderr.reconfigure(errors="replace")
    opts = build_parser().parse_args(argv)
    if opts.repo:
        ROOT = os.path.abspath(opts.repo)
    try:
        top = git("rev-parse", "--show-toplevel").out.strip()
        ROOT = os.path.abspath(top) if top else ROOT
        say(f"Repo: {ROOT}")
        fn = {"status": cmd_status, "pull": cmd_pull, "down": cmd_pull, "push": cmd_push, "up": cmd_push, "sync": cmd_sync}[opts.cmd]
        return fn(opts)
    except ConflictAbort as e:
        say(f"CONFLICT: {e}")
        for f in e.files[:20]:
            say(f"  - {f}")
        say("Your files and commits are untouched. Options: `pull --merge`, `pull --cloud-wins`, or resolve by hand.")
        return e.code
    except SyncError as e:
        say(f"{'REFUSED' if e.code == EXIT_REFUSED else 'ERROR'}: {e}")
        return e.code
    except KeyboardInterrupt:
        say("Interrupted. If a pull was running, your local edits are in `git stash list`.")
        return EXIT_ERR


if __name__ == "__main__":
    sys.exit(main())
