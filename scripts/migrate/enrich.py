#!/usr/bin/env python3
"""DEV-ONLY, stdlib only: Phase 4 tooling for the Claude Code enrichment of seed bundles. It calls NO LLM itself:
it prepares a note's work, applies the edits Claude Code decided on, and checks the result.

    KV_LOCAL=1 python scripts/migrate/enrich.py prepare SLUG      # copy the seed to migration_work/enriched/SLUG, auto-fill
                                                                   # evidence where the match is confident, write work.md
    KV_LOCAL=1 python scripts/migrate/enrich.py apply SLUG patch.json   # apply a reviewed patch (see below), re-check
    KV_LOCAL=1 python scripts/migrate/enrich.py check SLUG         # validator + id-preservation report + queue state
    KV_LOCAL=1 python scripts/migrate/enrich.py approve SLUG       # after reviewing every pick: marks the note ok
    KV_LOCAL=1 python scripts/migrate/enrich.py status             # queue summary
    KV_LOCAL=1 python scripts/migrate/enrich.py table              # aggregate kept/edited/dropped/new table for the owner

Rules (plan section 8): topic.md is frozen; every seed id is kept unless dropped with a reason in
{duplicate, unsupported-by-note, factual-error, thin}; new items have id null; every MCQ and pearl carries `section` and
verbatim `evidence`; every card carries a `section`; item-quality findings must be ZERO (migrate mode only relaxes them for
seeds, here they are failures); output stays inside migration_work/enriched/<slug>/.

Patch file (JSON): {"set": {"<key>": {field: value, ...}},       edit fields of an existing item (key never changes)
                    "drop": {"<key>": "<reason>"},               remove an existing item
                    "new": {"cards": [...], "mcqs": [...], "pearls": [...]}}   append items (id must be null)
"""
import collections
import json
import math
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)

from acumen_core.note_bundle import parse, validate  # noqa: E402
from acumen_core.note_bundle.store import Store      # noqa: E402

WORK = os.path.join(ROOT, "migration_work")
SEEDS = os.path.join(WORK, "seeds")
ENR = os.path.join(WORK, "enriched")
QUEUE = os.path.join(WORK, "queue.json")
DROP_REASONS = ("duplicate", "unsupported-by-note", "factual-error", "thin")
CONF_HI = 0.62

TOK = re.compile(r"[a-z0-9]+")
STOP = set("the a an of and or to in on for with is are be by as at from that this it its into than then when what which how why does do not no can should".split())


def _toks(s):
    return {t for t in TOK.findall(parse.norm_text(parse.inline_plain(s)).lower()) if t not in STOP and len(t) > 1}


def _need_local():
    if os.environ.get("KV_LOCAL") != "1":
        sys.exit("refusing to run without KV_LOCAL=1")


def _seed_dir(slug):
    for m in Store(SEEDS).scan():
        if m["slug"] == slug:
            return os.path.join(SEEDS, m["uid"]), m
    sys.exit("no seed bundle with slug %r" % slug)


def _load_queue():
    return json.load(open(QUEUE, encoding="utf-8")) if os.path.exists(QUEUE) else {}


def _save_queue(q):
    tmp = QUEUE + ".tmp"
    json.dump(q, open(tmp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    os.replace(tmp, QUEUE)


def sentences(topic):
    """[(section_id, sentence, unit_index)] candidate quotes: whole units and their sentences, 20-300 chars"""
    out = []
    for s in topic.sections:
        for k, u in enumerate(parse.text_units(s.lines)):
            if 20 <= len(u) <= 300:
                out.append((s.id, u, k))
            for sent in re.split(r"(?<=[.;:])\s+", u):
                sent = sent.strip()
                if 20 <= len(sent) <= 300 and sent != u:
                    out.append((s.id, sent, k))
    return out


def rank(cands, parts, n=3):
    """parts: [(text, weight)]. IDF-weighted coverage of the query tokens (+ precision), over the note's own sentences.
    Score alone does not separate right from wrong (a wrong pick can outscore a right one), so every pick is reviewed."""
    docs = [_toks(sent) for _, sent, _ in cands]
    df = collections.Counter(t for d in docs for t in d)
    N = len(docs)

    def idf(t):
        return math.log(1 + N / (1.0 + df.get(t, 0)))
    q = collections.Counter()
    for txt, w in parts:
        for t in _toks(txt):
            q[t] += w
    tot = sum(idf(t) * w for t, w in q.items()) or 1.0
    scored = []
    for (sid, sent, _), d in zip(cands, docs):
        cov = sum(idf(t) * w for t, w in q.items() if t in d) / tot
        prec = sum(idf(t) for t in d if t in q) / (sum(idf(t) for t in d) or 1.0)
        scored.append((0.75 * cov + 0.25 * prec, sid, sent))
    scored.sort(key=lambda x: -x[0])
    seen, out = set(), []
    for sc, sid, sent in scored:
        if sent not in seen:
            seen.add(sent)
            out.append((round(sc, 2), sid, sent))
        if len(out) >= n:
            break
    return out


def mcq_parts(q):
    correct = next((o["text"] for o in q["options"] if o["key"] == q["answer"]), "")
    return [(correct, 2.0), (q.get("explanation", ""), 1.0), (q["stem"], 0.5)]


def verify_quote(topic, sid, quote):
    nq = parse.norm_text(parse.inline_plain(quote))
    sec = next((s for s in topic.sections if s.id == sid), None)
    return bool(sec) and any(nq in u for u in parse.text_units(sec.lines))


def prepare(slug):
    _need_local()
    sd, meta = _seed_dir(slug)
    dst = os.path.join(ENR, slug)
    if os.path.exists(dst):
        sys.exit("%s exists; delete it first if you really want to start over (it may contain reviewed work)" % os.path.relpath(dst, ROOT))
    os.makedirs(dst)
    for f in ("topic.md", "items.json", "meta.json"):
        shutil.copy(os.path.join(sd, f), os.path.join(dst, f))
    shutil.copy(os.path.join(dst, "items.json"), os.path.join(dst, "items.seed.json"))      # frozen reference for the id report
    topic = parse.parse_topic(open(os.path.join(dst, "topic.md"), encoding="utf-8").read())
    items = json.load(open(os.path.join(dst, "items.json"), encoding="utf-8"))
    cands = sentences(topic)
    picks = []
    for kind, parts in (("mcqs", mcq_parts), ("pearls", lambda p: [(p["text"], 1.0)])):
        for it in items[kind]:
            top = rank(cands, parts(it))
            if top:
                it["section"], it["evidence"] = top[0][1], top[0][2]
                it["evidence_auto"] = top[0][0]
            picks.append((kind, it, top))
    auto, todo = len(picks), picks
    open(os.path.join(dst, "items.json"), "w", encoding="utf-8").write(json.dumps(items, ensure_ascii=False, indent=1) + "\n")
    rep = validate.validate_bundle(open(os.path.join(dst, "topic.md"), encoding="utf-8").read(), json.dumps(items), mode="migrate")
    quality = [w for w in rep.warnings if w.code in validate._ITEM_QUALITY]
    lines = ["# work for %s  (topic.md is FROZEN; edit via patch.json)" % slug, "",
             "evidence auto-picked for %d MCQs/pearls (ALL must be reviewed); other item-quality findings: %d" % (auto, len([w for w in quality if w.code != "E-EVIDENCE"])), ""]
    lines.append("sections: " + "; ".join("%s=%s" % (s_.id, s_.title) for s_ in topic.sections))
    lines += ["", "## findings (non-evidence)"]
    for w in quality:
        if w.code != "E-EVIDENCE":
            lines.append("- %s %s" % (w.code, w.msg[:240]))
    lines += ["", "## evidence picks to confirm (patch `set` evidence/section to override; runner-up shown)"]
    for kind, it, top in todo:
        txt = it.get("stem") or it.get("text")
        ans = next((o["text"] for o in it.get("options", []) if o["key"] == it.get("answer")), "")
        lines.append("\n%s `%s` [%s] %s%s" % (kind[:-1].upper(), it["key"], it.get("seed"), txt[:150].replace("\n", " "), (" => " + ans[:70]) if ans else ""))
        for k, (sc, sid, sent) in enumerate(top[:2]):
            lines.append("  %s %.2f [%s] %s" % ("PICK" if k == 0 else "alt ", sc, sid, sent[:230]))
    open(os.path.join(dst, "work.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    q = _load_queue()
    q[slug] = {"state": "todo", "attempts": 0, "auto_evidence": auto, "findings": len(quality)}
    _save_queue(q)
    print("prepared %s: evidence picked for %d items (review all), other findings %d -> %s" % (
        slug, auto, len([w for w in quality if w.code != "E-EVIDENCE"]), os.path.relpath(os.path.join(dst, "work.md"), ROOT)))
    return 0


def apply(slug, patch_file):
    dst = os.path.join(ENR, slug)
    items_p = os.path.join(dst, "items.json")
    items = json.load(open(items_p, encoding="utf-8"))
    patch = json.load(open(patch_file, encoding="utf-8"))
    by_key = {k: {x["key"]: x for x in items[k]} for k in ("cards", "mcqs", "pearls")}
    loc = {key: k for k in by_key for key in by_key[k]}
    seed = json.load(open(os.path.join(dst, "items.seed.json"), encoding="utf-8"))
    seed_ids = {x["key"]: x["id"] for k in ("cards", "mcqs", "pearls") for x in seed[k]}
    for key, fields in (patch.get("set") or {}).items():
        if key not in loc:
            sys.exit("set: unknown key %r" % key)
        bad = {"key", "id"} & set(fields)
        if bad:
            sys.exit("set %s: %s are not editable (ids and keys are kept)" % (key, sorted(bad)))
        by_key[loc[key]][key].update(fields)
        by_key[loc[key]][key].pop("evidence_auto", None) if "evidence" in fields else None
    drops = {}
    for key, reason in (patch.get("drop") or {}).items():
        if key not in loc:
            sys.exit("drop: unknown key %r" % key)
        if reason not in DROP_REASONS:
            sys.exit("drop %s: reason must be one of %s" % (key, DROP_REASONS))
        drops[key] = reason
    for kind in ("cards", "mcqs", "pearls"):
        items[kind] = [x for x in items[kind] if x["key"] not in drops]
    used = {k: {x["key"] for x in items[k]} | {key for key in drops if loc.get(key) == k} for k in ("cards", "mcqs", "pearls")}
    for kind, news in (patch.get("new") or {}).items():
        for n in news:
            if n.get("id") is not None:
                sys.exit("new %s %r: id must be null" % (kind, n.get("key")))
            if n["key"] in used[kind]:
                sys.exit("new %s: key %r already used" % (kind, n["key"]))
            used[kind].add(n["key"])
            n.setdefault("seed", "new")
            items[kind].append(n)
    open(items_p, "w", encoding="utf-8").write(json.dumps(items, ensure_ascii=False, indent=1) + "\n")
    dp = os.path.join(dst, "drops.json")
    prev = json.load(open(dp, encoding="utf-8")) if os.path.exists(dp) else {}
    prev.update({k: {"reason": v, "id": seed_ids.get(k)} for k, v in drops.items()})
    json.dump(prev, open(dp, "w", encoding="utf-8"), indent=1)
    return check(slug)


def check(slug):
    _need_local()
    dst = os.path.join(ENR, slug)
    topic_t = open(os.path.join(dst, "topic.md"), encoding="utf-8").read()
    sd, _ = _seed_dir(slug)
    if topic_t != open(os.path.join(sd, "topic.md"), encoding="utf-8").read():
        print("FAIL topic.md was changed (it is frozen)")
        return 1
    items = json.load(open(os.path.join(dst, "items.json"), encoding="utf-8"))
    seed = json.load(open(os.path.join(dst, "items.seed.json"), encoding="utf-8"))
    drops = json.load(open(os.path.join(dst, "drops.json"), encoding="utf-8")) if os.path.exists(os.path.join(dst, "drops.json")) else {}
    rep = validate.validate_bundle(topic_t, json.dumps(items), mode="migrate")
    topic = parse.parse_topic(topic_t)
    problems = [(e.code, e.msg[:200]) for e in rep.errors]
    problems += [(w.code, w.msg[:200]) for w in rep.warnings if w.code in validate._ITEM_QUALITY]
    # ids: every seed id is either kept or dropped with a reason; nothing invented
    report = {}
    for kind in ("cards", "mcqs", "pearls"):
        sid = {x["id"]: x for x in seed[kind] if x.get("id")}
        cur = {x["id"]: x for x in items[kind] if x.get("id")}
        dropped = {i for i, x in sid.items() if x["key"] in drops}
        lost = set(sid) - set(cur) - dropped
        invented = set(cur) - set(sid)
        edited = [i for i in set(sid) & set(cur) if {k: v for k, v in cur[i].items() if k not in ("evidence_auto",)} != {k: v for k, v in sid[i].items()}]
        skeys = {x["key"] for x in seed[kind]}
        new = [x for x in items[kind] if x["key"] not in skeys]
        report[kind] = {"kept": len(set(sid) & set(cur)), "edited": len(edited), "dropped": len(dropped), "new": len(new)}
        if lost:
            problems.append(("ID-LOST", "%s ids lost without a drop reason: %d" % (kind, len(lost))))
        if invented:
            problems.append(("ID-INVENTED", "%s ids not in the seed: %d" % (kind, len(invented))))
    for x in items["mcqs"] + items["pearls"]:
        if not x.get("evidence") or not verify_quote(topic, x.get("section"), x["evidence"]):
            problems.append(("EVIDENCE", "%s: evidence missing or not found in section %r" % (x["key"], x.get("section"))))
    # concept share is measured over the engine-style cards (recall + concept); authored pairs are kept as the author wrote them
    deck = [c for c in items["cards"] if c.get("deck", True) is not False and c.get("tier") != "authored"]
    if deck and sum(1 for c in deck if c.get("tier") == "concept") / float(len(deck)) < 0.25:
        problems.append(("CONCEPT-SHARE", "fewer than 25%% concept cards among recall+concept cards (%d of %d)" % (sum(1 for c in deck if c.get("tier") == "concept"), len(deck))))
    q = _load_queue()
    st = q.setdefault(slug, {"attempts": 0})
    st["attempts"] = st.get("attempts", 0) + 1
    st["report"] = report
    st["problems"] = len(problems)
    reviewed = os.path.exists(os.path.join(dst, "reviewed.json"))
    st["state"] = ("ok" if reviewed else "checked-unreviewed") if not problems else ("needs-review" if st["attempts"] >= 4 else "running")
    _save_queue(q)
    for p in problems[:25]:
        print("  -", *p)
    print("%s: %s | %s" % (slug, "OK" if not problems else "%d PROBLEM(S)" % len(problems),
                           "; ".join("%s kept %d edited %d dropped %d new %d" % (k, v["kept"], v["edited"], v["dropped"], v["new"]) for k, v in report.items())))
    return 0 if not problems else 1


def approve(slug, who):
    """record that Claude Code reviewed every evidence pick and every finding for this note (the check passes first)"""
    if check(slug) != 0:
        sys.exit("not approved: the check still reports problems")
    json.dump({"reviewed_by": who, "note": "every auto-picked evidence quote was read against the item"},
              open(os.path.join(ENR, slug, "reviewed.json"), "w", encoding="utf-8"))
    return check(slug)


def status():
    q = _load_queue()
    c = collections.Counter(v.get("state") for v in q.values())
    print(dict(c))
    for k, v in sorted(q.items()):
        print(" %-12s %-60s attempts %s problems %s" % (v.get("state"), k, v.get("attempts"), v.get("problems")))
    return 0


def table():
    q = _load_queue()
    print("| slug | state | cards kept/edited/dropped/new | MCQs | pearls |")
    print("|---|---|---|---|---|")
    for k, v in sorted(q.items()):
        r = v.get("report") or {}
        f = lambda kind: "%s/%s/%s/%s" % tuple(r.get(kind, {}).get(x, "-") for x in ("kept", "edited", "dropped", "new"))
        print("| %s | %s | %s | %s | %s |" % (k, v.get("state"), f("cards"), f("mcqs"), f("pearls")))
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    cmd = a[0]
    if cmd == "prepare":
        sys.exit(prepare(a[1]))
    if cmd == "apply":
        sys.exit(apply(a[1], a[2]))
    if cmd == "check":
        sys.exit(check(a[1]))
    if cmd == "approve":
        sys.exit(approve(a[1], a[2] if len(a) > 2 else "claude-code"))
    if cmd == "status":
        sys.exit(status())
    if cmd == "table":
        sys.exit(table())
    sys.exit(__doc__)
