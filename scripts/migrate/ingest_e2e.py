#!/usr/bin/env python3
"""Dev-only (Phase 6 gate G6): end-to-end run of `ingest_watcher.py` on bundle pairs, in a SEPARATE git worktree.

    python scripts/migrate/ingest_e2e.py [--keep]

Creates a detached worktree of HEAD in a temp dir, overlays this tree's uncommitted changes, points DROP_FOLDER at a
temp folder and runs the real watcher (`once --no-push`, `status`, `retry`, `watch`) as subprocesses. The real
working tree, its stores, ledger and logs are never touched (a before/after `git status` hash proves it). No LLM,
no network, no push. Exit 1 on any failed expectation.
"""
import hashlib
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EX = os.path.join(ROOT, ".claude", "skills", "hackccm-note-bundle", "examples")
BAD = []
N = [0]


def check(cond, msg):
    N[0] += 1
    if not cond:
        BAD.append(msg)
        print("FAIL:", msg)


def sh(*cmd, cwd=ROOT, env=None, timeout=300):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env=env, timeout=timeout)


def tree_hash():
    r = sh("git", "status", "--porcelain")
    h = hashlib.sha256(r.stdout.encode())
    for line in sorted(r.stdout.splitlines()):
        p = os.path.join(ROOT, line[3:].strip().strip('"'))
        if os.path.isfile(p):
            h.update(open(p, "rb").read())
    return h.hexdigest()


def main():
    keep = "--keep" in sys.argv
    before = tree_hash()
    tmp = tempfile.mkdtemp(prefix="ingest_e2e_")
    wt = os.path.join(tmp, "wt")
    drop = os.path.join(tmp, "drop")
    os.makedirs(drop)
    try:
        r = sh("git", "worktree", "add", "--detach", wt, "HEAD")
        check(r.returncode == 0, "worktree: " + r.stderr[:200])
        # overlay uncommitted changes (modified + untracked) so the worktree runs the code under test
        for line in sh("git", "status", "--porcelain").stdout.splitlines():
            rel = line[3:].strip().strip('"')
            src = os.path.join(ROOT, rel)
            if os.path.isfile(src):
                os.makedirs(os.path.dirname(os.path.join(wt, rel)), exist_ok=True)
                shutil.copy2(src, os.path.join(wt, rel))
        shutil.rmtree(os.path.join(wt, "note_bundles"), ignore_errors=True)   # since the Phase 8 cutover the repo ships 72 bundles; these checks need an empty bundle store
        env = dict(os.environ, DROP_FOLDER=drop, INGEST_MODE="both", KV_LOCAL="1", PYTHONIOENCODING="utf-8",
                   INGEST_AUTO_PUSH="0", GIT_TERMINAL_PROMPT="0")
        env.pop("NOTE_BUNDLES_DIR", None)
        env.pop("NOTE_BUNDLES", None)

        def watcher(*args, timeout=300):
            return sh(sys.executable, "ingest_watcher.py", *args, cwd=wt, env=env, timeout=timeout)

        def wt_status():
            """store-related changes only (quarantine copies and error logs are expected side effects of a reject)"""
            lines = sh("git", "status", "--porcelain", cwd=wt).stdout.splitlines()
            return "\n".join(l for l in lines if any(k in l for k in ("note_bundles", "output_files", "pearls.json", "mcq_ledger", "flashcards")))

        topic = open(os.path.join(EX, "abga-in-icu", "topic.md"), encoding="utf-8").read()
        items = open(os.path.join(EX, "abga-in-icu", "items.json"), encoding="utf-8").read()
        slug = "abga-in-icu"
        T, I = os.path.join(drop, slug + ".topic.md"), os.path.join(drop, slug + ".items.json")

        r = watcher("status")
        check(r.returncode == 0 and "INGEST_MODE=both" in r.stdout and "bundles in store: 0" in r.stdout, "status on an empty folder: " + r.stdout[-300:] + r.stderr[-300:])
        r = watcher("once", "--no-push")
        check(r.returncode == 0 and "Nothing to do" in r.stdout, "empty folder: " + r.stdout[-200:])

        # B: new pair
        open(T, "w", encoding="utf-8", newline="\n").write(topic)
        open(I, "w", encoding="utf-8", newline="\n").write(items)
        r = watcher("status")
        check("Pending drops: 0" in r.stdout and "Bundle drops: 1 pair(s)" in r.stdout and "%s: pending" % slug in r.stdout, "status: topic.md is not a legacy drop: " + r.stdout[-400:])
        r = watcher("once", "--no-push", "--dry-run")
        check(r.returncode == 0 and "would new" in r.stdout and not os.path.isdir(os.path.join(wt, "note_bundles")), "dry run writes nothing: " + r.stdout[-300:] + r.stderr[-300:])
        r = watcher("once", "--no-push")
        check(r.returncode == 0 and "[OK] bundle %s" % slug in r.stdout, "new pair: " + r.stdout[-400:] + r.stderr[-400:])
        st = wt_status()
        check("note_bundles/" in st and "pearls.json" in st and "output_files/mcqs/" in st and "output_files/flashcards/" in st, "stores changed in the worktree: " + st[:300])
        uid = [d for d in os.listdir(os.path.join(wt, "note_bundles")) if not d.startswith(".")][0]
        meta = json.load(open(os.path.join(wt, "note_bundles", uid, "meta.json")))
        check(meta["slug"] == slug and meta["rev"] == 0, "meta written")
        led = json.load(open(os.path.join(wt, "ingest_ledger.json")))
        check(led["bundle:" + slug]["steps"] == {"validate": "ok", "write": "ok", "project": "ok"}, "ledger entry")
        check(os.path.exists(T) and os.path.exists(I), "dropped files kept (no push yet)")

        # C: nothing to do
        snap = wt_status()
        r = watcher("once", "--no-push")
        check("Nothing to do" in r.stdout and wt_status() == snap, "second run is a no-op: " + r.stdout[-200:])
        r = watcher("once", "--no-push", "--force")
        check(r.returncode == 0 and wt_status() == snap, "forced re-run of an identical pair changes nothing: " + r.stdout[-300:])

        # E: a bad pair is rejected, nothing written, then fixed
        slug2 = "abga-in-icu-two"
        t2 = topic.replace(slug, slug2, 1)
        bad = json.loads(items)
        bad["_bundle"] = slug2
        bad["mcqs"][0]["evidence"] = "This sentence does not occur anywhere in the topic text at all."
        T2, I2 = os.path.join(drop, slug2 + ".topic.md"), os.path.join(drop, slug2 + ".items.json")
        open(T2, "w", encoding="utf-8", newline="\n").write(t2)
        open(I2, "w", encoding="utf-8", newline="\n").write(json.dumps(bad))
        snap = wt_status()
        r = watcher("once", "--no-push")
        check(r.returncode == 1 and "rejected" in r.stdout, "bad pair rejected: " + r.stdout[-300:])
        rj = os.path.join(drop, slug2 + ".reject.txt")
        check(os.path.isfile(rj) and "E-EVIDENCE" in open(rj, encoding="utf-8").read(), "reject file written")
        check(wt_status() == snap, "rejected pair wrote nothing to the store")
        r = watcher("once", "--no-push")
        check("Nothing to do" in r.stdout, "same bad content is not retried: " + r.stdout[-200:])
        good = json.loads(items)
        good["_bundle"] = slug2
        open(I2, "w", encoding="utf-8", newline="\n").write(json.dumps(good))
        r = watcher("once", "--no-push")
        check(r.returncode == 0 and "[OK] bundle %s" % slug2 in r.stdout and not os.path.exists(rj), "fixed pair ingested, reject file removed: " + r.stdout[-300:])
        r = watcher("retry", "--no-push")
        check(r.returncode == 0, "retry runs: " + r.stdout[-200:])

        # F: half pair waits, then the partner arrives
        slug3 = "abga-in-icu-three"
        T3, I3 = os.path.join(drop, slug3 + ".topic.md"), os.path.join(drop, slug3 + ".items.json")
        open(T3, "w", encoding="utf-8", newline="\n").write(topic.replace(slug, slug3, 1))
        snap = wt_status()
        r = watcher("once", "--no-push")
        check(r.returncode == 0 and "waiting" in r.stdout.lower() and wt_status() == snap, "half pair waits, nothing written: " + r.stdout[-300:])
        i3 = json.loads(items)
        i3["_bundle"] = slug3
        open(I3, "w", encoding="utf-8", newline="\n").write(json.dumps(i3))
        r = watcher("once", "--no-push")
        check(r.returncode == 0 and "[OK] bundle %s" % slug3 in r.stdout, "partner arrives: " + r.stdout[-300:])

        # J: watch mode picks a new pair up and keeps running until interrupted
        slug4 = "abga-in-icu-four"
        p = subprocess.Popen([sys.executable, "ingest_watcher.py", "watch", "--no-push", "--no-preflight"], cwd=wt, env=env,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        try:
            time.sleep(4)
            i4 = json.loads(items)
            i4["_bundle"] = slug4
            open(os.path.join(drop, slug4 + ".items.json"), "w", encoding="utf-8", newline="\n").write(json.dumps(i4))
            open(os.path.join(drop, slug4 + ".topic.md"), "w", encoding="utf-8", newline="\n").write(topic.replace(slug, slug4, 1))
            deadline = time.time() + 60
            led = {}
            while time.time() < deadline:
                time.sleep(2)
                try:
                    led = json.load(open(os.path.join(wt, "ingest_ledger.json")))
                except (OSError, ValueError):
                    continue
                if led.get("bundle:" + slug4, {}).get("steps", {}).get("project") == "ok":
                    break
            check(led.get("bundle:" + slug4, {}).get("steps", {}).get("project") == "ok", "watch mode ingested a new pair")
            check(p.poll() is None, "watcher still running")
        finally:
            p.send_signal(signal.SIGINT)
            try:
                out = p.communicate(timeout=30)[0]
            except subprocess.TimeoutExpired:
                p.kill()
                out = p.communicate()[0]
        check("Watching" in out, "watch banner")
        check(len(os.listdir(os.path.join(wt, "note_bundles"))) == 4, "four bundles in the worktree store")
        check(not [x for x in os.listdir(os.path.join(wt, "note_bundles")) if x.startswith(".")], "no temp folders in the store")
        # pearl ids are unique across the four notes
        pearls = json.load(open(os.path.join(wt, "pearls.json")))
        ids = [str(x["id"]) for x in pearls]
        check(len(ids) == len(set(ids)), "pearl ids unique after four ingests")
    finally:
        if not keep:
            sh("git", "worktree", "remove", "--force", wt)
            shutil.rmtree(tmp, ignore_errors=True)
        else:
            print("kept", tmp)
        sh("git", "worktree", "prune")
    check(tree_hash() == before, "the real working tree is untouched by the sandbox run")
    print("%d checks, %d failed" % (N[0], len(BAD)))
    print("RESULT:", "FAIL" if BAD else "OK")
    sys.exit(1 if BAD else 0)


if __name__ == "__main__":
    main()
