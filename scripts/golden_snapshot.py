#!/usr/bin/env python3
"""Dev-only: freeze what the portal serves today, so the note-bundle migration can prove it changed nothing.

Runs the real FastAPI app in-process (TestClient) against the LOCAL file KV and writes every
read-path response the SPA depends on to migration_work/golden/<label>/ (git-ignored).

    KV_LOCAL=1 python scripts/golden_snapshot.py --label before
    KV_LOCAL=1 python scripts/golden_snapshot.py --label before2
    python scripts/golden_snapshot.py --compare before before2     # exit 1 on any difference

Safety: refuses to run unless KV_LOCAL=1 (never touches production KV). Makes no LLM call and writes
nothing outside migration_work/ except local_kv.json (git-ignored, written by local-dev auto-login).
Bootstrap `pearl_of_day` depends on the UTC date, so it is recorded separately and excluded from the
bootstrap hash; everything else must be byte-identical between two runs on the same data.
"""

import argparse
import hashlib
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOLDEN = os.path.join(ROOT, "migration_work", "golden")
PRINT_SAMPLE = 5  # notes exercised through /export/print


def _dump(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=1)


def _sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _file_sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _store_hashes(out_dir):
    """sha256 of every card / MCQ store file and pearls.json, relative path -> hash."""
    res = {}
    for sub in ("flashcards", "mcqs"):
        base = os.path.join(ROOT, "output_files", sub)
        for dp, _dn, fn in os.walk(base):
            for n in sorted(fn):
                if n.endswith(".json"):
                    p = os.path.join(dp, n)
                    res[os.path.relpath(p, ROOT).replace(os.sep, "/")] = _file_sha(p)
    for rel in ("output_files/pearls.json", "output_files/related_links.json",
                "output_files/theory_notes_meta.json"):
        p = os.path.join(ROOT, rel)
        if os.path.exists(p):
            res[rel] = _file_sha(p)
    return dict(sorted(res.items()))


def snapshot(label):
    if os.environ.get("KV_LOCAL", "").strip().lower() not in ("1", "true", "yes"):
        sys.exit("refusing to run: set KV_LOCAL=1 so production KV is never contacted")
    sys.path.insert(0, ROOT)
    os.chdir(ROOT)
    from fastapi.testclient import TestClient
    import webapp_redefined  # noqa: import order matters (webapp_google -> redefined_ui)
    from acumen_core import kv
    if kv.kv_backend().get("backend") != "local":
        sys.exit("refusing to run: KV backend is not local: %r" % (kv.kv_backend(),))

    out = os.path.join(GOLDEN, label)
    os.makedirs(os.path.join(out, "notes"), exist_ok=True)
    os.makedirs(os.path.join(out, "related"), exist_ok=True)
    os.makedirs(os.path.join(out, "print"), exist_ok=True)
    c = TestClient(webapp_redefined.app)
    summary = {"label": label, "errors": []}

    def get(url, **kw):
        r = c.get(url, **kw)
        if r.status_code != 200:
            summary["errors"].append({"url": url, "status": r.status_code})
        return r

    # --- bootstrap (pearl_of_day removed: depends on the UTC date)
    b = get("/api/redefined/bootstrap").json()
    summary["pearl_of_day_id"] = (b.pop("pearl_of_day", None) or {}).get("id")
    # `user` carries the local-dev account; keep only what the migration could change
    b.pop("user", None)
    with open(os.path.join(out, "bootstrap.json"), "w", encoding="utf-8") as f:
        f.write(_dump(b))
    notes = b.get("notes") or []
    summary["counts"] = {
        "notes": len(notes), "decks": len(b.get("decks") or []), "mcqs_in_index": len(b.get("mcqs") or []),
        "pearl_count": b.get("pearl_count"), "trials": len(b.get("trials") or []),
        "articles": len(b.get("articles") or []),
    }
    summary["bootstrap_sha"] = _sha(_dump(b))
    summary["pearl_ver"] = b.get("pearl_ver")

    # --- every note, full payload (md + html)
    note_hashes = {}
    for n in sorted(notes, key=lambda x: str(x.get("id"))):
        nid = n.get("id")
        r = get("/api/redefined/note", params={"id": nid})
        body = r.json() if r.status_code == 200 else {"status": r.status_code}
        txt = _dump(body)
        safe = str(nid).replace("/", "__")
        with open(os.path.join(out, "notes", safe + ".json"), "w", encoding="utf-8") as f:
            f.write(txt)
        note_hashes[nid] = _sha(txt)
        # related links per note
        rel = n.get("rel") or nid
        rr = get("/api/redefined/related", params={"ref": "theory:" + str(rel)})
        with open(os.path.join(out, "related", safe + ".json"), "w", encoding="utf-8") as f:
            f.write(_dump(rr.json() if rr.status_code == 200 else {"status": rr.status_code}))
    summary["note_hashes"] = note_hashes

    # --- all MCQs through the real endpoint
    ids = [q.get("id") for q in (b.get("mcqs") or []) if q.get("id")]
    qs = []
    for i in range(0, len(ids), 150):
        r = get("/api/redefined/mcqs", params={"ids": ",".join(ids[i:i + 150])})
        qs.extend(r.json().get("questions", []) if r.status_code == 200 else [])
    with open(os.path.join(out, "mcqs.json"), "w", encoding="utf-8") as f:
        f.write(_dump(qs))
    summary["counts"]["mcqs_served"] = len(qs)

    # --- pearls pack
    pp = get("/api/redefined/pearls/all").json()
    with open(os.path.join(out, "pearls_all.json"), "w", encoding="utf-8") as f:
        f.write(_dump(pp))
    summary["counts"]["pearls_served"] = len(pp.get("pearls") or [])

    # --- print route (md-only path today) for a sample
    pr = {}
    for n in sorted(notes, key=lambda x: str(x.get("id")))[:PRINT_SAMPLE]:
        r = c.get("/export/print", params={"kind": "note", "file_name": n.get("id")})
        pr[n.get("id")] = {"status": r.status_code, "sha": _sha(r.text)}
        with open(os.path.join(out, "print", str(n.get("id")).replace("/", "__") + ".html"), "w",
                  encoding="utf-8") as f:
            f.write(r.text)
    summary["print"] = pr

    # --- decks (flashcards) through bootstrap are already in bootstrap.json; hash the stores too
    summary["store_hashes"] = _store_hashes(out)
    summary["ok"] = not summary["errors"]
    with open(os.path.join(out, "summary.json"), "w", encoding="utf-8") as f:
        f.write(_dump(summary))
    print(_dump({k: summary[k] for k in ("label", "counts", "errors", "bootstrap_sha", "pearl_ver", "ok")}))
    return 0 if summary["ok"] else 1


def compare(a, b):
    """Byte-compare two snapshot folders. Returns exit code."""
    pa, pb = os.path.join(GOLDEN, a), os.path.join(GOLDEN, b)
    diffs, total = [], 0
    for dp, _dn, fn in os.walk(pa):
        for n in sorted(fn):
            fa = os.path.join(dp, n)
            fb = os.path.join(pb, os.path.relpath(fa, pa))
            total += 1
            if not os.path.exists(fb):
                diffs.append(os.path.relpath(fa, pa))
            elif n == "summary.json" and dp == pa:      # the label is the only legitimately different field
                ja, jb = (json.load(open(x, encoding="utf-8")) for x in (fa, fb))
                ja.pop("label", None)
                jb.pop("label", None)
                if ja != jb:
                    diffs.append(os.path.relpath(fa, pa))
            elif _file_sha(fa) != _file_sha(fb):
                diffs.append(os.path.relpath(fa, pa))
    for dp, _dn, fn in os.walk(pb):
        for n in fn:
            if not os.path.exists(os.path.join(pa, os.path.relpath(os.path.join(dp, n), pb))):
                diffs.append("(only in %s) %s" % (b, os.path.relpath(os.path.join(dp, n), pb)))
    print("compared %d files: %d differ" % (total, len(diffs)))
    for d in diffs[:30]:
        print("  DIFF", d)
    return 1 if diffs else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--label", help="snapshot name (folder under migration_work/golden/)")
    ap.add_argument("--compare", nargs=2, metavar=("A", "B"), help="byte-compare two snapshots")
    a = ap.parse_args()
    if a.compare:
        sys.exit(compare(*a.compare))
    if not a.label:
        ap.error("--label or --compare required")
    sys.exit(snapshot(a.label))
