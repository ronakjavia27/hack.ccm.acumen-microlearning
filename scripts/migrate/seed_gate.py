"""DEV-ONLY helper for build_seeds.py: Gate G3 verification and the relink / duplicate-pair reports.
Reads migration_work/seeds (+ golden/before, inventory) and writes only under migration_work/. No LLM, no KV, no network."""
import collections
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
WORK = os.path.join(ROOT, "migration_work")
GOLD = os.path.join(WORK, "golden", "before")


def _gold():
    boot = json.load(open(os.path.join(GOLD, "bootstrap.json"), encoding="utf-8"))
    notes = {n["rel"]: n for n in boot["notes"]}
    html = {}
    for fp in glob.glob(os.path.join(GOLD, "notes", "*.json")):
        j = json.load(open(fp, encoding="utf-8"))
        html[j["rel"]] = j
    return notes, html


def verify(out):
    if os.environ.get("KV_LOCAL") != "1":
        sys.exit("refusing to run without KV_LOCAL=1")
    sys.path.insert(0, HERE)
    sys.path.insert(0, ROOT)
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import dom_compare
    import inventory_items
    from acumen_core.note_bundle import parse, plain, render, validate
    from acumen_core.note_bundle.store import Store

    out = os.path.abspath(out)
    st = Store(out)
    metas = st.scan()
    inv = inventory_items.build()["notes"]
    gold, gold_full = _gold()
    pix = os.path.join(WORK, "seeds_pixel")
    os.makedirs(pix, exist_ok=True)
    fails, rows = [], []
    seen = {"cards": collections.Counter(), "mcqs": collections.Counter(), "pearls": collections.Counter()}
    import build_seeds
    dec = build_seeds.decisions()
    retired = dec["retire"]
    carried_to = collections.defaultdict(list)
    for old_rel, new_rel in retired.items():
        carried_to[new_rel].append(old_rel)
    by_rel = {m["legacy"]["rel"]: m for m in metas}
    for old_rel, new_rel in retired.items():
        al = [a["rel"] for a in by_rel.get(new_rel, {}).get("legacy", {}).get("aliases", [])]
        if old_rel not in al:
            fails.append("%s: retired note is not an alias of %s" % (old_rel, new_rel))
    if set(by_rel) != set(inv) - set(retired):
        fails.append("bundle set != portal notes minus retired: missing %s extra %s" % (sorted(set(inv) - set(retired) - set(by_rel))[:3], sorted(set(by_rel) - set(inv))[:3]))
    for rel, m in sorted(by_rel.items()):
        b = st.load(m["uid"])
        topic = parse.parse_topic(b["topic"])
        items_text = json.dumps(b["items"], ensure_ascii=False)
        items = parse.parse_items(items_text)
        row = {"rel": rel, "shape": m["shape"]}
        # ---- 1. validates in migrate mode
        rep = validate.validate_bundle(b["topic"], items_text, mode="migrate")
        if rep.errors:
            fails.append("%s: validator errors %s" % (rel, [e.code for e in rep.errors][:4]))
        # ---- 2. ids
        for kind, invk in (("cards", "cards"), ("mcqs", "mcqs"), ("pearls", "pearls")):
            have = [x["id"] for x in b["items"][kind] if x.get("id")]
            want = [x["id"] for x in inv[rel][invk]] + [x["id"] for r in carried_to.get(rel, []) for x in inv[r][invk]]
            for i in have:
                seen[kind][i] += 1
            if sorted(have) != sorted(want):
                fails.append("%s: %s ids differ: lost %d, invented %d" % (rel, kind, len(set(want) - set(have)), len(set(have) - set(want))))
        # ---- 3. taxonomy / title / date
        g = gold[rel]
        fm = topic.fm
        # the portal's note title is meta.title (the sidecar/note heading); frontmatter `title` is the page <title> and is
        # proven by the DOM comparison below, so the two are checked against different golden values on purpose
        for k in ("title", "system", "subtopic"):
            if m.get(k) != g[k]:
                fails.append("%s: meta.%s %r != golden %r" % (rel, k, m.get(k), g[k]))
        for k in ("system", "subtopic"):
            if fm.get(k) != g[k]:
                fails.append("%s: frontmatter %s %r != golden %r" % (rel, k, fm.get(k), g[k]))
        if fm.get("date_added") != g["date_added"]:
            fails.append("%s: date_added %r != golden %r" % (rel, fm.get("date_added"), g["date_added"]))
        # ---- 4. words / heads
        pm = plain.to_plain(topic, items)
        words, heads = plain.counts(pm)
        row.update(words=words, gold_words=g["words"], heads=heads, gold_heads=g["heads"])
        row["dw"] = 100.0 * (words - g["words"]) / max(1, g["words"])
        # the 2 html notes without a sidecar are golden-measured on the loader's crude text fallback (portal/loaders.py),
        # which is thinner than the real converter output: reported, not gated (the seed is the better text)
        row["orphan"] = m["legacy"]["id"].lower().endswith(".html")
        if m["shape"] == "html" and not row["orphan"] and (abs(row["dw"]) > 2.0 or abs(heads - g["heads"]) > max(1, int(0.02 * g["heads"]))):
            fails.append("%s: words %d vs %d (%.2f%%), heads %d vs %d" % (rel, words, g["words"], row["dw"], heads, g["heads"]))
        # ---- 5. html notes: DOM identical to the golden html, plus pixel pairs
        if m["shape"] == "html":
            orig = gold_full[rel]["html"]
            rebuilt = render.render_page(topic, items, allow_raw=True)
            _, _, diff = dom_compare.compare(orig, rebuilt)
            changed = [d for d in diff if d[:1] in "+-" and not d.startswith(("---", "+++"))]
            ws = [d for d in changed if d.strip("+- ").startswith("#' '")]
            row["dom_real"] = len(changed) - len(ws)
            row["dom_ws"] = len(ws)
            if row["dom_real"]:
                fails.append("%s: %d real DOM difference(s) vs golden html" % (rel, row["dom_real"]))
            base = os.path.join(pix, rel.replace("/", "__").rsplit(".", 1)[0])
            open(base + ".orig.html", "w", encoding="utf-8", newline="").write(orig)
            open(base + ".rebuilt.html", "w", encoding="utf-8", newline="").write(rebuilt)
        rows.append(row)
    for kind in seen:
        d = [i for i, c in seen[kind].items() if c > 1]
        if d:
            fails.append("%s ids used by more than one bundle: %s" % (kind, d[:3]))
    tied = {k: sum(len(v[k]) for v in inv.values()) for k in ("cards", "mcqs", "pearls")}      # incl. retired notes: they are carried over
    got = {k: sum(seen[k].values()) for k in seen}
    if got != tied:
        fails.append("total tied ids %s != inventory %s" % (got, tied))
    md = [r for r in rows if r["shape"] != "html"]
    html = [r for r in rows if r["shape"] == "html" and not r["orphan"]]
    orph = [r for r in rows if r.get("orphan")]
    print("bundles: %d (html %d, md %d)" % (len(rows), len(html), len(md)))
    print("tied ids in seeds %s == inventory %s" % (got, tied))
    print("html notes: real DOM differences %d file(s); whitespace-only %d file(s); pixel pairs written to %s" % (
        len([r for r in rows if r.get("dom_real")]), len([r for r in rows if r.get("dom_ws")]), os.path.relpath(pix, ROOT)))
    if html:
        print("html words delta: max %.2f%%, mean %.2f%%" % (max(abs(r["dw"]) for r in html), sum(abs(r["dw"]) for r in html) / len(html)))
    print("html notes without sidecar (golden = loader text fallback; not gated): %s" % ", ".join("%s %+.0f%% words, heads %d vs %d" % (r["rel"].rsplit("/", 1)[-1], r["dw"], r["heads"], r["gold_heads"]) for r in orph))
    print("md notes (re-expressed, reported not gated): words delta %s" % ", ".join("%+.0f%%" % r["dw"] for r in md))
    json.dump(rows, open(os.path.join(WORK, "seeds_report", "g3.json"), "w", encoding="utf-8"), indent=1)
    if fails:
        print("\nG3 FAILED (%d):" % len(fails))
        for f in fails[:40]:
            print("  -", f)
        return 1
    print("\nG3 (structural part) PASSED. Still to run: node scripts/migrate/pixel_corpus.js migration_work/seeds_pixel")
    return 0


# ----------------------------------------------------------------------------------------------- reports
_TOK = re.compile(r"[a-z0-9]+")
_STOP = set("the a an of and or to in on for with is are be by as at from that this it its into than then when what which how why does do not no can should".split())


def _toks(s):
    return {t for t in _TOK.findall(s.lower()) if t not in _STOP and len(t) > 2}


def report(out):
    if os.environ.get("KV_LOCAL") != "1":
        sys.exit("refusing to run without KV_LOCAL=1")
    sys.path.insert(0, ROOT)
    from acumen_core.note_bundle import parse, plain
    from acumen_core.note_bundle.store import Store
    import build_seeds

    st = Store(os.path.abspath(out))
    metas = st.scan()
    inv_all = json.load(open(os.path.join(WORK, "inventory.json"), encoding="utf-8"))
    stores = build_seeds.load_stores()
    cand = []
    for m in metas:
        b = st.load(m["uid"])
        cand.append((m, _toks(plain.to_plain(parse.parse_topic(b["topic"]), None))))
    res = {"cards": [], "mcqs": [], "pearls": []}
    tiers = collections.Counter()

    def match(system, subtopic, text):
        tt = _toks(text)
        best = (0.0, None, 0)
        for m, toks in cand:
            ov = len(tt & toks) / float(len(tt) or 1)
            same = 2 if (m["system"] == system and m["subtopic"] == subtopic) else (1 if m["system"] == system else 0)
            key = (ov + 0.15 * same)
            if key > best[0]:
                best = (key, m, ov, same)
        return best

    for kind, getter in (("cards", lambda d: (stores["cards"][d["id"]], stores["cards"][d["id"]]["front"] + " " + stores["cards"][d["id"]]["back"])),
                         ("mcqs", lambda d: (stores["mcqs"][d["id"]], stores["mcqs"][d["id"]]["stem"] + " " + stores["mcqs"][d["id"]].get("explanation", ""))),
                         ("pearls", lambda d: (stores["pearls"][d["id"]], stores["pearls"][d["id"]]["pearl"]))):
        for d in inv_all["dangling"][kind]:
            obj, text = getter(d)
            system = obj.get("system") or d.get("system") or ""
            subtopic = obj.get("subtopic") or d.get("subtopic") or ""
            if kind == "mcqs":
                system, subtopic = os.path.splitext(d.get("store", ""))[0].split("/")[-2:-1] and (d["store"].split("/")[-2], os.path.splitext(d["store"])[0].split("/")[-1]) or ("", "")
            score, m, ov, same = match(system, subtopic, text)
            tier = "high" if (ov >= 0.8 and same == 2) else ("medium" if ov >= 0.6 else "none")
            tiers[(kind, tier)] += 1
            res[kind].append({"id": d["id"], "reason": d.get("reason"), "tier": tier, "overlap": round(ov, 2),
                              "same_taxonomy": same, "candidate": m["legacy"]["rel"] if (m and tier != "none") else None,
                              "text": text[:140]})
    json.dump(res, open(os.path.join(WORK, "seeds_report", "relink.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    drop = {k: [d["id"] for d in inv_all["dangling"][k]] for k in ("cards", "mcqs", "pearls")}
    if build_seeds.decisions()["drop_dangling"]:
        json.dump({"_about": "owner decision (Phase 3 sign-off): these belong to no current note and are NOT migrated. They stay in the legacy stores "
                             "until the cutover, where deleting them needs a go-ahead of its own.", **drop},
                  open(os.path.join(WORK, "seeds_report", "drop_dangling.json"), "w", encoding="utf-8"), indent=1)
        print("dropped by owner decision (not migrated, deleted from legacy stores only at cutover): %s" % {k: len(v) for k, v in drop.items()})
    print("relink matcher (informational; nothing is attached):")
    for kind in res:
        print("  %-6s dangling %3d: high %3d, medium %3d, none %3d" % (kind, len(res[kind]), tiers[(kind, "high")], tiers[(kind, "medium")], tiers[(kind, "none")]))
    # ---- duplicate pairs and md-only notes (Q4 / Q7)
    lines = ["# Phase 3 seed report: legacy md notes and duplicate pairs (for your decision)", ""]
    by_rel = {m["legacy"]["rel"]: m for m in metas}
    lines.append("## The 11 non-html notes (all converted to bundles, ids kept)")
    lines.append("")
    lines.append("| id | system / subtopic | shape | words | MCQs | cards | pearls |")
    lines.append("|---|---|---|---|---|---|---|")
    for m in sorted(metas, key=lambda x: x["legacy"]["rel"]):
        if m["shape"] == "html":
            continue
        b = st.load(m["uid"])
        w = plain.counts(plain.to_plain(parse.parse_topic(b["topic"]), None))[0]
        lines.append("| `%s` | %s / %s | %s | %d | %d | %d | %d |" % (m["legacy"]["id"][:70], m["system"], m["subtopic"], m["shape"], w,
                                                                    len(b["items"]["mcqs"]), len(b["items"]["cards"]), len(b["items"]["pearls"])))
    lines += ["", "## Same-topic pairs inside the portal today (html note vs legacy md note)", "",
              "Decision needed per pair: keep both / retire the old one (its MCQs move to the survivor).", ""]
    html_notes = [m for m in metas if m["shape"] == "html"]
    for m in sorted(metas, key=lambda x: x["legacy"]["rel"]):
        if m["shape"] == "html":
            continue
        tt = _toks(m["title"])
        best = max(((len(tt & _toks(h["title"])) / float(len(tt) or 1), h) for h in html_notes), key=lambda x: x[0])
        if best[0] >= 0.5 or (m["system"], m["subtopic"]) == (best[1]["system"], best[1]["subtopic"]):
            lines.append("- `%s` (%s)  <->  `%s` (%s); title overlap %.0f%%, same taxonomy: %s" % (
                m["legacy"]["id"][:60], m["shape"], best[1]["legacy"]["id"], best[1]["slug"], 100 * best[0],
                (m["system"], m["subtopic"]) == (best[1]["system"], best[1]["subtopic"])))
    open(os.path.join(WORK, "seeds_report", "decisions.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("wrote migration_work/seeds_report/{relink.json,decisions.md}")
    return 0
