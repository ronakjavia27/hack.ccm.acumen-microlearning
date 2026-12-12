#!/usr/bin/env python3
"""Dev-only (Phase 6 gate G6, steps 1-2): projection invariance and scenario checks, on COPIES of the stores.

    python scripts/migrate/project_check.py [--bundles migration_work/seeds] [--strict-seeds]

1. Invariance: copy output_files/flashcards, output_files/mcqs and pearls.json to a temp dir, project every bundle
   in --bundles onto the copy, and compare with the originals item by item. For SEED bundles the only allowed
   changes are the additive stamps (bundle_uid/key/bundle_sha, data.legacy_source, source -> "bundle") and the
   note-reference rewrite of items that still point at a note retired into the survivor; ids, text, placement and
   counts must not change. Prints a table; exit 1 on any violation.
2. Idempotency: a second projection yields zero operations and zero written files.
3. Scenarios: console-edited item is held, rejected MCQ stays rejected, items owned by nobody are untouched,
   items dropped from the bundle are removed (owned only), ids are assigned (uuid / next pearl id), E-CHURN refusal.
The real stores are only read; nothing is written outside the temp dir. No LLM, no network.
"""
import argparse
import copy
import json
import os
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from acumen_core import config as cfg  # noqa: E402
from acumen_core.note_bundle import project as pj  # noqa: E402
from acumen_core.note_bundle.store import Store  # noqa: E402

BAD = []


def fail(msg):
    BAD.append(msg)
    print("FAIL:", msg)


def snapshot(t):
    """{kind: {id: (relative file, item)}} for a Targets."""
    out = {"cards": {}, "mcqs": {}, "pearls": {}}
    for base, kind, key in ((t.flashcards_dir, "cards", "cards"), (t.mcqs_dir, "mcqs", "questions")):
        for sysd in sorted(os.listdir(base)):
            for fn in sorted(os.listdir(os.path.join(base, sysd))):
                if fn.endswith(".json"):
                    d = json.load(open(os.path.join(base, sysd, fn), encoding="utf-8"))
                    for it in d.get(key) or []:
                        out[kind][it["id"]] = (sysd + "/" + fn, it)
    for p in json.load(open(t.pearls_path, encoding="utf-8")):
        out["pearls"][str(p["id"])] = ("pearls.json", p)
    return out


def temp_targets(tmp):
    os.makedirs(tmp, exist_ok=True)
    shutil.copytree(cfg.FLASHCARDS_DIR, os.path.join(tmp, "flashcards"))
    shutil.copytree(os.path.join(cfg.OUTPUT_DIR, "mcqs"), os.path.join(tmp, "mcqs"))
    shutil.copy(cfg.PEARLS_JSON, os.path.join(tmp, "pearls.json"))
    return pj.Targets(os.path.join(tmp, "flashcards"), os.path.join(tmp, "mcqs"), os.path.join(tmp, "pearls.json"))


def diff_item(kind, a, b):
    """Changed top-level keys (and data/source sub-keys) between two items."""
    ch = set()
    for k in set(a) | set(b):
        if a.get(k) != b.get(k):
            if k in ("data", "source") and isinstance(a.get(k), dict) and isinstance(b.get(k), dict):
                for s in set(a[k]) | set(b[k]):
                    if a[k].get(s) != b[k].get(s):
                        ch.add("%s.%s" % (k, s))
            else:
                ch.add(k)
    return ch


ALLOWED_SEED = {
    "cards": {"data.bundle_uid", "data.key", "data.bundle_sha", "data.legacy_source", "source", "source_file", "updated_at"},
    "mcqs": {"bundle_uid", "key", "bundle_sha", "source.ref"},
    "pearls": {"bundle_uid", "key", "bundle_sha", "file_name"},
}


def invariance(bundles_dir, strict):
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copytree(os.path.abspath(bundles_dir), os.path.join(tmp, "bundles"))   # ids are written back into the bundle copies
        store = Store(os.path.join(tmp, "bundles"))
        uids = [m["uid"] for m in store.scan()]
        t = temp_targets(os.path.join(tmp, "stores"))
        before = snapshot(t)
        plans, written = pj.project_bundles(store, uids, t, dry_run=False, persist_ids=True)
        after = snapshot(t)
        print("bundles %d; files written %d" % (len(uids), len(written)))
        for p in plans:
            if p.refused:
                fail("%s refused: %s" % (p.info["slug"], p.refused))
            for c in p.conflicts:
                fail("%s conflict %s" % (p.info["slug"], c))
        table = []
        for kind in ("cards", "mcqs", "pearls"):
            b, a = before[kind], after[kind]
            added, removed = sorted(set(a) - set(b)), sorted(set(b) - set(a))
            moved = [i for i in set(a) & set(b) if a[i][0] != b[i][0]]
            changed = {}
            for i in set(a) & set(b):
                for k in diff_item(kind, b[i][1], a[i][1]):
                    changed[k] = changed.get(k, 0) + 1
            stamped = sum(1 for i in a if (a[i][1].get("data") or {}).get("bundle_uid") or a[i][1].get("bundle_uid"))
            bad = {k: v for k, v in changed.items() if k not in ALLOWED_SEED[kind]}
            if kind == "cards" and "data.tier" in bad:       # adding a missing tier is additive; changing an existing one is not
                n_changed = sum(1 for i in set(a) & set(b) if (b[i][1].get("data") or {}).get("tier") and (b[i][1].get("data") or {}).get("tier") != (a[i][1].get("data") or {}).get("tier"))
                if n_changed:
                    bad["data.tier"] = n_changed
                else:
                    del bad["data.tier"]
            table.append((kind, len(b), len(a), len(added), len(removed), len(moved), stamped, changed, bad))
            if strict:
                if added or removed or moved:
                    fail("%s: added %d removed %d moved %d (seeds must change nothing structural)" % (kind, len(added), len(removed), len(moved)))
                if bad:
                    fail("%s: disallowed field changes %s" % (kind, bad))
        print("%-7s %6s %6s %5s %5s %5s %7s  field changes" % ("kind", "before", "after", "add", "rem", "move", "claimed"))
        for kind, nb, na, ad, rm, mv, stp, ch, bad in table:
            print("%-7s %6d %6d %5d %5d %5d %7d  %s" % (kind, nb, na, ad, rm, mv, stp, dict(sorted(ch.items()))))
        # idempotency
        plans2, written2 = pj.project_bundles(store, uids, t, dry_run=False, persist_ids=True)
        ops2 = sum(len(p.ops) for p in plans2)
        if ops2 or written2:
            fail("second projection not a no-op: %d ops, %d files" % (ops2, len(written2)))
        else:
            print("second projection: 0 ops, 0 files written (idempotent)")
        return uids, store


def scenarios(bundles_dir):
    store = Store(os.path.abspath(bundles_dir))
    metas = [m for m in store.scan() if (m.get("counts") or {}).get("mcqs") and (m.get("counts") or {}).get("pearls")]
    uid = metas[0]["uid"]
    b = store.load(uid)
    with tempfile.TemporaryDirectory() as tmp:
        t = temp_targets(tmp)
        pj.project_bundles(store, [uid], t, dry_run=False, persist_ids=False)

        def run(items, meta=None, **kw):
            st = pj.State(t)
            plan = pj.plan_bundle(st, meta or b["meta"], items, **kw)
            return st, plan

        # 1 console edit is held, then released once the bundle matches
        st = pj.State(t)
        card = next(c for c in b["items"]["cards"] if c.get("deck") is not False)
        p, cur = st.get_card(card["id"])
        cur["back"] = cur["back"] + " (console edit)"
        d = st.card_files[p]
        pj._atomic_write(p, d)
        st2, plan = run(b["items"])
        if not any(c["id"] == card["id"] for c in plan.conflicts):
            fail("console-edited card was not held")
        if any(o["id"] == card["id"] for o in plan.ops):
            fail("console-edited card was overwritten")
        # 2 rejected MCQ never revived
        st = pj.State(t)
        q = b["items"]["mcqs"][0]
        pq, cq = st.get_mcq(q["id"])
        cq["status"] = "rejected"
        cq["stem"] = q["stem"]
        pj._atomic_write(pq, st.mcq_files[pq])
        items = copy.deepcopy(b["items"])
        items["mcqs"][0]["explanation"] = items["mcqs"][0]["explanation"] + " Edited."
        st2, plan = run(items)
        _, after = st2.get_mcq(q["id"])
        if after["status"] != "rejected":
            fail("rejected MCQ status changed to %r" % after["status"])
        # 3 unowned items untouched + new item gets ids + dropped item removed
        items = copy.deepcopy(b["items"])
        dropped = items["pearls"].pop()
        items["pearls"].append({"key": "p-new-test", "id": None, "text": "A new pearl for the projection scenario test.", "topic": "t", "section": items["pearls"][0].get("section"), "evidence": "x"})
        items["mcqs"].append(dict(copy.deepcopy(items["mcqs"][0]), key="q-new-test", id=None))
        items["cards"].append({"key": "c-new-test", "id": None, "front": "New front?", "back": "New back.", "tier": "recall", "deck": True, "tags": []})
        st2, plan = run(items, allow_churn=True)
        kinds = plan.counts()
        if kinds.get("pearls", {}).get("add") != 1 or kinds.get("pearls", {}).get("remove") != 1:
            fail("pearl add/remove not planned: %s" % kinds)
        if kinds.get("mcqs", {}).get("add") != 1 or kinds.get("cards", {}).get("add") != 1:
            fail("mcq/card add not planned: %s" % kinds)
        if not all(x.get("id") for k in ("cards", "mcqs", "pearls") for x in plan.items[k] if x["key"].endswith("new-test")):
            fail("ids not assigned to new items")
        if str(dropped["id"]) in st2.pearl_idx:
            fail("dropped pearl still indexed")
        # 4 churn guard: dropping nearly everything is refused
        items = copy.deepcopy(b["items"])
        items["pearls"], items["mcqs"] = items["pearls"][:1], items["mcqs"][:1]
        st2, plan = run(items)
        if not plan.refused:
            fail("E-CHURN guard did not refuse a mass removal")
        # 5 another bundle's ids are not stolen
        other = next(m for m in store.scan() if m["uid"] != uid)
        ob = store.load(other["uid"])
        items = copy.deepcopy(ob["items"])
        if items["pearls"]:
            items["pearls"][0]["id"] = b["items"]["pearls"][0]["id"]
            st2, plan = run(items, meta=ob["meta"])
            if not any(c["why"].startswith("id owned by bundle") for c in plan.conflicts):
                fail("id owned by another bundle was claimed")
    print("scenarios done")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bundles", default=os.path.join(ROOT, "migration_work", "seeds"))
    ap.add_argument("--no-strict", action="store_true", help="enriched bundles: report changes instead of failing on them")
    a = ap.parse_args()
    invariance(a.bundles, strict=not a.no_strict)
    if not a.no_strict:
        scenarios(a.bundles)
    print("RESULT:", "FAIL (%d)" % len(BAD) if BAD else "OK")
    sys.exit(1 if BAD else 0)


if __name__ == "__main__":
    main()
