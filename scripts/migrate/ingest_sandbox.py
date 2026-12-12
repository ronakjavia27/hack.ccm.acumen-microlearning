#!/usr/bin/env python3
"""Dev-only (Phase 6 gate G6): ingest scenarios on a throw-away store, projection targets and drop folder.

    python scripts/migrate/ingest_sandbox.py

Uses the two worked examples of the chat skill as input and `acumen_core.note_bundle.ingest.ingest_pair` as the unit
under test (the watcher only adds scanning, stability, the ledger and git). Everything lives in a temp dir; the
repo's stores, ledgers and logs are never touched. No LLM, no network. Exit 1 on any failed expectation.
"""
import copy
import glob
import json
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from acumen_core.note_bundle import ingest as ing, parse, project as pj  # noqa: E402
from acumen_core.note_bundle.store import Store, canonical_items  # noqa: E402

EX = os.path.join(ROOT, ".claude", "skills", "hackccm-note-bundle", "examples")
BAD, RAN = [], [0]


def check(cond, msg):
    RAN[0] += 1
    if not cond:
        BAD.append(msg)
        print("FAIL:", msg)


def example(name):
    d = os.path.join(EX, name)
    return open(os.path.join(d, "topic.md"), encoding="utf-8").read(), open(os.path.join(d, "items.json"), encoding="utf-8").read()


class Sandbox:
    def __init__(self, tmp):
        self.tmp = tmp
        self.drop = os.path.join(tmp, "drop")
        os.makedirs(self.drop)
        self.store = Store(os.path.join(tmp, "note_bundles"))
        self.t = pj.Targets(os.path.join(tmp, "flashcards"), os.path.join(tmp, "mcqs"), os.path.join(tmp, "pearls.json"))
        os.makedirs(self.t.flashcards_dir)
        os.makedirs(self.t.mcqs_dir)
        json.dump([], open(self.t.pearls_path, "w"))

    def drop_pair(self, slug, topic, items, newline="\n", bom=False, topic_name=None):
        for suffix, text in ((".topic.md", topic), (".items.json", items)):
            if suffix == ".topic.md" and topic is None:
                continue
            if suffix == ".items.json" and items is None:
                continue
            raw = (text.replace("\n", newline) if newline != "\n" else text)
            data = ("﻿" + raw if bom else raw).encode("utf-8")
            with open(os.path.join(self.drop, slug + suffix), "wb") as f:
                f.write(data)

    def clear(self):
        for p in glob.glob(os.path.join(self.drop, "*")):
            os.remove(p)

    def run(self, slug, **kw):
        ent = ing.scan(self.drop).get(slug)
        return ing.ingest_pair(ent, self.store, self.t, **kw)

    def counts(self):
        c = sum(len(json.load(open(p))["cards"]) for p in glob.glob(os.path.join(self.t.flashcards_dir, "*", "*.json")))
        q = sum(len(json.load(open(p))["questions"]) for p in glob.glob(os.path.join(self.t.mcqs_dir, "*", "*.json")))
        return c, q, len(json.load(open(self.t.pearls_path)))


def main():
    topic, items = example("abga-in-icu")
    slug = parse.parse_header(topic.split("\n", 1)[0])["slug"]
    with tempfile.TemporaryDirectory() as tmp:
        sb = Sandbox(tmp)
        # 1 new topic
        sb.drop_pair(slug, topic, items)
        o = sb.run(slug)
        check(o.action == "new" and o.uid and o.rev == 0, "new: %r" % o)
        b = sb.store.load(o.uid)
        check(b and b["meta"]["slug"] == slug and b["topic"].startswith("<!-- hcm-bundle: %s | uid: %s | rev: 0" % (slug, o.uid)), "new: headers carry the new uid")
        check(all(x.get("id") for k in ("cards", "mcqs", "pearls") for x in b["items"][k] if k != "cards" or x.get("deck") is not False), "new: ids assigned to every projected item")
        c, q, p = sb.counts()
        check(c > 0 and q == len(b["items"]["mcqs"]) and p == len(b["items"]["pearls"]), "new: projected %s" % ((c, q, p),))
        # 2 identical re-drop (uid still "-"): no-op, no E-SLUG
        before = (sb.counts(), json.dumps(b["meta"], sort_keys=True))
        o2 = sb.run(slug)
        check(o2.action == "noop", "re-drop identical: %r" % o2)
        check((sb.counts(), json.dumps(sb.store.load(o.uid)["meta"], sort_keys=True)) == before, "re-drop identical: nothing changed")
        # 3 topic edit via an exported pair (stored files carry uid + rev)
        b = sb.store.load(o.uid)
        et = b["topic"].replace("\n## ", "\n\nAn added sentence that no item cites.\n\n## ", 1) if False else b["topic"]
        marker = "\n## "
        first = et.index(marker, et.index(marker) + 1)
        et = et[:first].rstrip("\n") + "\n\nAn added closing sentence that no item cites.\n" + et[first:]
        sb.clear()
        sb.drop_pair(slug, et, canonical_items(b["items"]))
        o3 = sb.run(slug)
        check(o3.action in ("update", "topic-only") and o3.rev == 1, "topic edit (both files): %r %s" % (o3, o3.report.render() if o3.report else ""))
        # 4 items-only update (lone items.json, uid + rev 1)
        b = sb.store.load(o.uid)
        it = copy.deepcopy(b["items"])
        it["pearls"][0]["text"] = it["pearls"][0]["text"] + " (reworded)"
        sb.clear()
        sb.drop_pair(slug, None, canonical_items(it))
        o4 = sb.run(slug)
        check(o4.action == "items-only" and o4.rev == 2, "items-only: %r %s" % (o4, o4.report.render() if o4.report else o4.message))
        check(sb.store.load(o.uid)["topic"].split("\n", 1)[0].endswith("rev: 2 | dialect: 1 -->"), "items-only: topic header rev bumped")
        # 5 topic-only update (lone topic.md, uid + rev 2)
        b = sb.store.load(o.uid)
        et2 = b["topic"]
        first = et2.index(marker, et2.index(marker) + 1)
        et2 = et2[:first].rstrip("\n") + "\n\nA second closing sentence.\n" + et2[first:]
        sb.clear()
        sb.drop_pair(slug, et2, None)
        o5 = sb.run(slug)
        check(o5.action == "topic-only" and o5.rev == 3, "topic-only: %r %s" % (o5, o5.report.render() if o5.report else o5.message))
        # 6 stale rev: an old export is rejected
        sb.clear()
        sb.drop_pair(slug, b["topic"], canonical_items(b["items"]))          # rev 2 files, stored rev is 3
        o6 = sb.run(slug)
        check(o6.action == "reject" and "E-STALE" in (o6.message or ""), "stale rev: %r" % o6)
        # 7 half pair, no uid: waits
        topic2, items2 = example("mechanical-circulatory-support-icu")
        slug2 = parse.parse_header(topic2.split("\n", 1)[0])["slug"]
        sb.clear()
        sb.drop_pair(slug2, topic2, None)
        o7 = sb.run(slug2)
        check(o7.action == "wait", "half pair waits: %r" % o7)
        check(sb.store.find_by_slug(slug2) is None and sb.counts()[1] == len(sb.store.load(o.uid)["items"]["mcqs"]), "half pair: nothing written")
        sb.drop_pair(slug2, topic2, items2)                                   # partner arrives
        o7b = sb.run(slug2)
        check(o7b.action == "new", "half pair, partner arrives: %r" % o7b)
        # 8 duplicate slug with different content
        sb.clear()
        t8 = topic.replace("\n## ", "\n\nDifferent text.\n\n## ", 1)
        sb.drop_pair(slug, t8, items)
        o8 = sb.run(slug)
        check(o8.action == "reject" and "E-SLUG" in o8.message, "duplicate slug: %r" % o8)
        # 9 unknown uid
        t9 = topic.replace("uid: -", "uid: zzzz9999", 1)
        i9 = json.loads(items)
        i9["uid"] = "zzzz9999"
        sb.clear()
        sb.drop_pair(slug + "-x", t9.replace(slug, slug + "-x", 1), json.dumps(dict(i9, _bundle=slug + "-x")))
        o9 = sb.run(slug + "-x")
        check(o9.action in ("reject", "wait") and (o9.action == "wait" or "E-UID-UNKNOWN" in o9.message), "unknown uid: %r" % o9)
        # 10 BOM + CRLF
        slug3 = slug + "-crlf"
        sb.clear()
        sb.drop_pair(slug3, topic.replace(slug, slug3, 1), json.dumps(dict(json.loads(items), _bundle=slug3)), newline="\r\n", bom=True)
        o10 = sb.run(slug3)
        check(o10.action == "new", "BOM+CRLF: %r %s" % (o10, o10.report.render() if o10.report else ""))
        check("\r" not in sb.store.load(o10.uid)["topic"] and not sb.store.load(o10.uid)["topic"].startswith("﻿"), "BOM+CRLF: stored normalised")
        # 11 evidence mismatch
        slug4 = slug + "-ev"
        bad = json.loads(items)
        bad["_bundle"] = slug4
        bad["mcqs"][0]["evidence"] = "This sentence does not occur anywhere in the topic text at all."
        sb.clear()
        sb.drop_pair(slug4, topic.replace(slug, slug4, 1), json.dumps(bad))
        o11 = sb.run(slug4)
        check(o11.action == "reject" and "E-EVIDENCE" in o11.message, "evidence mismatch: %r" % o11)
        check(sb.store.find_by_slug(slug4) is None, "evidence mismatch: store untouched")
        text = ing.reject_report(slug4, o11.report)
        check("E-EVIDENCE" in text and "Paste this" in text, "reject report names the code")
        # 12 option-length violation
        bad = json.loads(items)
        bad["_bundle"] = slug4
        bad["mcqs"][0]["options"][0]["text"] = "x" * 140
        sb.clear()
        sb.drop_pair(slug4, topic.replace(slug, slug4, 1), json.dumps(bad))
        o12 = sb.run(slug4)
        check(o12.action == "reject" and "E-MCQ-LEN" in o12.message, "option length: %r" % o12)
        # 13 churn guard on update, with and without --allow-churn
        b = sb.store.load(o.uid)
        it = copy.deepcopy(b["items"])
        n_p = len(it["pearls"])
        it["pearls"] = it["pearls"][:8]                       # more than 30% of the pearls dropped, 8 left (the minimum)
        sb.clear()
        sb.drop_pair(slug, b["topic"], canonical_items(it))
        o13 = sb.run(slug)
        check(o13.action == "reject" and "E-CHURN" in o13.message, "churn refused: %r" % o13)
        o13b = sb.run(slug, allow_churn=1.0)
        check(o13b.action in ("update", "items-only") and len(sb.store.load(o.uid)["items"]["pearls"]) == 8 and n_p > 11, "churn allowed: %r %s" % (o13b, o13b.message))
        # 14 failure then fix-and-retry (same slug)
        sb.clear()
        sb.drop_pair(slug4, topic.replace(slug, slug4, 1), json.dumps(dict(bad, mcqs=json.loads(items)["mcqs"])))
        ok_items = json.loads(items)
        ok_items["_bundle"] = slug4
        sb.drop_pair(slug4, topic.replace(slug, slug4, 1), json.dumps(ok_items))
        o14 = sb.run(slug4)
        check(o14.action == "new", "fix and retry: %r" % o14)
        # 15 kill mid-write: bundle written, projection not
        slug5 = slug2 + "-kill"
        t5 = topic2.replace(slug2, slug5, 1)
        i5 = json.loads(items2)
        i5["_bundle"] = slug5
        sb.clear()
        sb.drop_pair(slug5, t5, json.dumps(i5))
        real_apply = pj.apply_state
        pj.apply_state = lambda st: (_ for _ in ()).throw(RuntimeError("simulated crash after the bundle was written"))
        try:
            crashed = False
            try:
                sb.run(slug5)
            except RuntimeError:
                crashed = True
        finally:
            pj.apply_state = real_apply
        uid5 = sb.store.find_by_slug(slug5)
        check(crashed and uid5, "kill: bundle written before the simulated crash")
        check(not [x for x in os.listdir(sb.store.root) if x.startswith(".")], "kill: no temp/old folders left in the store")
        q_before = sb.counts()[1]
        o15 = sb.run(slug5)
        check(o15.action == "reproject", "kill: next run completes the projection: %r" % o15)
        check(sb.counts()[1] == q_before + len(i5["mcqs"]), "kill: MCQs projected after recovery")
        o15b = sb.run(slug5)
        check(o15b.action == "noop", "kill: third run is a no-op: %r" % o15b)
        # 16 two bundles in one batch
        sb.clear()
        sb.drop_pair(slug2 + "-b1", topic2.replace(slug2, slug2 + "-b1", 1), json.dumps(dict(json.loads(items2), _bundle=slug2 + "-b1")))
        sb.drop_pair(slug + "-b2", topic.replace(slug, slug + "-b2", 1), json.dumps(dict(json.loads(items), _bundle=slug + "-b2")))
        pairs = ing.scan(sb.drop)
        outs = [ing.ingest_pair(pairs[k], sb.store, sb.t) for k in sorted(pairs)]
        check([x.action for x in outs] == ["new", "new"] and len({x.uid for x in outs}) == 2, "two bundles in one batch: %r" % outs)
        # 17 duplicate files for one slug
        shutil_dir = os.path.join(sb.drop, "sub")
        os.makedirs(shutil_dir)
        with open(os.path.join(shutil_dir, slug + "-b2.topic.md"), "w") as f:
            f.write(topic.replace(slug, slug + "-b2", 1))
        o17 = ing.ingest_pair(ing.scan(sb.drop)[slug + "-b2"], sb.store, sb.t)
        check(o17.action == "reject" and "duplicate" in o17.message, "duplicate files: %r" % o17)
    print("%d checks, %d failed" % (RAN[0], len(BAD)))
    print("RESULT:", "FAIL" if BAD else "OK")
    sys.exit(1 if BAD else 0)


if __name__ == "__main__":
    main()
