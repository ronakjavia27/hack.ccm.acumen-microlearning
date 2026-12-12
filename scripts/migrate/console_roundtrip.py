#!/usr/bin/env python3
"""Dev-only (Phase 7 gate G7): console export -> edit -> drop -> ingest -> portal shows the change -> progress unaffected.

    python scripts/migrate/console_roundtrip.py

Everything runs on a throw-away store, drop folder, projection targets and KV file (acumen_core.kv is pointed at a temp
file; nothing is read from or written to the repo's data, no network, no LLM, no git). The portal is the real
`webapp_redefined` app (TestClient, local dev auto-login) with NOTE_BUNDLES=1. Exit 1 on any failed expectation.
"""
import json
import os
import sys
import tempfile

os.environ["KV_LOCAL"] = "1"
os.environ["NOTE_BUNDLES"] = "1"
os.environ.pop("CONSOLE_TOKEN", None)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
BAD, RAN = [], [0]


def check(cond, msg):
    RAN[0] += 1
    if not cond:
        BAD.append(msg)
        print("FAIL:", msg)


def store_ids(t):
    ids = {"cards": set(), "mcqs": set(), "pearls": set()}
    for dp, _, fns in os.walk(t.flashcards_dir):
        for fn in fns:
            if fn.endswith(".json") and fn != "index.json":
                d = json.load(open(os.path.join(dp, fn)))
                ids["cards"] |= {c["id"] for c in d.get("cards", [])}
    for dp, _, fns in os.walk(t.mcqs_dir):
        for fn in fns:
            if fn.endswith(".json"):
                ids["mcqs"] |= {q["id"] for q in json.load(open(os.path.join(dp, fn))).get("questions", [])}
    ids["pearls"] = {str(p["id"]) for p in json.load(open(t.pearls_path))}
    return ids


def main():
    from pathlib import Path
    from fastapi.testclient import TestClient
    from acumen_core import kv
    from acumen_core.note_bundle import ingest as ing, project as pj
    from acumen_core.note_bundle.store import Store
    ex = os.path.join(ROOT, ".claude", "skills", "hackccm-note-bundle", "examples", "abga-in-icu")
    topic = open(os.path.join(ex, "topic.md"), encoding="utf-8").read()
    items = open(os.path.join(ex, "items.json"), encoding="utf-8").read()
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["NOTE_BUNDLES_DIR"] = os.path.join(tmp, "note_bundles")
        kv._KV_FILE = os.path.join(tmp, "kv.json")
        import webapp_redefined
        import dashboard_app
        from dashboard import storage
        from dashboard.modules import bundles as B
        t = pj.Targets(os.path.join(tmp, "flashcards"), os.path.join(tmp, "mcqs"), os.path.join(tmp, "pearls.json"))
        os.makedirs(t.flashcards_dir)
        os.makedirs(t.mcqs_dir)
        json.dump([], open(t.pearls_path, "w"))
        B._targets = lambda: t
        storage.AUDIT_LOG = Path(tmp) / "audit.log"
        drop = os.path.join(tmp, "drop")
        os.makedirs(drop)
        store = Store(os.environ["NOTE_BUNDLES_DIR"])
        portal, console = TestClient(webapp_redefined.app), TestClient(dashboard_app.app)

        # 1. a note enters through the ingester (chat-skill pair)
        o = ing.ingest_texts("abga-in-icu", topic, items, store, t)
        check(o.ok and o.action == "new", "setup: new note %r" % o)
        uid = o.uid
        ids0 = store_ids(t)
        note = portal.get("/api/redefined/note", params={"id": uid})
        check(note.status_code == 200 and "ROUNDTRIP-MARKER" not in note.json().get("html", ""), "portal serves the note before the edit (%s)" % note.status_code)

        # 2. a reader has progress on it
        card = sorted(ids0["cards"])[0]
        mcq = sorted(ids0["mcqs"])[0]
        r = portal.patch("/api/redefined/progress", json={"notes": {uid: {"p": 60, "r": 1}}, "cards": {card: {"e": 2.5, "i": 6, "d": "2030-01-01", "r": 3, "l": 1}},
                                                          "mcq": {mcq: {"n": 2, "c": 1, "a": "A", "t": 1}}, "last": {"note": uid}})
        check(r.status_code == 200, "progress saved: %s" % r.text[:100])
        prog0 = portal.get("/api/redefined/progress").json()
        check(prog0["notes"].get(uid, {}).get("p") == 60 and card in prog0["cards"] and mcq in prog0["mcq"], "progress is readable before the edit")

        # 3. console: export the pair, edit both files by hand
        ex_ = console.get("/console/api/bundles/%s/export" % uid).json()
        files = {f["name"]: f["text"] for f in ex_["files"]}
        t_name, i_name = "abga-in-icu.topic.md", "abga-in-icu.items.json"
        check(set(files) == {t_name, i_name}, "export gives the two files")
        tt = files[t_name]
        marker = "\n## "
        first = tt.index(marker, tt.index(marker) + 1)
        tt = tt[:first].rstrip("\n") + "\n\nROUNDTRIP-MARKER sentence added by hand.\n" + tt[first:]
        it = json.loads(files[i_name])
        it["pearls"][0]["text"] += " (edited in the round trip)"
        open(os.path.join(drop, t_name), "w", encoding="utf-8").write(tt)
        open(os.path.join(drop, i_name), "w", encoding="utf-8").write(json.dumps(it, ensure_ascii=False, indent=1))

        # 4. the drop folder is ingested
        ent = ing.scan(drop)["abga-in-icu"]
        o2 = ing.ingest_pair(ent, store, t)
        check(o2.ok and o2.action == "update" and o2.rev == 1 and o2.uid == uid, "ingest of the edited pair: %r %s" % (o2, o2.report.render() if o2.report else ""))

        # 5. the portal shows the change and the reader's progress is untouched
        note = portal.get("/api/redefined/note", params={"id": uid})
        check(note.status_code == 200 and "ROUNDTRIP-MARKER sentence added by hand." in note.json().get("html", ""), "portal note shows the edit")
        prog1 = portal.get("/api/redefined/progress").json()
        check(prog1 == prog0, "progress is identical after the edit")
        ids1 = store_ids(t)
        check(ids1 == ids0, "no card / MCQ / pearl id changed (progress keys and reports still resolve)")
        check(any("(edited in the round trip)" in p.get("pearl", p.get("text", "")) for p in json.load(open(t.pearls_path))), "the pearl edit reached the pearl store")

        # 6. the console sees the new revision and its history
        g = console.get("/console/api/bundles/%s" % uid).json()
        check(g["meta"]["rev"] == 1 and len(g["history"]) >= 2 and g["projection"]["ops"] == 0, "console shows rev 1, history, clean projection")

        # 7. and the reverse: a console save shows in the portal too
        it2 = json.loads(g["items"])
        it2["pearls"][1]["text"] += " (console save)"
        s = console.put("/console/api/bundles/%s" % uid, json={"items": json.dumps(it2), "rev": 1})
        check(s.status_code == 200 and s.json()["rev"] == 2, "console save: %s" % s.text[:160])
        check(portal.get("/api/redefined/progress").json() == prog0, "progress identical after the console save")
        check(store_ids(t) == ids0, "ids unchanged after the console save")
    print("%d checks, %d failed" % (RAN[0], len(BAD)))
    return 1 if BAD else 0


if __name__ == "__main__":
    sys.exit(main())
