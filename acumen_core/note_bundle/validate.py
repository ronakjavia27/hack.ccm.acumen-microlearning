"""The gate: validate a topic.md + items.json pair (stdlib only; the chat skill ships a generated copy).

    report = validate_bundle(topic_text, items_text, mode="chat", store=None)
    report.ok          -> no E-level issue
    report.issues      -> list of parse.Issue (code, file, line, msg)
    report.render()    -> human text, the same text the ingester writes to <file>.reject.txt

Modes
  chat     chat-authored bundle, strict. Raw `::: html` forbidden. (The skill runs this.)
  ingest   same rules as chat, plus the store checks (slug, uid, rev, key rename, churn).
  migrate  seed bundles built from existing notes: raw blocks allowed if they pass the HTML contract,
           taxonomy and item-quality findings are reported as warnings instead of errors (existing
           items were never held to these rules); structure, rendering and grounding of ids still hard.

`store` is optional and duck-typed: find_by_slug(slug) -> uid|None and load(uid) -> {"meta":{...},"items":
{"cards":[...],"mcqs":[...],"pearls":[...]}}|None. Without it the store checks are skipped.
"""

import json
import os
import re

from . import parse, render, spec
from . import svg as _svg
from .parse import Issue, RenderError

_NOTA = re.compile(r"\b(all|none)\s+of\s+the\s+(above|these)\b|\bboth\s+[a-e]\s+and\s+[a-e]\b|\ball\s+the\s+above\b|\b[a-e]\s+and\s+[a-e]\s+(only|above)\b", re.I)
_TOKEN = re.compile(r"[a-z0-9]+")
_LABEL = re.compile(r"\*\*[^*\n]{2,40}?(?::\*\*|\*\*:)")
_META = re.compile("|".join(spec.META_PATTERNS), re.I)

_ITEM_QUALITY = ("E-CARD-FRONT", "E-CARD-BACK", "E-CARD-DUP", "E-CARD-COUNT", "E-CARD-SUBTOPIC", "E-MCQ-OPTS", "E-MCQ-LEN",
                 "E-MCQ-NOTA", "E-MCQ-EXPL", "E-MCQ-DUP", "E-MCQ-COUNT", "E-PEARL-LEN", "E-PEARL-DUP", "E-PEARL-COUNT",
                 "E-EVIDENCE", "E-NUM", "E-TAXON", "E-CARD-MEGA", "E-META")

_vocab = None
VOCAB_OVERRIDE = None          # the generated single-file validator (chat skill) injects the vocabulary here


def _vocabulary():
    global _vocab
    if VOCAB_OVERRIDE is not None:
        return VOCAB_OVERRIDE
    if _vocab is None:
        path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "subtopics.json")
        try:
            with open(path, encoding="utf-8") as f:
                _vocab = json.load(f)
        except (OSError, ValueError):
            _vocab = {}
    return _vocab


class Report:
    def __init__(self):
        self.issues = []
        self.topic = None
        self.items = None
        self.topic_text = ""
        self.items_text = ""
        self.stats = {}

    @property
    def errors(self):
        return [i for i in self.issues if i.severity == "E"]

    @property
    def warnings(self):
        return [i for i in self.issues if i.severity == "W"]

    @property
    def ok(self):
        return not self.errors

    def codes(self):
        return sorted({i.code for i in self.errors})

    def render(self):
        lines = []
        for sev, group in (("ERRORS", self.errors), ("WARNINGS", self.warnings)):
            if group:
                lines.append("%s (%d)" % (sev, len(group)))
                lines += ["  - %r" % i for i in group]
        return "\n".join(lines) if lines else "OK"

    def as_dict(self):
        return {"ok": self.ok, "errors": [i.as_dict() for i in self.errors], "warnings": [i.as_dict() for i in self.warnings],
                "stats": self.stats}


def _norm_key(s):
    return " ".join(_TOKEN.findall(parse.norm_text(parse.inline_plain(str(s))).lower()))


def _jaccard(a, b):
    sa, sb = set(a.split()), set(b.split())
    return len(sa & sb) / float(len(sa | sb)) if sa and sb else 0.0


def validate_bundle(topic_text, items_text, mode="chat", store=None, config=None, allow_churn=None):
    cfg = dict(config or {})
    rep = Report()
    iss = rep.issues
    migrate = mode == "migrate"

    topic = parse.parse_topic(topic_text, "topic.md")
    items = parse.parse_items(items_text, "items.json")
    rep.topic, rep.items = topic, items
    rep.topic_text = topic.text
    rep.items_text = items_text
    iss += topic.issues + items.issues
    if topic.flags or items.flags:
        iss.append(Issue("W-NORMALISED", "normalised %s" % ", ".join(sorted(set(topic.flags + items.flags)))))

    def add(code, msg, file="", line=0):
        """item-quality findings are warnings in migrate mode"""
        sev = "W" if (migrate and code in _ITEM_QUALITY) else None
        iss.append(Issue(code, msg, file, line, sev))

    # ---- headers must agree
    if topic.header and items.header:
        for k in ("slug", "uid", "rev", "dialect"):
            if topic.header[k] != items.header[k]:
                iss.append(Issue("E-HDR", "topic.md and items.json disagree on %s: %r vs %r" % (k, topic.header[k], items.header[k]), "items.json", 1))
    hdr = topic.header or items.header
    stored = None
    if hdr:
        if not re.match(spec.SLUG_RE, hdr["slug"]):
            iss.append(Issue("E-SLUG", "slug %r must be lowercase letters, digits and hyphens, 3-64 chars" % hdr["slug"], "topic.md", 1))
        if store is not None:
            if hdr["uid"] is None:
                other = store.find_by_slug(hdr["slug"])
                if other:
                    iss.append(Issue("E-SLUG", "slug %r is already used by note %s; to update it, export it from the console (uid and rev are filled in)" % (hdr["slug"], other), "topic.md", 1))
                if hdr["rev"] != 0:
                    iss.append(Issue("E-STALE", "a new note must have rev 0", "topic.md", 1))
            else:
                stored = store.load(hdr["uid"])
                if stored is None:
                    iss.append(Issue("E-UID-UNKNOWN", "uid %r is not in the store" % hdr["uid"], "topic.md", 1))
                else:
                    if stored["meta"].get("slug") != hdr["slug"]:
                        iss.append(Issue("E-SLUG", "slug cannot change on update (stored: %r)" % stored["meta"].get("slug"), "topic.md", 1))
                    if stored["meta"].get("rev") != hdr["rev"]:
                        iss.append(Issue("E-STALE", "header rev %s but stored rev is %s: the note was edited since you exported it; export again" % (hdr["rev"], stored["meta"].get("rev")), "topic.md", 1))

    if topic.header is None or not topic.fm or items.header is None:
        return rep                                       # nothing else is meaningful without the basics

    # ---- kind (theory = absent) must match the store this note is ingested into
    kind = topic.fm.get("kind") or "theory"
    practical, guideline = kind == "practical", kind == "guideline"
    if store is not None and kind in ("theory",) + spec.KINDS:
        store_kind = getattr(store, "kind", "theory")
        if store_kind != kind:
            iss.append(Issue("E-KIND", "this is a %s note but the store is the %s store" % (kind, store_kind), "topic.md"))
        elif guideline:
            sf = source_stem(topic.fm.get("source_file"))
            for m in store.scan() if hasattr(store, "scan") else ():
                if sf and m.get("uid") != hdr["uid"] and source_stem(m.get("source_file")) == sf:
                    iss.append(Issue("E-GL-SOURCE", "source_file %r already belongs to guideline %r (uid %s): export that one and update it" % (topic.fm["source_file"], m.get("slug"), m.get("uid")), "topic.md"))
    if stored is not None and guideline and source_stem(stored["meta"].get("source_file")) != source_stem(topic.fm.get("source_file")):
        iss.append(Issue("E-GL-SOURCE", "source_file cannot change on update (stored: %r)" % stored["meta"].get("source_file"), "topic.md"))
    if practical:
        cfg.setdefault("card_count", (0, spec.CARD_COUNT[1]))
        cfg.setdefault("mcq_min", 0)
        cfg.setdefault("pearl_min", 0)

    # ---- taxonomy
    vocab = _vocabulary()
    system, subtopic = topic.fm.get("system"), topic.fm.get("subtopic")
    systems = set(vocab) | set(spec.EXTRA_SYSTEMS)
    if practical:
        if not (isinstance(system, str) and re.match(spec.SAFE_NAME_RE, system) and system == system.strip()):
            add("E-TAXON", "practical system (tile name) %r must be 2-80 characters without / \\ : * ? \" < > |" % (system,), "topic.md")
    elif system not in systems:
        add("E-TAXON", "system %r is not a known system (%s)" % (system, ", ".join(sorted(systems))), "topic.md")
    if not (isinstance(subtopic, str) and re.match(spec.SAFE_NAME_RE, subtopic)) or subtopic != subtopic.strip():
        add("E-TAXON", "subtopic %r must be 2-80 characters without / \\ : * ? \" < > | (it becomes a folder and deck file name)" % (subtopic,), "topic.md")
    elif not practical and system in vocab and subtopic not in vocab[system]:
        iss.append(Issue("W-TAXON", "subtopic %r is not in the vocabulary for %s: a new folder/deck will be created (known: %s)" % (subtopic, system, "; ".join(vocab[system][:12])), "topic.md"))

    # ---- trial render (validates directives, tables, inline markup, URLs, attributes, raw policy)
    allow_raw = migrate
    page = None
    if not all(k in topic.fm and isinstance(topic.fm[k], (str, list)) for k in spec.FRONTMATTER_REQUIRED):
        return rep                                       # E-FM already reported; the page cannot be rendered
    try:
        page = render.render_page(topic, items, allow_raw=allow_raw, with_template=False)
    except RenderError as ex:
        iss.append(Issue(ex.code, ex.msg, "topic.md", ex.line))
    if allow_raw and page is not None:
        _check_raw(topic, iss)
    if page is not None:
        _check_figures(topic, iss, rep)
    if guideline:
        _check_guideline(topic, iss, rep)

    # ---- topic quality
    from . import plain as _plain
    plain_md = _plain.to_plain(topic, None)               # topic words only: card text is not topic content
    words, _heads = _plain.counts(plain_md)
    rep.stats.update({"words": words, "sections": len(topic.sections), "bytes": len(topic.text.encode("utf-8"))})
    min_words = spec.PRACTICAL_MIN_WORDS if practical else spec.MIN_TOPIC_WORDS
    min_secs = spec.PRACTICAL_MIN_SECTIONS if practical else spec.MIN_SECTIONS
    if words < min_words or len(topic.sections) < min_secs:
        iss.append(Issue("E-THIN", "topic has %d words in %d sections (needs >= %d words and >= %d sections)" % (words, len(topic.sections), min_words, min_secs), "topic.md"))
    cites = set()
    refs = 0
    for s in topic.sections:
        in_refs = False
        for ln in s.lines:
            cites.update(int(x) for x in re.findall(r"\[\^(\d+)\]", ln))
            if ln.startswith("::: refs"):
                in_refs = True
            elif in_refs and ln.strip() == ":::":
                in_refs = False
            elif in_refs and ln.strip():
                refs += 1
    for f in topic.fm.get("chips", []) + [topic.fm.get("subtitle", ""), topic.fm.get("footer", "")]:
        cites.update(int(x) for x in re.findall(r"\[\^(\d+)\]", str(f)))
    if not cites:
        iss.append(Issue("W-NO-CITES", "no [^N] citations in the topic", "topic.md"))
    elif not refs or max(cites) > refs:
        iss.append(Issue("E-CITE", "citation [^%d] has no matching entry in the `::: refs` list (%d entries)" % (max(cites), refs), "topic.md"))

    # ---- items
    section_ids = {s.id for s in topic.sections}
    units = {s.id: [parse.norm_text(u) for u in parse.text_units(s.lines)] for s in topic.sections}
    tnums = parse.topic_numbers(topic)
    _check_items(rep, items, section_ids, units, tnums, page_directive=_has_flash_directive(topic), system=system,
                 cfg=cfg, add=add, migrate=migrate)

    # ---- store-relative checks
    if stored is not None:
        _check_identity(rep, items, stored, allow_churn if allow_churn is not None else spec.CHURN_MAX, migrate)
    rep.stats.update({"cards": len(items.cards), "mcqs": len(items.mcqs), "pearls": len(items.pearls)})
    return rep


def source_stem(name):
    """File name without its extension: the key that ties a guideline page to its saved row, pearls and old summary."""
    return re.sub(r"\.[A-Za-z0-9]+$", "", str(name or "")).strip()


def _check_guideline(topic, iss, rep):
    """Rules of kind guideline: summary first, every recommendation graded and numbered once, key numbers point somewhere."""
    def bad(code, msg, line=0):
        iss.append(Issue(code, msg, "topic.md", line))

    first = topic.sections[0] if topic.sections else None
    if first is None or first.id != spec.SUMMARY_SECTION or not any(re.match(r"^> \[!pearl\]\s*\S", ln) for ln in first.lines):
        bad("E-GL-SUMMARY", "the first section must be `## Bottom line {#%s toc=\"Bottom line\"}` with a `> [!pearl] ...` summary" % spec.SUMMARY_SECTION,
            first.line if first else 0)
    recs, numbers = {}, []
    for s in topic.sections:
        k = 0
        while k < len(s.lines):
            ln, lno = s.lines[k], s.line + 1 + k
            if ln.startswith("::: trial") or ln.startswith("::: numbers"):
                end = next((j for j in range(k + 1, len(s.lines)) if s.lines[j].strip() == ":::"), len(s.lines))
                body = s.lines[k + 1:end]
                if ln.startswith("::: numbers"):
                    numbers += [(lno + 1 + n, [p.strip() for p in x[2:].split(" | ")]) for n, x in enumerate(body) if x.startswith("- ")]
                    if s.id != spec.SUMMARY_SECTION:
                        bad("E-GL-NUM", "`::: numbers` belongs in the Bottom line section", lno)
                else:
                    _check_rec(body, lno, recs, bad)
                k = end
            k += 1
    if not recs:
        bad("E-GL-REC", "no recommendation (`::: trial` with `meta: Rec 1`) on the page")
    if not numbers:
        bad("W-GL-NUM", "no `::: numbers` block in the Bottom line section: the page shows no Numbers to know")
    if len(numbers) > spec.NUMBERS_MAX:
        bad("E-GL-NUM", "%d key numbers; at most %d" % (len(numbers), spec.NUMBERS_MAX))
    for lno, parts in numbers:
        if len(parts) != 3:
            continue                                                  # the trial render already said so
        if parts[2] not in recs:
            bad("E-GL-NUM", "key number %r points to %r, which is not a recommendation on this page" % (parts[0], parts[2]), lno)
            continue
        miss = _digits(parts[0]) - _digits(recs[parts[2]])
        if miss:
            bad("W-GL-NUM", "key number %r: %s is not in the wording of %s" % (parts[0], ", ".join(sorted(miss)), parts[2]), lno)
    by = {}
    for r in recs:
        m = re.match(r"^(\w+) (\d{1,3})[A-Za-z]?$", r)        # plain running numbers only; "4.2.1" schemes have no fixed next number
        if m:
            by.setdefault(m.group(1), set()).add(int(m.group(2)))
    for kind, have in sorted(by.items()):
        gaps = sorted(set(range(1, max(have) + 1)) - have)
        if gaps:
            bad("W-GL-GAP", "%d %s numbers are missing between 1 and %d: %s" % (len(gaps), kind, max(have), ", ".join(map(str, gaps))))
    rep.stats["recommendations"] = len(recs)


def _digits(s):
    return set(re.findall(r"\d+(?:\.\d+)?", parse.norm_text(parse.inline_plain(s)).replace(",", "")))


def _check_rec(body, lno, recs, bad):
    tags, text, meta = [], "", ""
    for ln in body:
        key, _, v = ln.partition(": ")
        if key.startswith("tag "):
            tags.append(v.strip())
        elif key == "t":
            text = v.strip()
        elif key == "meta":
            meta = v.strip()
    name = meta or "recommendation"
    if not re.match(spec.REC_META_RE, meta):
        bad("E-GL-REC", "%s: `meta:` must read `Rec 12`, `Rec 4.2`, `BPA 3`, `GPS 1`, `CQ 2`, `Statement 5` or `Item 7`" % name, lno)
    elif render.rec_id(meta) in [render.rec_id(r) for r in recs]:
        bad("E-GL-REC", "%s appears twice" % meta, lno)
    else:
        recs[meta] = text
    if not text:
        bad("E-GL-REC", "%s has no statement (`t:` line)" % name, lno)
    grade = re.sub(r",\s*against$", "", tags[0], flags=re.I) if tags else ""
    if grade.lower() not in [g.lower() for g in spec.REC_STRENGTHS]:
        bad("E-GL-REC", "%s: the first tag must be its strength (%s; add \", against\" for a recommendation against), got %r"
            % (name, ", ".join(spec.REC_STRENGTHS), tags[0] if tags else None), lno)


def _has_flash_directive(topic):
    return any(ln.startswith("::: flashcards") for s in topic.sections for ln in s.lines)


def _check_figures(topic, iss, rep):
    """Figure warnings (the render already rejected malformed figures): no caption, text too small on a phone."""
    n = 0
    for s in topic.sections:
        k = 0
        while k < len(s.lines):
            ln = s.lines[k]
            if ln.startswith("::: figure"):
                end = next((j for j in range(k + 1, len(s.lines)) if s.lines[j].strip() == ":::"), len(s.lines))
                lno = s.line + 1 + k
                m = re.match(r"^::: figure\s*(.*?)\s*$", ln)
                try:
                    fid, _wide, alt, caption, body = render.figure_parts(m.group(1), s.lines[k + 1:end], lno)
                    info = _svg.sanitize(body, fid, alt)
                except (RenderError, _svg.FigError):
                    k = end + 1
                    continue
                n += 1
                if not caption:
                    iss.append(Issue("W-FIG-CAPTION", "figure %s has no caption line before its <svg>" % fid, "topic.md", lno))
                if info["min_font"] is not None and info["min_font"] < _svg.SMALL_TEXT_PX:
                    iss.append(Issue("W-FIG-SMALLTEXT", "figure %s: its smallest text renders at about %.1f px on a 390 px wide phone (minimum %g): raise font-size or draw on a narrower viewBox" % (fid, info["min_font"], _svg.SMALL_TEXT_PX), "topic.md", lno))
                k = end + 1
                continue
            k += 1
    if n:
        rep.stats["figures"] = n


def _check_raw(topic, iss):
    """migrate mode: a raw ::: html block must pass the HTML topic contract's external-resource rules."""
    try:
        from acumen_core.html_topic_check import _EXTERNAL
    except Exception:                                             # noqa: BLE001 - validator copy without the module
        iss.append(Issue("E-RAW", "raw blocks cannot be contract-checked here", "topic.md"))
        return
    for s in topic.sections:
        raw, on, start = [], False, 0
        for k, ln in enumerate(s.lines):
            if ln.startswith("::: html"):
                on, raw, start = True, [], s.line + 1 + k
            elif on and ln.strip() == ":::":
                on = False
                frag = "\n".join(raw)
                for pat, why in _EXTERNAL:
                    if re.search(pat, frag, re.I):
                        iss.append(Issue("E-RAW", "raw block breaks the HTML contract: %s" % why, "topic.md", start))
            elif on:
                raw.append(ln)


# ----------------------------------------------------------------------------- items


def _want(d, key, typ, kind, idx, add_issue, optional=False):
    v = d.get(key)
    if v is None and optional:
        return None
    if not isinstance(v, typ) or (typ is str and not v.strip()):
        add_issue("E-ITEM", "%s[%d] (%s): %r must be a non-empty %s" % (kind, idx, d.get("key", "?"), key, typ.__name__))
        return None
    return v


def _check_items(rep, items, section_ids, units, tnums, page_directive, system, cfg, add, migrate):
    iss = rep.issues

    def bad(code, msg):
        iss.append(Issue(code, msg, "items.json"))

    keys_seen = {"cards": {}, "mcqs": {}, "pearls": {}}

    def common(kind, idx, d):
        if not isinstance(d, dict):
            bad("E-ITEM", "%s[%d] is not an object" % (kind, idx))
            return False
        k = d.get("key")
        if not isinstance(k, str) or not re.match(spec.KEY_RE, k):
            bad("E-ITEM", "%s[%d]: key %r must be a lowercase-hyphen slug (2-64 chars)" % (kind, idx, k))
            return False
        if k in keys_seen[kind]:
            bad("E-KEY-DUP", "%s key %r used twice (positions %d and %d)" % (kind, k, keys_seen[kind][k], idx))
        keys_seen[kind].setdefault(k, idx)
        if d.get("id") is not None and not isinstance(d["id"], str):
            bad("E-ITEM", "%s %r: id must be null or a string (ids are owned by the ingester)" % (kind, k))
        sec = d.get("section")
        if sec is not None and sec not in section_ids:
            bad("E-SECTION", "%s %r: section %r is not a section id of topic.md (%s)" % (kind, k, sec, ", ".join(sorted(section_ids))))
        return True

    # ---------------- cards
    deck, page_cards = [], 0
    for i, c in enumerate(items.cards):
        if not common("cards", i, c):
            continue
        front, back = _want(c, "front", str, "cards", i, bad), _want(c, "back", str, "cards", i, bad)
        if c.get("tier", "recall") not in spec.TIERS:
            bad("E-ITEM", "cards %r: tier must be one of %s" % (c["key"], ", ".join(spec.TIERS)))
        for flag in ("page", "deck"):
            if flag in c and not isinstance(c[flag], bool):
                bad("E-ITEM", "cards %r: %s must be true or false" % (c["key"], flag))
        if c.get("page") is True:
            page_cards += 1
        if front is None or back is None:
            continue
        if c.get("deck", True) is False:
            continue                                                  # page-only card: shown on the page, not in decks
        deck.append(c)
        _card_rules(c, front, back, tnums, add)
        if c.get("subtopic") not in (None, ""):
            if not (isinstance(c["subtopic"], str) and re.match(spec.SAFE_NAME_RE, c["subtopic"])):
                add("E-CARD-SUBTOPIC", "card %r: subtopic %r is not a safe deck name" % (c["key"], c["subtopic"]), "items.json")
    lo, hi = cfg.get("card_count", spec.CARD_COUNT)
    if not (lo <= len(deck) <= hi):
        add("E-CARD-COUNT", "%d deck cards; need %d-%d" % (len(deck), lo, hi), "items.json")
    if page_directive and page_cards == 0:
        iss.append(Issue("E-CARD-PAGE", "topic.md has `::: flashcards from=items` but no card has \"page\": true", "items.json"))
    if page_cards and not page_directive:
        iss.append(Issue("E-CARD-PAGE", "cards have \"page\": true but topic.md has no `::: flashcards from=items` block", "topic.md"))
    fronts = [(c["key"], _norm_key(c["front"])) for c in deck if isinstance(c.get("front"), str)]
    for a in range(len(fronts)):
        for b in range(a + 1, len(fronts)):
            if fronts[a][1] == fronts[b][1] or _jaccard(fronts[a][1], fronts[b][1]) >= spec.CARD_DUP_JACCARD:
                add("E-CARD-DUP", "cards %r and %r have (nearly) the same front" % (fronts[a][0], fronts[b][0]), "items.json")
    if deck and sum(1 for c in deck if c.get("tier") == "concept") / float(len(deck)) < spec.CONCEPT_SHARE_MIN:
        iss.append(Issue("W-CONCEPT-SHARE", "fewer than %d%% concept-tier cards" % int(spec.CONCEPT_SHARE_MIN * 100), "items.json"))

    # ---------------- MCQs
    stems = {}
    answers = []
    longest = []
    for i, q in enumerate(items.mcqs):
        if not common("mcqs", i, q):
            continue
        stem = _want(q, "stem", str, "mcqs", i, bad)
        expl = _want(q, "explanation", str, "mcqs", i, bad)
        sec = _want(q, "section", str, "mcqs", i, bad)
        opts = q.get("options")
        if not isinstance(opts, list) or not all(isinstance(o, dict) and isinstance(o.get("key"), str) and isinstance(o.get("text"), str) for o in opts):
            bad("E-ITEM", "mcqs %r: options must be a list of {key, text}" % q["key"])
            continue
        if q.get("difficulty") not in (None,) + spec.DIFFICULTIES:
            bad("E-ITEM", "mcqs %r: difficulty must be one of %s" % (q["key"], ", ".join(spec.DIFFICULTIES)))
        if q.get("status") not in (None, "draft", "published", "rejected"):
            bad("E-ITEM", "mcqs %r: status must be null, draft, published or rejected" % q["key"])
        okeys = [o["key"] for o in opts]
        texts = [o["text"].strip() for o in opts]
        probs = mcq_option_problems(opts, q.get("answer"))
        for code, msg in probs:
            add(code, "mcq %r: %s" % (q["key"], msg), "items.json")
        if any(c == "E-MCQ-OPTS" for c, _ in probs):
            continue
        ai = okeys.index(q["answer"])
        answers.append(q["answer"])
        longest.append(len(texts[ai]) > max([len(t) for j, t in enumerate(texts) if j != ai] or [0]))
        if expl is not None and len(expl.strip()) < spec.MCQ_EXPL_MIN:
            add("E-MCQ-EXPL", "mcq %r: explanation shorter than %d characters" % (q["key"], spec.MCQ_EXPL_MIN), "items.json")
        if stem is not None:
            ns = _norm_key(stem)
            if ns in stems:
                add("E-MCQ-DUP", "mcqs %r and %r have the same stem" % (stems[ns], q["key"]), "items.json")
            stems.setdefault(ns, q["key"])
        _evidence(q, "mcqs", sec, units, add)
        if "calc" in q and not isinstance(q["calc"], bool):
            bad("E-ITEM", "mcqs %r: calc must be true or false" % q["key"])
        for n in sorted(parse.numbers_in(texts[ai]) - tnums):
            if q.get("calc") is True:        # declared calculation question: the correct option is computed, so it cannot be quoted
                iss.append(Issue("W-NUM", "mcq %r: computed answer %s is not in the topic (calc=true; show the working in the explanation)" % (q["key"], n), "items.json"))
            else:
                add("E-NUM", "mcq %r: number %s in the correct option does not appear in the topic (if it is computed from numbers in the stem, set \"calc\": true and show the working in the explanation)" % (q["key"], n), "items.json")
        for n in sorted(parse.numbers_in(" ".join(t for j, t in enumerate(texts) if j != ai) + " " + (expl or "")) - tnums):
            iss.append(Issue("W-NUM", "mcq %r: number %s (explanation/distractor) does not appear in the topic" % (q["key"], n), "items.json"))
    if len(longest) >= 6 and sum(longest) / float(len(longest)) > spec.MCQ_LENGTH_TELL_MAX:
        iss.append(Issue("W-MCQ-LENGTH-TELL", "the correct option is the longest in %d of %d MCQs; lengthen distractors or shorten the answer" % (sum(longest), len(longest)), "items.json"))
    if len(items.mcqs) < cfg.get("mcq_min", spec.MCQ_MIN):
        add("E-MCQ-COUNT", "%d MCQs; need at least %d" % (len(items.mcqs), cfg.get("mcq_min", spec.MCQ_MIN)), "items.json")
    if len(answers) >= 8:
        top = max(answers.count(x) for x in set(answers))
        if top / float(len(answers)) > 0.5:
            iss.append(Issue("W-MCQ-ANSWER-SPREAD", "one answer letter is correct in %d of %d MCQs" % (top, len(answers)), "items.json"))

    # ---------------- pearls
    seen = {}
    for i, p in enumerate(items.pearls):
        if not common("pearls", i, p):
            continue
        text = _want(p, "text", str, "pearls", i, bad)
        sec = _want(p, "section", str, "pearls", i, bad)
        if text is None:
            continue
        if not (spec.PEARL_LEN[0] <= len(text.strip()) <= spec.PEARL_LEN[1]):
            add("E-PEARL-LEN", "pearl %r: %d characters (allowed %d-%d)" % (p["key"], len(text.strip()), *spec.PEARL_LEN), "items.json")
        nk = _norm_key(text)
        if nk in seen:
            add("E-PEARL-DUP", "pearls %r and %r are the same" % (seen[nk], p["key"]), "items.json")
        seen.setdefault(nk, p["key"])
        _evidence(p, "pearls", sec, units, add)
        for n in sorted(parse.numbers_in(text) - tnums):
            add("E-NUM", "pearl %r: number %s does not appear in the topic" % (p["key"], n), "items.json")
    if len(items.pearls) < cfg.get("pearl_min", spec.PEARL_MIN):
        add("E-PEARL-COUNT", "%d pearls; need at least %d" % (len(items.pearls), cfg.get("pearl_min", spec.PEARL_MIN)), "items.json")

    # ---------------- editorial meta-text (topic and every learner-visible item text)
    _meta_check(rep.topic_text or "", items, add)


_WORDS = re.compile(r"[A-Za-z0-9\u00C0-\u024F%\u00b5.<>\u2265\u2264\u00b1/-]+")


def _plain_norm(s):
    return re.sub(r"\W+", " ", (s or "").lower()).strip()


def card_front_problem(front):
    """None if the front is a real question/prompt, else the reason (mirrors flashcard_engine.front_problem)."""
    f = (front or "").strip()
    if not f:
        return "empty front"
    if len(f) > spec.CARD_FRONT_MAX:
        return "front too long"
    n = len(_WORDS.findall(f))
    first = (_plain_norm(f).split() or [""])[0]
    if first in spec.IMPERATIVES:
        return None if n >= spec.CARD_FRONT_MIN_WORDS_IMPERATIVE else "front too short"
    if n < spec.CARD_FRONT_MIN_WORDS:
        return "front too short"
    if not (f.endswith("?") or first in spec.QUESTION_WORDS):
        return "front is not a question"
    return None


def infer_tier(card):
    if card.get("tier") in spec.TIERS:
        return card["tier"]
    return "concept" if len(card.get("back", "")) > 250 else "recall"


def card_back_problem(card):
    """None if the answer is substantive and well-formed for its tier (mirrors flashcard_engine.back_problem)."""
    f, b = card.get("front", ""), (card.get("back") or "").strip()
    if not b:
        return "empty back"
    if "\n---" in b or b.startswith("---"):
        return "divider in back"
    nb, nf = _plain_norm(b), _plain_norm(f)
    if nf and (nb.startswith(nf) or nf in nb[:len(nf) + 20]):
        return "question repeated in back"
    if b.count("|") >= 6 or "| :---" in b or "| ---" in b:
        return "pasted table"
    tier = infer_tier(card)
    if tier == "authored":
        return "back too long" if len(b) > spec.CARD_BACK_AUTHORED_MAX else None
    if tier == "recall":
        lo, hi = spec.CARD_BACK["recall"]
        if len(b) < lo or len(_WORDS.findall(b)) < spec.CARD_BACK_MIN_WORDS:
            return "recall answer too thin"
        if len(b) > hi:
            return "recall answer too long (make it a concept card)"
        return None
    lo, hi = spec.CARD_BACK["concept"]
    if len(b) < lo:
        return "concept answer too thin"
    if len(b) > hi:
        return "concept answer too long"
    if len([p for p in re.split(r"(?<=[.;:!?])\s+|\n+", b) if len(p.strip()) > 8]) < 2:
        return "concept answer is one fragment"
    return None


def mcq_option_problems(options, answer):
    """-> list of (code, message) for one MCQ's options (mirrors mcq_quality.option_length_issues + NOTA)."""
    out = []
    texts = [str(o.get("text", "") if isinstance(o, dict) else o).strip() for o in options]
    keys = [o.get("key") for o in options if isinstance(o, dict)]
    if not (spec.MCQ_OPTIONS[0] <= len(texts) <= spec.MCQ_OPTIONS[1]) or len(set(t.lower() for t in texts)) != len(texts) \
            or keys != [chr(65 + n) for n in range(len(texts))] or answer not in keys or any(not t for t in texts):
        return [("E-MCQ-OPTS", "needs 4-5 unique non-empty options keyed A, B, C…, and an answer that is one of them")]
    ai = keys.index(answer)
    ref = len(texts[ai])
    wrong = [(keys[n], len(t) - ref) for n, t in enumerate(texts) if n != ai and abs(len(t) - ref) > spec.MCQ_OPTION_LEN_TOL]
    if wrong:
        out.append(("E-MCQ-LEN", "option(s) %s differ from the correct option by more than %d characters (%s); trim or pad them" % (
            ", ".join(w[0] for w in wrong), spec.MCQ_OPTION_LEN_TOL, ", ".join("%s%+d" % w for w in wrong))))
    if any(_NOTA.search(t) for t in texts):
        out.append(("E-MCQ-NOTA", "'all/none of the above' style option"))
    return out


def _meta_check(topic_text, items, add):
    """E-META: wording that refers to 'the source note' / 'the note' as another document. Item keys and legacy slugs are not text."""
    hits = []
    for n, line in enumerate(topic_text.split("\n"), 1):
        m = _META.search(line)
        if m and n > 1:
            hits.append(("topic.md", n, m.group(0)))
    for kind, fields in (("cards", ("front", "back")), ("mcqs", ("stem", "explanation")), ("pearls", ("text",))):
        for d in getattr(items, kind, None) or []:
            if not isinstance(d, dict):
                continue
            vals = [(f, d.get(f)) for f in fields]
            if kind == "mcqs":
                vals += [("option", o.get("text")) for o in (d.get("options") or []) if isinstance(o, dict)]
            for f, v in vals:
                m = _META.search(v) if isinstance(v, str) else None
                if m:
                    hits.append(("items.json", 0, "%s %r %s: %s" % (kind, d.get("key"), f, m.group(0))))
    for file, line, what in hits[:20]:
        add("E-META", "editorial meta-text %s (write the fact itself; do not refer to a source note)" % (what if line == 0 else "%r" % what), file, line)
    if len(hits) > 20:
        add("E-META", "... and %d more" % (len(hits) - 20), "")


def _card_rules(c, front, back, tnums, add):
    k = c["key"]
    p = card_front_problem(front)
    if p:
        add("E-CARD-FRONT", "card %r: %s; the front must be a real question (ends with ?, starts with what/which/how…, >= %d words) or an instruction like 'List…'" % (k, p, spec.CARD_FRONT_MIN_WORDS), "items.json")
    p = card_back_problem({"front": front, "back": back, "tier": c.get("tier")})
    if p:
        add("E-CARD-BACK", "card %r: %s" % (k, p), "items.json")
    if c.get("tier") != "authored" and len(_LABEL.findall(back)) >= spec.CARD_MEGA_LABELS:
        add("E-CARD-MEGA", "card %r: %d **Label:** segments in one back; make it one fact or one reasoning step, answer first, then the why in a sentence or two (split the rest into other cards)" % (k, len(_LABEL.findall(back))), "items.json")
    for n in sorted(parse.numbers_in(back) - tnums):
        add("E-NUM", "card %r: number %s does not appear in the topic" % (k, n), "items.json")


def _evidence(d, kind, sec, units, add):
    ev = d.get("evidence")
    k = d["key"]
    if not isinstance(ev, str) or not ev.strip():
        add("E-EVIDENCE", "%s %r: evidence (a verbatim quote from the topic) is required" % (kind, k), "items.json")
        return
    q = parse.norm_text(parse.inline_plain(ev))
    if not (spec.EVIDENCE_LEN[0] <= len(q) <= spec.EVIDENCE_LEN[1]):
        add("E-EVIDENCE", "%s %r: evidence is %d characters; quote %d-%d characters" % (kind, k, len(q), *spec.EVIDENCE_LEN), "items.json")
        return
    if sec not in units:
        return                                                      # E-SECTION already reported
    if not any(q in u for u in units[sec]):
        where = [s for s, us in units.items() if any(q in u for u in us)]
        hint = (" It does occur in section %r." % where[0]) if where else " It does not occur anywhere in the topic."
        add("E-EVIDENCE", "%s %r: evidence is not a verbatim substring of ONE paragraph/list item/table cell/row of section %r.%s" % (kind, k, sec, hint), "items.json")


def _check_identity(rep, items, stored, allow_churn, migrate):
    iss = rep.issues
    for kind in ("cards", "mcqs", "pearls"):
        old = {i.get("key"): i for i in stored["items"].get(kind, []) if isinstance(i, dict)}
        old_by_id = {i.get("id"): i.get("key") for i in old.values() if i.get("id")}
        new = {i.get("key"): i for i in getattr(items, kind) if isinstance(i, dict)}
        for k, it in new.items():
            iid = it.get("id")
            if iid is None:
                continue
            if iid not in old_by_id:
                iss.append(Issue("E-ITEM", "%s %r: id %r does not exist in the stored note; leave id null for new items" % (kind, k, iid), "items.json"))
            elif old_by_id[iid] != k:
                iss.append(Issue("E-KEY-RENAME", "%s: id %s was key %r and now appears as %r; keys must stay stable" % (kind, iid, old_by_id[iid], k), "items.json"))
        dropped = [k for k in old if k not in new]
        added = [k for k in new if k not in old]
        if added:
            iss.append(Issue("W-NEW", "%s: %d new (%s)" % (kind, len(added), ", ".join(added[:5])), "items.json"))
        if dropped:
            iss.append(Issue("W-DROP", "%s: %d dropped (%s)" % (kind, len(dropped), ", ".join(dropped[:5])), "items.json"))
            if old and len(dropped) / float(len(old)) > allow_churn:
                iss.append(Issue("E-CHURN", "%s: %d of %d existing items dropped (> %d%%); pass --allow-churn to confirm" % (kind, len(dropped), len(old), int(allow_churn * 100)), "items.json"))
