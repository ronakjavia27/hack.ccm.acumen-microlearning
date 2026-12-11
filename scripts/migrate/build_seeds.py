#!/usr/bin/env python3
"""DEV-ONLY (bs4 for the html converter): Phase 3 of the note-bundle migration - deterministic seed bundles for
every note the portal serves today. No LLM, no network, no KV, nothing outside git-ignored migration_work/.

    KV_LOCAL=1 python scripts/migrate/build_seeds.py [--out migration_work/seeds] [--only SUBSTR]   # build
    KV_LOCAL=1 python scripts/migrate/build_seeds.py --verify [--out ...]                             # Gate G3
    KV_LOCAL=1 python scripts/migrate/build_seeds.py --report [--out ...]                             # relink + duplicate-pair reports

Build, per note (78 today):
  * 67 html notes  -> topic.md via html_to_hcm.to_bundle (frozen content, DOM/pixel proven in Phase 1)
  * 11 md notes    -> topic.md via md_to_hcm.to_topic (3 md-only + 8 extension-less legacy files)
  * items.json     -> the note's EXISTING cards / MCQs / Theory pearls verbatim with their ids (inventory join),
                      keys derived from the text, `section` best effort, `evidence` left empty (migrate mode),
                      every item marked "seed": true; in-page Q/A pairs of html notes become `page` cards
                      (merged into a deck card only when front AND back are identical, else page-only `deck: false`)
  * meta.json      -> legacy id/rel (kept forever, Q5), taxonomy and date_added from the portal today
Existing bundles in --out keep their uid on re-runs (matched by legacy.rel), so a rebuild is stable.

Gate G3 (--verify): ids(seed) == ids(inventory) per note and in total (no loss, no invention, no duplicates);
every bundle validates in migrate mode; html notes render DOM-identical to the golden html; words/heads of
plain.py within +-2% of the golden bootstrap (html notes; md notes are reported, they were re-expressed);
titles, taxonomy and date_added equal the golden values.
"""
import argparse
import collections
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "scripts"))

THEORY = os.path.join(ROOT, "output_files", "Theory MDs")
WORK = os.path.join(ROOT, "migration_work")

TOK = re.compile(r"[a-z0-9]+")
STOP = set("the a an of and or to in on for with is are be by as at from that this it its into than then when what which how why does do not no can should".split())


DECISIONS = os.path.join(HERE, "migration_decisions.json")


def decisions():
    """owner decisions (Phase 3 sign-off): {retire: {old rel: surviving rel}, drop_dangling: bool}"""
    d = json.load(open(DECISIONS, encoding="utf-8"))
    return {"retire": d.get("retire", {}), "drop_dangling": bool(d.get("drop_dangling"))}


def _need_local():
    if os.environ.get("KV_LOCAL") != "1":
        sys.exit("refusing to run without KV_LOCAL=1 (this tool must never touch production KV)")


def slugify(s, n=44):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:n].strip("-")


def note_slug(note, taken):
    ext = os.path.splitext(note["id"])[1].lower()
    stem = os.path.splitext(os.path.basename(note["rel"]))[0] if ext in (".md", ".html") else note["title"]
    base = slugify(stem, 60) or "note"
    if len(base) < 3:
        base += "-note"
    cands = [base, slugify("%s-%s" % (note["subtopic"], base), 64)]
    for c in cands:
        if c not in taken:
            taken.add(c)
            return c
    k = 2
    while "%s-%d" % (base[:58], k) in taken:
        k += 1
    c = "%s-%d" % (base[:58], k)
    taken.add(c)
    return c


def item_key(prefix, text, used):
    base = (prefix + (slugify(text, 48) or "item"))[:60]
    k, i = base, 2
    while k in used:
        k = "%s-%d" % (base[:58], i)
        i += 1
    used.add(k)
    return k


class Sectioner:
    """best-effort section guess by token overlap with the note's text units; None when unsure"""

    def __init__(self, topic, parse):
        self.parse = parse
        self.units = []
        for s in topic.sections:
            if s.id == "references":
                continue
            toks = set()
            for u in parse.text_units(s.lines):
                toks |= self._toks(u)
            self.units.append((s.id, toks))

    def _toks(self, s):
        p = self.parse
        return {t for t in TOK.findall(p.norm_text(p.inline_plain(s)).lower()) if t not in STOP and len(t) > 2}

    def guess(self, text, min_score=0.5, force=False):
        """section id with the best token overlap; None when unsure unless `force` (then the best one, flagged by the caller)"""
        tt = self._toks(text)
        best = (0.0, self.units[0][0] if self.units else None)
        if len(tt) >= 3:
            for sid, toks in self.units:
                sc = len(tt & toks) / float(len(tt))
                if sc > best[0]:
                    best = (sc, sid)
        if best[0] >= min_score:
            return best[1], False
        return (best[1], True) if force else (None, True)


def infer_tier(card, validate):
    src = card.get("source")
    b = card.get("back") or ""
    if src in ("manual", "md"):
        return "authored" if len(b) <= 900 else "concept"
    return validate.infer_tier({"back": b})


def build_items(slug, uid, note, inv_note, stores, page_cards, topic, parse, validate, carry=()):
    sec = Sectioner(topic, parse)
    used = {"c": set(), "q": set(), "p": set()}
    deck = []
    for ref in inv_note["cards"]:
        c = stores["cards"][ref["id"]]
        d = {"key": item_key("c-", c["front"], used["c"]), "id": c["id"], "front": c["front"], "back": c["back"],
             "tier": infer_tier(c, validate), "section": sec.guess(c["front"] + " " + c["back"])[0],
             "deck": True, "seed": True,
             "legacy": {"deck": ref["deck"], "source": c.get("source"), "status": c.get("status"), "slug": c.get("slug")}}
        if c.get("tags"):
            d["tags"] = c["tags"]
        deck.append(d)
    # in-page Q/A pairs (html notes): merge only on identical front AND back, else a page-only card
    by_fb = collections.defaultdict(list)
    for d in deck:
        by_fb[(d["front"], d["back"])].append(d)
    ordered, taken = [], set()
    for pc in page_cards:
        hit = next((d for d in by_fb.get((pc["front"], pc["back"]), []) if id(d) not in taken), None)
        if hit is not None:
            taken.add(id(hit))
            hit["page"] = True
            ordered.append(hit)
        else:
            ordered.append({"key": item_key("c-", pc["front"], used["c"]), "id": None, "front": pc["front"], "back": pc["back"],
                            "tier": "authored", "section": sec.guess(pc["front"] + " " + pc["back"])[0], "page": True, "deck": False,
                            "seed": True})
    cards = ordered + [d for d in deck if id(d) not in taken]
    carried = []
    for from_rel, cinv in carry:                                  # items of a retired duplicate note: candidates, not yet kept
        for ref in cinv["cards"]:
            c = stores["cards"][ref["id"]]
            d = {"key": item_key("c-", c["front"], used["c"]), "id": c["id"], "front": c["front"], "back": c["back"],
                 "tier": infer_tier(c, validate), "section": sec.guess(c["front"] + " " + c["back"])[0], "deck": True,
                 "seed": "carryover",
                 "legacy": {"deck": ref["deck"], "source": c.get("source"), "status": c.get("status"), "slug": c.get("slug"), "from": from_rel}}
            if c.get("tags"):
                d["tags"] = c["tags"]
            cards.append(d)
        carried.append((from_rel, cinv))
    mcqs = []
    for ref, frm in [(r, None) for r in inv_note["mcqs"]] + [(r, fr) for fr, ci in carried for r in ci["mcqs"]]:
        q = stores["mcqs"][ref["id"]]
        st = q.get("status")
        sid, weak = sec.guess(q["stem"] + " " + q.get("explanation", ""), force=True)
        d = {"key": item_key("q-", q["stem"], used["q"]), "id": q["id"], "stem": q["stem"], "options": q["options"],
             "answer": q["answer"], "explanation": q.get("explanation", ""), "difficulty": q.get("difficulty") or "medium",
             "section": sid, "seed": "carryover" if frm else ("weak-section" if weak else True),
             "legacy": {"status": st, "source": q.get("source"), "origin": q.get("origin"), "created_at": q.get("created_at")}}
        if frm:
            d["legacy"]["from"] = frm
        if st in ("draft", "published", "rejected"):
            d["status"] = st
        if q.get("pearl"):
            d["pearl"] = q["pearl"]
        if q.get("tags"):
            d["tags"] = q["tags"]
        mcqs.append(d)
    pearls = []
    for ref, frm in [(r, None) for r in inv_note["pearls"]] + [(r, fr) for fr, ci in carried for r in ci["pearls"]]:
        p = stores["pearls"][ref["id"]]
        sid, weak = sec.guess(p["pearl"], force=True)
        d = {"key": item_key("p-", p["pearl"], used["p"]), "id": str(p["id"]), "text": p["pearl"],
             "topic": p.get("topic") or "", "section": sid, "seed": "carryover" if frm else ("weak-section" if weak else True)}
        if frm:
            d["legacy"] = {"from": frm}
        pearls.append(d)
    return {"_bundle": slug, "uid": uid, "rev": 0, "dialect": 1, "cards": cards, "mcqs": mcqs, "pearls": pearls}


def load_stores():
    cards, mcqs = {}, {}
    for fp in glob.glob(os.path.join(ROOT, "output_files", "flashcards", "*", "*.json")):
        for c in json.load(open(fp, encoding="utf-8"))["cards"]:
            cards[c["id"]] = c
    for fp in glob.glob(os.path.join(ROOT, "output_files", "mcqs", "*", "*.json")):
        for q in json.load(open(fp, encoding="utf-8"))["questions"]:
            mcqs[q["id"]] = q
    pearls = {str(p["id"]): p for p in json.load(open(os.path.join(ROOT, "pearls.json"), encoding="utf-8"))}
    return {"cards": cards, "mcqs": mcqs, "pearls": pearls}


def build(out, only=""):
    _need_local()
    os.chdir(ROOT)
    import html_to_hcm as h2m
    import md_to_hcm
    import inventory_items
    from portal import loaders
    from acumen_core.note_bundle import parse, validate, spec
    from acumen_core.note_bundle.store import Store

    notes = loaders.load_theory_notes()
    inv = inventory_items.build()["notes"]
    stores = load_stores()
    st = Store(out)
    existing = {m.get("legacy", {}).get("rel"): m["uid"] for m in st.scan()}
    dec = decisions()
    retired = dec["retire"]
    by_survivor = collections.defaultdict(list)
    for old_rel, new_rel in retired.items():
        by_survivor[new_rel].append(old_rel)
    note_by_rel = {n["rel"].replace("\\", "/"): n for n in notes}
    taken, rows, problems = set(), [], []
    summary = collections.Counter()
    for note in sorted(notes, key=lambda n: n["rel"]):
        rel = note["rel"].replace("\\", "/")
        slug = note_slug(note, taken)
        if only and only.lower() not in rel.lower():
            continue
        if rel in retired:                                  # owner decision: retired duplicate, carried into its survivor
            continue
        uid = existing.get(rel) or st.new_uid()
        inv_note = inv[rel]
        if note["fmt"] == "html":
            html_text = h2m.read(os.path.join(THEORY, note["html_rel"]))
            topic_md, page_cards, stats = h2m.to_bundle(html_text, slug, note["system"], note["subtopic"], note["date_added"])
            topic_md = topic_md.replace(parse.make_header(slug), parse.make_header(slug, uid, 0), 1)
            shape = "html"
        else:
            topic_md, stats = md_to_hcm.to_topic(note["md"], slug, note["title"], note["system"], note["subtopic"], note["date_added"], uid)
            page_cards = []
            shape = "md" if os.path.splitext(note["id"])[1] else "md-extensionless"
        topic = parse.parse_topic(topic_md)
        carry = [(r, inv[r]) for r in by_survivor.get(rel, [])]
        items = build_items(slug, uid, note, inv_note, stores, page_cards, topic, parse, validate, carry)
        items_text = json.dumps(items, ensure_ascii=False, indent=1) + "\n"
        rep = validate.validate_bundle(topic_md, items_text, mode="migrate")
        errs = [e for e in rep.errors]
        meta = {"uid": uid, "slug": slug, "rev": 0, "title": note["title"], "system": note["system"], "subtopic": note["subtopic"],
                "date_added": note["date_added"], "seed": True, "shape": shape,
                "legacy": {"id": note["id"], "rel": rel, "html_rel": note.get("html_rel") or "", "fmt": note["fmt"],
                           "aliases": [{"id": note_by_rel[r]["id"], "rel": r} for r in by_survivor.get(rel, [])]}}
        tpl = re.search(r'(?m)^template: "(v\d|CUSTOM-CSS)"', topic_md)
        meta["template"] = tpl.group(1) if tpl else "v2"
        if errs:
            problems.append((rel, [(e.code, e.msg[:140]) for e in errs[:5]]))
        else:
            st.write(uid, meta, topic_md, items, "seed", note="phase 3 seed from %s" % shape)
        summary[shape] += 1
        rows.append({"uid": uid, "slug": slug, "id": note["id"], "rel": rel, "shape": shape, "errors": len(errs),
                     "warnings": len(rep.warnings), "cards": len(items["cards"]), "page_cards": sum(1 for c in items["cards"] if c.get("page")),
                     "mcqs": len(items["mcqs"]), "pearls": len(items["pearls"]),
                     "fallbacks": len(stats.get("fallbacks", [])) if isinstance(stats.get("fallbacks"), list) else 0})
    os.makedirs(os.path.join(WORK, "seeds_report"), exist_ok=True)
    json.dump(rows, open(os.path.join(WORK, "seeds_report", "index.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("retired (no bundle, aliased to survivor): %d" % len(retired))
    print("built %d bundle(s) into %s: %s" % (len(rows) - len(problems), os.path.relpath(out, ROOT), dict(summary)))
    for rel, e in problems:
        print("  NOT WRITTEN", rel, e)
    return 1 if problems else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=os.path.join(WORK, "seeds"))
    ap.add_argument("--only", default="")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    if a.verify or a.report:
        import seed_gate
        sys.exit(seed_gate.verify(a.out) if a.verify else seed_gate.report(a.out))
    sys.exit(build(os.path.abspath(a.out), a.only))
