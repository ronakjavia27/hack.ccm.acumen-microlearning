#!/usr/bin/env python3
"""Dev-only (Phase 8, steps 2-3): the one-time cutover of the repo's own data to note bundles. Dry run by default.

    python scripts/migrate/cutover.py --bundles migration_work/seeds            # dry run on COPIES (nothing real is written)
    python scripts/migrate/cutover.py --bundles migration_work/seeds --apply    # writes note_bundles/ and the real stores

What it does, in this order (each step prints what it did):
  1. checks: the git tree is clean, the `pre-cutover` tag exists, note_bundles/ does not exist yet, every source bundle
     validates (migrate mode for seeds) and its header uid matches its folder;
  2. copies the bundles into note_bundles/ (--apply) or into a temp dir (dry run);
  3. owner decision: the Solid_Organ_Trauma class-finder widget (a raw `::: html` block) is removed from its topic
     (it moves to the future static calculators page); the bundle goes to rev 1 with a history line;
  4. projects every bundle onto the flashcard / MCQ / pearl stores (project.project_bundles; ids persisted in the bundles);
  5. owner decision: drops the "dangling" legacy items (cards / MCQs / pearls that never joined a note; list from
     migration_work/seeds_report/drop_dangling.json), skipping any item a bundle claimed;
  6. rebuilds the flashcard index (apply only).
The dry run does steps 2-5 on temp copies of everything and prints the same counts. Nothing is committed or pushed here;
`git diff --stat` and the commit are for the owner. No LLM, no network. Rollback: `git reset --hard pre-cutover`.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from acumen_core import config as cfg  # noqa: E402
from acumen_core.note_bundle import ingest, parse, project as pj, validate  # noqa: E402
from acumen_core.note_bundle.store import Store  # noqa: E402

WIDGET_SLUG = "solid-organ-trauma"
DANGLING = os.path.join(ROOT, "migration_work", "seeds_report", "drop_dangling.json")


def git(*a):
    return subprocess.run(["git", "-C", ROOT] + list(a), capture_output=True, text=True).stdout.strip()


def remove_widget(topic):
    """Remove the raw `::: html` block (and one adjoining blank line). Returns (new_text, removed_chars)."""
    i = topic.find("\n::: html")
    if i < 0:
        return topic, 0
    j = topic.index("\n:::", i + 5)
    end = j + 4
    while topic[end:end + 1] == "\n" and topic[end + 1:end + 2] == "\n":
        end += 1
    return topic[:i] + topic[end:], end - i


def drop_dangling(t, ids, claimed_uid_ok=True):
    """Remove the given legacy item ids from the three stores of Targets `t` (never an item carrying bundle_uid)."""
    out = {"cards": 0, "mcqs": 0, "pearls": 0, "skipped_claimed": 0, "missing": 0}
    want = {k: {str(x) for x in ids.get(k, [])} for k in ("cards", "mcqs", "pearls")}
    seen = {k: set() for k in want}
    for base, kind, key in ((t.flashcards_dir, "cards", "cards"), (t.mcqs_dir, "mcqs", "questions")):
        for sysd in sorted(os.listdir(base)):
            d_dir = os.path.join(base, sysd)
            if not os.path.isdir(d_dir):
                continue
            for fn in sorted(os.listdir(d_dir)):
                if not fn.endswith(".json") or fn == "index.json":
                    continue
                p = os.path.join(d_dir, fn)
                d = json.load(open(p, encoding="utf-8"))
                rows, keep = d.get(key) or [], []
                for r in rows:
                    rid = str(r.get("id"))
                    if rid in want[kind]:
                        seen[kind].add(rid)
                        if r.get("bundle_uid") or (r.get("data") or {}).get("bundle_uid"):
                            out["skipped_claimed"] += 1
                            keep.append(r)
                        else:
                            out[kind] += 1
                            continue
                    else:
                        keep.append(r)
                if len(keep) != len(rows):
                    if keep:
                        d[key] = keep
                        if kind == "cards":
                            d["card_count"] = len(keep)
                        pj._atomic_write(p, d)
                    else:
                        os.remove(p)
    pears = json.load(open(t.pearls_path, encoding="utf-8"))
    keep = []
    for r in pears:
        rid = str(r.get("id"))
        if rid in want["pearls"]:
            seen["pearls"].add(rid)
            if r.get("bundle_uid"):
                out["skipped_claimed"] += 1
                keep.append(r)
            else:
                out["pearls"] += 1
        else:
            keep.append(r)
    if len(keep) != len(pears):
        pj._atomic_write(t.pearls_path, keep)
    out["missing"] = sum(len(want[k] - seen[k]) for k in want)
    return out


def run(src, dest_root, t, dry):
    """Steps 2-5 against `dest_root` (bundles) and Targets `t`. Returns a summary dict."""
    summary = {}
    uids = sorted(d for d in os.listdir(src) if os.path.isfile(os.path.join(src, d, "meta.json")))
    os.makedirs(dest_root, exist_ok=True)
    for uid in uids:
        shutil.copytree(os.path.join(src, uid), os.path.join(dest_root, uid))
    store = Store(dest_root)
    summary["bundles"] = len(uids)
    # owner decision: the widget leaves the Solid_Organ_Trauma bundle
    uid = store.find_by_slug(WIDGET_SLUG)
    if uid:
        b = store.load(uid)
        new_topic, n = remove_widget(b["topic"])
        if n:
            topic_out, items_out = ingest._with_headers(new_topic, b["items"], WIDGET_SLUG, uid, b["meta"].get("rev", 0) + 1)
            rep = validate.validate_bundle(topic_out, json.dumps(items_out), mode="migrate")        # content only: the store check would see rev 1 as stale
            if not rep.ok:
                raise SystemExit("widget removal leaves %s invalid: %s" % (WIDGET_SLUG, rep.render()))
            meta = dict(b["meta"])
            meta["rev"] = b["meta"].get("rev", 0) + 1
            store.write(uid, meta, topic_out, items_out, "update", "cutover: class-finder widget moved to the static calculators page")
            summary["widget_removed_chars"] = n
    plans, written = pj.project_bundles(store, uids, t, dry_run=False, persist_ids=True)
    ops = {}
    for p in plans:
        for k, v in p.counts().items():
            for o, c in v.items():
                ops.setdefault(k, {}).setdefault(o, 0)
                ops[k][o] += c
    summary["projection_ops"] = ops
    summary["conflicts"] = sum(len(p.conflicts) for p in plans)
    summary["store_files_written"] = len(written)
    dang = json.load(open(DANGLING, encoding="utf-8"))
    summary["dangling"] = drop_dangling(t, {k: dang.get(k, []) for k in ("cards", "mcqs", "pearls")})
    return summary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bundles", required=True, help="source folder of <uid>/ bundles (e.g. migration_work/seeds)")
    ap.add_argument("--apply", action="store_true", help="write note_bundles/ and the real stores (default: dry run on copies)")
    a = ap.parse_args()
    src = os.path.abspath(a.bundles)
    problems = []
    if a.apply:
        if git("status", "--porcelain"):
            problems.append("git tree is not clean")
        if "pre-cutover" not in git("tag", "--list").split():
            problems.append("tag pre-cutover is missing")
        if os.path.exists(cfg.NOTE_BUNDLES_DIR):
            problems.append("%s already exists" % cfg.NOTE_BUNDLES_DIR)
    sstore = Store(src)
    metas = sstore.scan()
    if not metas:
        problems.append("no bundles in %s" % src)
    for m in metas:
        b = sstore.load(m["uid"])
        mode = "migrate" if m.get("seed") else "ingest"
        rep = validate.validate_bundle(b["topic"], json.dumps(b["items"]), mode=mode)
        if not rep.ok:
            problems.append("%s invalid: %s" % (m["slug"], ", ".join(rep.codes())))
    if problems:
        print("REFUSED:\n  " + "\n  ".join(problems))
        return 1
    if a.apply:
        summary = run(src, cfg.NOTE_BUNDLES_DIR, pj.real_targets(), False)
        from acumen_core.flashcards import rebuild_flashcards_index
        rebuild_flashcards_index()
        print("APPLIED to the real repo (uncommitted):")
    else:
        with tempfile.TemporaryDirectory() as tmp:
            t = pj.Targets(os.path.join(tmp, "flashcards"), os.path.join(tmp, "mcqs"), os.path.join(tmp, "pearls.json"))
            shutil.copytree(cfg.FLASHCARDS_DIR, t.flashcards_dir)
            shutil.copytree(os.path.join(cfg.OUTPUT_DIR, "mcqs"), t.mcqs_dir)
            shutil.copy(cfg.PEARLS_JSON, t.pearls_path)
            summary = run(src, os.path.join(tmp, "note_bundles"), t, True)
        print("DRY RUN (copies only, nothing real written):")
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
