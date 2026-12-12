#!/usr/bin/env python3
"""Dev-only (Phase 7): console routes for note bundles + the owned-item guards, on a throw-away store.

    KV_LOCAL=1 python scripts/migrate/console_check.py

Drives `dashboard_app` with a TestClient. The bundle store, the projection targets, the console audit log, the theory
folder and the MCQ / pearl stores are all redirected to a temp dir, so the repo is never written and nothing is pushed.
No LLM, no network. Exit 1 on any failed expectation.
"""
import json
import os
import sys
import tempfile
import time

os.environ.setdefault("KV_LOCAL", "1")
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


def main():
    from pathlib import Path
    from fastapi.testclient import TestClient
    from acumen_core.note_bundle import ingest as ing, project as pj
    from acumen_core.note_bundle.store import Store
    ex = os.path.join(ROOT, ".claude", "skills", "hackccm-note-bundle", "examples", "abga-in-icu")
    topic = open(os.path.join(ex, "topic.md"), encoding="utf-8").read()
    items = open(os.path.join(ex, "items.json"), encoding="utf-8").read()
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["NOTE_BUNDLES_DIR"] = os.path.join(tmp, "note_bundles")
        import dashboard_app
        from dashboard import storage
        from dashboard.modules import bundles as B, theory, pearls, mcqs, flashcards
        t = pj.Targets(os.path.join(tmp, "flashcards"), os.path.join(tmp, "mcqs"), os.path.join(tmp, "pearls.json"))
        os.makedirs(t.flashcards_dir)
        os.makedirs(t.mcqs_dir)
        json.dump([], open(t.pearls_path, "w"))
        B._targets = lambda: t
        storage.AUDIT_LOG = Path(tmp) / "audit.log"
        pearls.PEARLS_PATH, pearls.REPO_ROOT = Path(t.pearls_path), Path(tmp)
        mcqs.MCQ_DIR = t.mcqs_dir
        store = Store(os.environ["NOTE_BUNDLES_DIR"])
        o = ing.ingest_texts("abga-in-icu", topic, items, store, t)
        check(o.ok and o.uid, "setup ingest: %r" % o)
        uid = o.uid
        c = TestClient(dashboard_app.app)
        U = "/console/api/bundles"

        # ---- list / get / export
        r = c.get(U)
        rows = r.json()
        check(r.status_code == 200 and len(rows) == 1 and rows[0]["uid"] == uid and rows[0]["rev"] == 0 and rows[0]["mcqs"] >= 6, "list: %s" % r.text[:200])
        g = c.get("%s/%s" % (U, uid)).json()
        check(g["topic"].startswith("<!-- hcm-bundle:") and g["history"] and g["projection"]["ops"] == 0, "get: topic, history, clean projection %s" % g["projection"])
        check(c.get("%s/nope1234" % U).status_code == 404, "get unknown uid is 404")
        e = c.get("%s/%s/export" % (U, uid)).json()
        names = [f["name"] for f in e["files"]]
        check(names == ["abga-in-icu.topic.md", "abga-in-icu.items.json"] and "uid: %s" % uid in e["files"][0]["text"]
              and json.loads(e["files"][1]["text"])["uid"] == uid, "export: two files, headers filled %s" % names)
        check(c.get("/console/api/modules").status_code == 200 and "bundles" in [m["kind"] for m in c.get("/console/api/modules").json()],
              "bundles is registered as a module")

        # ---- preview (nothing stored)
        marker = "\n## "
        first = g["topic"].index(marker, g["topic"].index(marker) + 1)
        edited = g["topic"][:first].rstrip("\n") + "\n\nAn added closing sentence that no item cites.\n" + g["topic"][first:]
        p = c.post("%s/%s/preview" % (U, uid), json={"topic": edited}).json()
        check(p["ok"] and p["html"] and "An added closing sentence" in p["html"], "preview: valid draft renders")
        bad_items = json.loads(g["items"])
        bad_items["pearls"][0]["evidence"] = "this sentence is not in the topic at all, so the evidence check must fail"
        p2 = c.post("%s/%s/preview" % (U, uid), json={"items": json.dumps(bad_items)}).json()
        check(not p2["ok"] and any(x["code"].startswith("E-") for x in p2["report"]["errors"]), "preview: bad evidence reported %s" % p2["report"]["errors"][:1])
        check(store.load(uid)["meta"]["rev"] == 0, "preview wrote nothing")
        check(c.post("%s/%s/preview" % (U, uid), json={"items": "{not json"}).status_code == 400, "preview: invalid JSON is 400")

        # ---- update
        s = c.put("%s/%s" % (U, uid), json={"topic": edited})
        check(s.status_code == 400 and "rev is required" in s.text, "update without rev refused")
        s = c.put("%s/%s" % (U, uid), json={"topic": edited, "rev": 7})
        check(s.status_code == 400 and "stale" in s.text, "update with stale rev refused")
        s = c.put("%s/%s" % (U, uid), json={"rev": 0})
        check(s.status_code == 400 and "nothing to save" in s.text, "update with nothing refused")
        forged = edited.split("\n", 1)
        forged = "<!-- hcm-bundle: other-slug | uid: zzzzzzzz | rev: 9 | dialect: 1 -->\n" + forged[1]
        s = c.put("%s/%s" % (U, uid), json={"topic": forged, "rev": 0})
        j = s.json()
        check(s.status_code == 200 and j["rev"] == 1 and j["action"] == "topic-only", "update: topic edit -> rev 1 %s" % s.text[:300])
        b = store.load(uid)
        check(b["meta"]["slug"] == "abga-in-icu" and b["topic"].split("\n", 1)[0].startswith("<!-- hcm-bundle: abga-in-icu | uid: %s | rev: 1" % uid),
              "update: a forged header cannot change slug / uid / rev")
        check(any(p.endswith("/topic.md") for p in j["affected_paths"]) and any(p.endswith("/items.json") for p in j["affected_paths"]), "update: affected_paths list the bundle files %s" % j["affected_paths"])
        it = json.loads(c.get("%s/%s" % (U, uid)).json()["items"])
        it["pearls"][0]["text"] += " (reworded in the console)"
        s = c.put("%s/%s" % (U, uid), json={"items": json.dumps(it), "rev": 1})
        j = s.json()
        check(s.status_code == 200 and j["action"] == "items-only" and j["rev"] == 2, "update: items edit -> rev 2 %s" % s.text[:300])
        stored_pearls = json.load(open(t.pearls_path))
        check(any("(reworded in the console)" in x.get("pearl", x.get("text", "")) for x in stored_pearls), "update: the edit was projected into the pearl store")
        check(any(p.endswith("pearls.json") for p in j["affected_paths"]), "update: affected_paths include the written store file")
        bad = json.loads(json.dumps(it))
        bad["pearls"][0]["evidence"] = "this sentence is not in the topic at all, so the evidence check must fail"
        before = json.dumps(store.load(uid)["meta"], sort_keys=True)
        s = c.put("%s/%s" % (U, uid), json={"items": json.dumps(bad), "rev": 2})
        check(s.status_code == 400 and "E-" in s.text, "update: invalid edit rejected with the report: %s" % s.text[:160])
        check(json.dumps(store.load(uid)["meta"], sort_keys=True) == before, "update: a rejected edit wrote nothing")
        s = c.put("%s/%s" % (U, uid), json={"items": json.dumps(it), "rev": 2})
        check(s.status_code == 200 and s.json()["updated"] is False and s.json()["affected_paths"] == [], "update: identical content is a no-op, nothing to push")
        check(c.delete("%s/%s" % (U, uid)).status_code == 400, "delete refused")
        check(len(c.get("%s/%s" % (U, uid)).json()["history"]) >= 3, "history lists the accepted edits")

        # ---- a migrated (seed) bundle keeps its legacy item-quality findings as warnings; a chat-authored one is strict
        cur = c.get("%s/%s" % (U, uid)).json()
        weak = json.loads(cur["items"])
        weak["pearls"][1]["text"] = "Too short."
        s = c.put("%s/%s" % (U, uid), json={"items": json.dumps(weak), "rev": cur["meta"]["rev"]})
        check(s.status_code == 400 and "E-PEARL" in s.text, "strict bundle: a weak pearl is rejected: %s" % s.text[:120])
        mp = os.path.join(store.root, uid, "meta.json")
        m0 = json.load(open(mp))
        m0["seed"] = True
        json.dump(m0, open(mp, "w"))
        pv = c.post("%s/%s/preview" % (U, uid), json={"items": json.dumps(weak)}).json()
        check(pv["ok"] and any(w["code"].startswith("E-PEARL") for w in pv["report"]["warnings"]), "seed bundle: the same finding is a warning in the preview")
        s = c.put("%s/%s" % (U, uid), json={"items": json.dumps(weak), "rev": cur["meta"]["rev"]})
        check(s.status_code == 200 and any(w["code"].startswith("E-PEARL") for w in s.json()["warnings"]), "seed bundle: saved, warning returned: %s" % s.text[:120])
        fixed = json.loads(cur["items"])
        s = c.put("%s/%s" % (U, uid), json={"items": json.dumps(fixed), "rev": s.json()["rev"]})
        check(s.status_code == 200, "seed bundle: the original text can be restored")
        m0 = json.load(open(mp))
        m0.pop("seed")
        json.dump(m0, open(mp, "w"))

        # ---- project (dry run / real) after a store file is damaged by hand
        pj_path = t.pearls_path
        full = json.load(open(pj_path))
        json.dump(full[1:], open(pj_path, "w"))
        d = c.post("%s/%s/project" % (U, uid), json={}).json()
        check(d["dry_run"] is True and d["plan"]["counts"].get("pearls", {}).get("add") == 1 and d["written"] == [], "project: default is a dry run and shows the missing pearl %s" % d["plan"])
        check(len(json.load(open(pj_path))) == len(full) - 1, "project: dry run wrote nothing")
        d = c.post("%s/%s/project" % (U, uid), json={"dry_run": False}).json()
        check(len(json.load(open(pj_path))) == len(full) and any(w.endswith("pearls.json") for w in d["written"]), "project: real run restores it %s" % d["plan"])
        d = c.post("%s/%s/project" % (U, uid), json={"dry_run": False}).json()
        check(d["plan"]["ops"] == 0 and d["written"] == [], "project: idempotent")

        # ---- owned-item guards
        pe = json.load(open(pj_path))
        owned = next(x for x in pe if x.get("bundle_uid") == uid)
        r = c.put("/console/api/pearls/%s" % owned["id"], json={"pearl": "hand edit"})
        check(r.status_code == 400 and "Console" in r.text and uid in r.text, "pearl content edit refused: %s" % r.text[:120])
        r = c.put("/console/api/pearls/%s" % owned["id"], json={"visibility": "hidden"})
        check(r.status_code == 200, "pearl visibility edit allowed: %s" % r.text[:120])
        check(c.delete("/console/api/pearls/%s" % owned["id"]).status_code == 400, "pearl delete refused")
        r = c.post("/console/api/pearls/bulk-delete", json={"ids": [owned["id"]]})
        check(r.status_code == 400 and len(json.load(open(pj_path))) == len(full), "pearl bulk delete refused, nothing deleted")
        mq = None
        for dirpath, _, fns in os.walk(t.mcqs_dir):
            for fn in fns:
                d_ = json.load(open(os.path.join(dirpath, fn)))
                for q in d_["questions"]:
                    if q.get("bundle_uid") == uid:
                        mq = q
        r = c.put("/console/api/mcqs/%s" % mq["id"], json={"stem": "hand edit"})
        check(r.status_code == 400 and uid in r.text, "mcq content edit refused: %s" % r.text[:120])
        r = c.put("/console/api/mcqs/%s" % mq["id"], json={"stem": mq["stem"], "status": "rejected"})
        check(r.status_code == 200 and r.json()["updated"], "mcq reject (same content, status only) allowed: %s" % r.text[:120])
        d = c.post("%s/%s/project" % (U, uid), json={}).json()
        check(d["plan"]["ops"] == 0, "projection never revives a rejected mcq %s" % d["plan"])
        # flashcards: fake the deck walk (the real index lives in the repo)
        card = {"id": "c1", "data": {"bundle_uid": uid}}
        deck = {"id": "S/T", "specialty": "S", "title": "T", "_subtopic": "T", "_system": "S", "_raw": {"cards": [card]}}
        flashcards._walk = lambda: [deck]
        check(c.delete("/console/api/flashcards/S/T").status_code == 400, "deck delete refused when it holds owned cards")
        check(c.post("/console/api/flashcards/bulk-delete", json={"ids": ["S/T"]}).status_code == 400, "deck bulk delete refused")
        check(c.put("/console/api/flashcards/S/T", json={"specialty": "Other"}).status_code == 400, "deck move refused")
        check(c.post("/console/api/flashcards/S/T/reclassify", json={"system": "Other"}).status_code == 400, "reclassify refused")
        from acumen_core import flashcards as fc
        fc.find_card = lambda cid: card if cid == "c1" else None
        r = c.post("/console/api/flashcards/S/T/regenerate-card", json={"card_id": "c1", "edit_comment": "x"})
        check(r.status_code == 400 and uid in r.text, "regenerate-card refused for an owned card: %s" % r.text[:120])

        # ---- theory: the file note that a bundle replaced is read-only
        meta_p = os.path.join(store.root, uid, "meta.json")
        m = json.load(open(meta_p))
        m["legacy"] = {"id": "Foo.md", "rel": "Sepsis/Shock/Foo.md", "aliases": []}
        json.dump(m, open(meta_p, "w"))
        th = os.path.join(tmp, "theory")
        os.makedirs(os.path.join(th, "Sepsis", "Shock"))
        open(os.path.join(th, "Sepsis", "Shock", "Foo.md"), "w").write("# Foo\n\nbody\n")
        open(os.path.join(th, "Sepsis", "Shock", "Plain.md"), "w").write("# Plain\n\nbody\n")
        theory.THEORY_DIR = Path(th)
        time.sleep(0.01)
        rows = c.get("/console/api/theory").json()
        by = {r_["id"]: r_ for r_ in rows}
        check(by["Sepsis/Shock/Foo.md"].get("bundle_uid") == uid and "bundle_uid" not in by["Sepsis/Shock/Plain.md"], "theory list flags the bundled note only")
        check(c.put("/console/api/theory/Sepsis/Shock/Foo.md", json={"md": "# Foo\n\nnew\n"}).status_code == 400, "theory edit refused for a bundled note")
        check(c.delete("/console/api/theory/Sepsis/Shock/Foo.md").status_code == 400, "theory delete refused for a bundled note")
        check(c.post("/console/api/theory/bulk-delete", json={"ids": ["Sepsis/Shock/Plain.md", "Sepsis/Shock/Foo.md"]}).status_code == 400
              and os.path.exists(os.path.join(th, "Sepsis", "Shock", "Plain.md")), "theory bulk delete refused as a whole")
        check(c.post("/console/api/theory/generate", json={"ids": ["Sepsis/Shock/Foo.md"], "what": ["flashcards"]}).status_code == 400, "theory generate refused for a bundled note")
        r = c.put("/console/api/theory/Sepsis/Shock/Plain.md", json={"md": "# Plain\n\nnew\n"})
        check(r.status_code == 200, "a note without a bundle is still editable: %s" % r.text[:120])
    print("%d checks, %d failed" % (RAN[0], len(BAD)))
    return 1 if BAD else 0


if __name__ == "__main__":
    sys.exit(main())
