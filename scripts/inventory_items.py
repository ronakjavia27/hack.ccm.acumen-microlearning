#!/usr/bin/env python3
"""Dev-only, read-only: map every card / MCQ / pearl to the theory note it belongs to today.

Writes migration_work/inventory.json (git-ignored). Touches nothing else, calls no LLM, no network,
no KV. Uses the portal's own loaders so "a note" means exactly what the portal serves.

    python scripts/inventory_items.py            # write inventory + print summary
    python scripts/inventory_items.py --check    # also exit 1 if counts differ from --expect

Join keys (same ones the portal/pipeline use today):
    card  : card["source_file"]  == note["rel"]            (engine cards also carry a legacy path)
    MCQ   : q["source"]["ref"]   == note["rel"]            (portal JS: q.src === n.rel)
    pearl : p["type"] == "Theory" and p["file_name"] == note["rel"]
Anything that does not join is reported as "dangling" with its reason, never dropped silently.
"""

import argparse
import collections
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "migration_work", "inventory.json")


def _norm(s):
    return (s or "").replace("\\", "/").strip()


def build():
    sys.path.insert(0, ROOT)
    os.chdir(ROOT)
    os.environ.setdefault("KV_LOCAL", "1")
    from portal import loaders
    from acumen_core import config as C

    notes = loaders.load_theory_notes()
    by_rel = {_norm(n["rel"]): n for n in notes}
    # fallback index: basename -> notes, used ONLY to explain dangling items, never to join them
    by_base = collections.defaultdict(list)
    for n in notes:
        by_base[os.path.basename(_norm(n["rel"])).lower()].append(n["rel"])

    inv_notes = {}
    for n in notes:
        inv_notes[_norm(n["rel"])] = {
            "id": n["id"], "rel": _norm(n["rel"]), "title": n["title"], "system": n["system"],
            "subtopic": n["subtopic"], "date_added": n["date_added"], "fmt": n["fmt"],
            "html_rel": n.get("html_rel", ""), "has_ext": bool(os.path.splitext(n["id"])[1]),
            "md_bytes": len((n.get("md") or "").encode("utf-8")),
            "cards": [], "mcqs": [], "pearls": [],
        }

    dangling = {"cards": [], "mcqs": [], "pearls": []}
    totals = collections.Counter()

    # ---- cards
    for fp in sorted(glob.glob(os.path.join(ROOT, "output_files", "flashcards", "*", "*.json"))):
        deck_rel = os.path.relpath(fp, ROOT).replace(os.sep, "/")
        d = json.load(open(fp, encoding="utf-8"))
        for c in d.get("cards", []):
            totals["cards"] += 1
            sf = _norm(c.get("source_file"))
            rec = {"id": c.get("id"), "deck": deck_rel, "source": c.get("source"), "status": c.get("status"),
                   "source_file": sf}
            if sf in by_rel:
                inv_notes[sf]["cards"].append(rec)
            else:
                rec["reason"] = ("manual" if c.get("source") == "manual" else
                                 "basename_matches:" + "|".join(by_base.get(os.path.basename(sf).lower(), [])) if
                                 os.path.basename(sf).lower() in by_base else "no_current_note")
                dangling["cards"].append(rec)

    # ---- MCQs
    for fp in sorted(glob.glob(os.path.join(ROOT, "output_files", "mcqs", "*", "*.json"))):
        store_rel = os.path.relpath(fp, ROOT).replace(os.sep, "/")
        d = json.load(open(fp, encoding="utf-8"))
        for q in d.get("questions", []):
            totals["mcqs"] += 1
            src = q.get("source") if isinstance(q.get("source"), dict) else {}
            ref = _norm(src.get("ref"))
            rec = {"id": q.get("id"), "store": store_rel, "origin": q.get("origin"), "status": q.get("status"),
                   "ref": ref}
            if ref in by_rel:
                inv_notes[ref]["mcqs"].append(rec)
            else:
                rec["reason"] = ("basename_matches:" + "|".join(by_base[os.path.basename(ref).lower()])
                                 if os.path.basename(ref).lower() in by_base else "no_current_note")
                dangling["mcqs"].append(rec)

    # ---- pearls
    pearls = json.load(open(C.PEARLS_JSON, encoding="utf-8"))
    pearl_types = collections.Counter()
    for p in pearls:
        totals["pearls"] += 1
        pearl_types["theory" if p.get("type") == "Theory" else "other"] += 1
        if p.get("type") != "Theory":
            continue
        fn = _norm(p.get("file_name"))
        rec = {"id": str(p.get("id")), "file_name": fn, "subtopic": p.get("subtopic"), "system": p.get("system")}
        if fn in by_rel:
            inv_notes[fn]["pearls"].append(rec)
        else:
            rec["reason"] = ("basename_matches:" + "|".join(by_base[os.path.basename(fn).lower()])
                             if os.path.basename(fn).lower() in by_base else "no_current_note")
            dangling["pearls"].append(rec)

    summary = {
        "notes": len(notes),
        "notes_by_shape": dict(collections.Counter(
            ("extensionless" if not v["has_ext"] else
             "html+md" if v["fmt"] == "html" and v["id"].endswith(".md") else
             "html-orphan" if v["fmt"] == "html" else "md-only") for v in inv_notes.values())),
        "totals": dict(totals),
        "pearl_types": dict(pearl_types),
        "tied": {"cards": sum(len(v["cards"]) for v in inv_notes.values()),
                 "mcqs": sum(len(v["mcqs"]) for v in inv_notes.values()),
                 "pearls_theory": sum(len(v["pearls"]) for v in inv_notes.values())},
        "dangling": {k: len(v) for k, v in dangling.items()},
        "dangling_reasons": {k: dict(collections.Counter(
            (r["reason"].split(":")[0]) for r in v)) for k, v in dangling.items()},
        "notes_without_items": sorted(r for r, v in inv_notes.items()
                                      if not (v["cards"] or v["mcqs"] or v["pearls"])),
    }
    inv = {"summary": summary, "notes": inv_notes, "dangling": dangling}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    tmp = OUT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(inv, f, ensure_ascii=False, sort_keys=True, indent=1)
    os.replace(tmp, OUT)
    return inv


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--expect", default="78,2204,719,4893",
                    help="notes,cards,mcqs,pearls the totals must equal with --check")
    a = ap.parse_args()
    inv = build()
    s = inv["summary"]
    print(json.dumps({k: v for k, v in s.items() if k != "notes_without_items"}, indent=1, ensure_ascii=False))
    print("notes without any item: %d" % len(s["notes_without_items"]))
    for r in s["notes_without_items"]:
        print("   ", r)
    if a.check:
        en, ec, em, ep = [int(x) for x in a.expect.split(",")]
        t = s["totals"]
        ok = (s["notes"], t["cards"], t["mcqs"], t["pearls"]) == (en, ec, em, ep)
        print("CHECK", "PASS" if ok else "FAIL", (s["notes"], t["cards"], t["mcqs"], t["pearls"]), "expected",
              (en, ec, em, ep))
        sys.exit(0 if ok else 1)
