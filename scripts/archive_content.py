#!/usr/bin/env python3
"""One-time archive of the migrated note content (docs/NOTE_BUNDLE_ARCHIVE_PLAN.md). Dry run by default.

    python scripts/archive_content.py            # print the plan, change nothing
    python scripts/archive_content.py --apply    # git mv the paths, split pearls.json, tag pre-archive, leave the commit to you

Archived (stream 1 + 1b): note_bundles/, DROP/ (legacy HTML sources), output_files/{Theory MDs, flashcards, mcqs,
flashcards_index.json, related_links.json}, the four legacy ledgers, and the bundle-owned entries of pearls.json.
Kept in place: guideline/paper summaries (output_files/<System>/...), their pearls, trials, calculators, sent_summaries.json.

Paths keep their relative layout under archived_stuff/, so restoring is `git mv` back (or `git revert` of the archive commit).
Refuses to run unless the git tree is clean and archived_stuff/ does not exist yet. No network, no LLM, no KV.
"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEST = "archived_stuff"
MOVES = [
    "note_bundles",
    "DROP",
    "output_files/Theory MDs",
    "output_files/flashcards",
    "output_files/mcqs",
    "output_files/flashcards_index.json",
    "output_files/related_links.json",
    "flashcards_ledger.json",
    "mcq_ledger.json",
    "theory_pearls_ledger.json",
    "links_ledger.json",
]
PEARLS = "pearls.json"
PEARLS_ARCHIVE = "pearls_bundle_owned.json"


def sh(*cmd):
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)


def count_files(rel):
    p = os.path.join(ROOT, rel)
    if os.path.isfile(p):
        return 1
    return sum(len(fs) for _, _, fs in os.walk(p))


def main():
    apply = "--apply" in sys.argv
    problems = []
    if sh("git", "status", "--porcelain").stdout.strip():
        problems.append("git tree is not clean: commit or stash first")
    if os.path.exists(os.path.join(ROOT, DEST)):
        problems.append("%s/ already exists: the archive was already made" % DEST)
    missing = [m for m in MOVES if not os.path.exists(os.path.join(ROOT, m))]
    if missing:
        problems.append("missing paths: %s" % ", ".join(missing))
    raw = json.load(open(os.path.join(ROOT, PEARLS), encoding="utf-8"))
    owned = [p for p in raw if isinstance(p, dict) and p.get("bundle_uid")]
    kept = [p for p in raw if not (isinstance(p, dict) and p.get("bundle_uid"))]
    print("Archive plan (%s):" % ("APPLY" if apply else "dry run"))
    for m in MOVES:
        if os.path.exists(os.path.join(ROOT, m)):
            print("  git mv %-42s -> %s/%s   (%d files)" % (m, DEST, m, count_files(m)))
    print("  %s: %d bundle-owned pearls -> %s/%s; %d others stay" % (PEARLS, len(owned), DEST, PEARLS_ARCHIVE, len(kept)))
    print("  note_bundles/ is recreated empty (.gitkeep)")
    if problems:
        print("BLOCKED:")
        for p in problems:
            print("  -", p)
        return 1
    if not apply:
        print("Dry run only. Re-run with --apply.")
        return 0

    tag = sh("git", "tag", "pre-archive")
    if tag.returncode != 0 and "already exists" not in tag.stderr:
        print("tag failed:", tag.stderr)
        return 1
    os.makedirs(os.path.join(ROOT, DEST, "output_files"), exist_ok=True)
    for m in MOVES:
        dst = os.path.join(DEST, m)
        os.makedirs(os.path.dirname(os.path.join(ROOT, dst)), exist_ok=True)
        r = sh("git", "mv", m, dst)
        if r.returncode != 0:
            print("git mv %s failed: %s" % (m, r.stderr))
            return 1
    json.dump(owned, open(os.path.join(ROOT, DEST, PEARLS_ARCHIVE), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    open(os.path.join(ROOT, DEST, PEARLS_ARCHIVE), "a", encoding="utf-8").write("\n")
    tmp = os.path.join(ROOT, PEARLS + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(kept, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, os.path.join(ROOT, PEARLS))
    os.makedirs(os.path.join(ROOT, "note_bundles"), exist_ok=True)
    open(os.path.join(ROOT, "note_bundles", ".gitkeep"), "w").close()
    after = json.load(open(os.path.join(ROOT, PEARLS), encoding="utf-8"))
    assert len(after) == len(kept) and len(after) + len(owned) == len(raw)
    print("Done: moved %d paths, pearls.json %d -> %d. Tagged pre-archive (local only). Review `git status`, then commit." % (len(MOVES), len(raw), len(after)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
