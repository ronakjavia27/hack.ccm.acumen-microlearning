#!/usr/bin/env python3
"""Plain-assert tests for acumen_core/note_bundle (no pytest needed, stdlib only).

    python scripts/test_note_bundle.py            # run everything, exit 1 on the first failure summary
    python scripts/test_note_bundle.py -k stale   # run tests whose name contains 'stale'

Structure: one GOOD fixture (built in code from a fact table so the evidence quotes are verbatim) and one
NEGATIVE test per error code: mutate the good fixture so exactly that rule breaks, then require that the
validator rejects it with that code (and, for the all-or-nothing store tests, that nothing was written).
"""
import copy
import json
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from acumen_core.note_bundle import parse, plain, render, spec, validate  # noqa: E402

# ----------------------------------------------------------------------------- fixture

FACTS = [  # (key, section, sentence, question, answer-text, number-bearing option, pearl)
    ("ph", "values", "Normal arterial pH lies between 7.35 and 7.45 in healthy adults.",
     "What is the normal arterial pH range in healthy adults?", "Between 7.35 and 7.45, as measured on an arterial sample."),
    ("co2", "values", "Normal arterial carbon dioxide tension is 35 to 45 mmHg at sea level.",
     "What is the normal arterial carbon dioxide tension at sea level?", "Roughly 35 to 45 mmHg when measured on an arterial sample at sea level."),
    ("hco3", "values", "Normal serum bicarbonate is 22 to 26 mEq/L in a stable adult.",
     "What is the normal serum bicarbonate concentration in a stable adult?", "About 22 to 26 mEq/L, reflecting the metabolic component of acid-base balance."),
    ("pao2", "values", "Normal arterial oxygen tension on room air is 75 to 100 mmHg.",
     "What is the normal arterial oxygen tension on room air?", "Between 75 and 100 mmHg while breathing room air at rest."),
    ("lact", "values", "Normal lactate is below 2 mmol/L in the absence of hypoperfusion.",
     "Which lactate level is considered normal without hypoperfusion?", "Below 2 mmol/L, a marker that rises with hypoperfusion or impaired clearance."),
    ("gap", "values", "The anion gap is normally 8 to 12 mEq/L at an albumin of 4 g/dL.",
     "What is the normal anion gap at an albumin of 4 g/dL?", "Roughly 8 to 12 mEq/L, and it must be corrected when albumin is low."),
    ("be", "values", "Base excess normally ranges from minus 2 to plus 2 mEq/L.",
     "What is the normal range of base excess in adults?", "From minus 2 to plus 2 mEq/L, reflecting the metabolic deviation from normal."),
    ("sat", "values", "Normal oxygen saturation is 95 to 100 percent on room air.",
     "What oxygen saturation is normal on room air?", "Between 95 and 100 percent when the patient breathes room air."),
    ("step1", "steps", "Step one is to read the pH first and decide between acidemia and alkalemia.",
     "Which value should be read first when interpreting a blood gas?", "The pH, because it tells you whether the patient is acidemic or alkalemic."),
    ("step2", "steps", "Step two is to find the primary process by comparing the direction of PaCO2 and bicarbonate with the pH.",
     "How is the primary acid-base process identified?", "By comparing the direction of PaCO2 and bicarbonate with the pH to see which one explains it."),
    ("step3", "steps", "Step three is to test compensation using the expected formula for that disorder.",
     "What is done after the primary process is identified?", "Test compensation with the expected formula for that specific disorder."),
    ("winter", "steps", "Winter formula predicts expected PaCO2 as 1.5 times bicarbonate plus 8, give or take 2.",
     "Which formula predicts the expected PaCO2 in metabolic acidosis?", "Winter formula: expected PaCO2 equals 1.5 times bicarbonate plus 8, give or take 2."),
    ("mixed", "mixed", "A value outside the expected compensation range means a second acid-base disorder is present.",
     "What does a value outside the expected compensation indicate?", "A second, coexisting acid-base disorder rather than a simple compensated one."),
    ("delta", "mixed", "A delta ratio between 1 and 2 suggests a pure high anion gap metabolic acidosis.",
     "What does a delta ratio between 1 and 2 suggest?", "A pure high anion gap metabolic acidosis without another metabolic process."),
    ("alb", "mixed", "Each 1 g/dL fall in albumin lowers the anion gap by about 2.5 mEq/L, so correct it.",
     "Why is the anion gap corrected for albumin?", "Each 1 g/dL fall in albumin lowers the gap by about 2.5 mEq/L and hides acidosis."),
    ("bicarb", "mixed", "Bicarbonate therapy is considered only in severe acidemia with a pH below 7.1.",
     "When is bicarbonate therapy usually considered?", "Only in severe acidemia, typically when the pH falls below 7.1."),
]
SECTIONS = {"values": "Normal values", "steps": "Stepwise interpretation", "mixed": "Mixed disorders"}


def good_files(slug="acid-base-test", uid=None, rev=0, system="Pulmonology", subtopic=None):
    voc = json.load(open(os.path.join(ROOT, "acumen_core", "subtopics.json"), encoding="utf-8"))
    subtopic = subtopic or voc[system][0]
    body = []
    for sid, title in SECTIONS.items():
        body.append("## %s {#%s}\n" % (title, sid))
        for k, s, sentence, *_ in FACTS:
            if s == sid:
                body.append(sentence + "[^1]\n")
        if sid == "steps":
            body.append("> [!pearl] Read the pH first, then the primary process, then compensation.\n")
        if sid == "values":
            body.append("| Parameter | Normal |\n| --- | --- |\n| ! pH | 7.35 to 7.45 |\n| PaCO2 | 35 to 45 mmHg |\n")
    body.append("## References {#refs}\n\n::: refs\n1. Example reference for the test fixture.\n:::\n")
    body.append("## Flashcards {#recall}\n\n::: flashcards from=items\n:::\n")
    topic = "\n".join([
        parse.make_header(slug, uid, rev), "---",
        'title: "Acid base test note"', 'h1: "Acid-base test note"', 'subtitle: "A synthetic fixture used by the tests"',
        'system: %s' % json.dumps(system), 'subtopic: %s' % json.dumps(subtopic),
        'chips: ["Fixture", "Acid-base"]', 'footer: "Test fixture, not clinical advice."', "---", ""] + body)
    cards, mcqs, pearls = [], [], []
    for n, (key, sec, sentence, q, a) in enumerate(FACTS):
        cards.append({"key": "c-" + key, "id": None, "front": q, "back": a, "tier": "recall", "section": sec, "page": n < 4})
    for n, (key, sec, sentence, q, a) in enumerate(FACTS[:8]):
        right = a[:60]
        opts = [right] + ["A different statement number %d about unrelated physiology" % (i + 1) for i in range(3)]
        opts = [o.ljust(len(right))[:len(right)] if len(o) < len(right) else o[:len(right)] for o in opts]
        order = [(n + i) % 4 for i in range(4)]
        shuffled = [opts[i] for i in order]
        mcqs.append({"key": "q-" + key, "id": None, "stem": q.replace("?", " in this note?"),
                     "options": [{"key": "ABCD"[i], "text": t} for i, t in enumerate(shuffled)], "answer": "ABCD"[order.index(0)],
                     "explanation": sentence + " This is the stated normal reference range.", "section": sec, "difficulty": "easy",
                     "evidence": sentence[:80]})
    for key, sec, sentence, *_ in FACTS[:10]:
        pearls.append({"key": "p-" + key, "id": None, "text": sentence, "section": sec, "evidence": sentence[:80]})
    # concept-tier share >= 25%
    for c in cards[:6]:
        c["tier"] = "concept"
        c["back"] = (c["back"] + " ") * 6
        c["back"] = c["back"][:260]
    items = {"_bundle": slug, "uid": uid, "rev": rev, "dialect": 1, "cards": cards, "mcqs": mcqs, "pearls": pearls}
    return topic, json.dumps(items, ensure_ascii=False, indent=1)


# ----------------------------------------------------------------------------- tiny harness

TESTS = []


def test(fn):
    TESTS.append(fn)
    return fn


def codes(rep):
    return {i.code for i in rep.errors}


def mutate_items(fn):
    topic, items = good_files()
    d = json.loads(items)
    fn(d)
    return topic, json.dumps(d, ensure_ascii=False)


CASES = []                      # (topic, items, mode) pairs seen by expect(); replayed against the skill's generated validator


def expect(code, topic, items, mode="chat", store=None, **kw):
    if store is None and not kw:
        CASES.append((topic, items, mode))
    rep = validate.validate_bundle(topic, items, mode=mode, store=store, **kw)
    assert code in codes(rep), "expected %s, got errors %s\n%s" % (code, sorted(codes(rep)), rep.render()[:1500])
    return rep


@test
def good_fixture_is_clean():
    topic, items = good_files()
    rep = validate.validate_bundle(topic, items)
    assert rep.ok, rep.render()
    assert not rep.errors


@test
def good_fixture_renders_and_plain():
    topic, items = good_files()
    rep = validate.validate_bundle(topic, items)
    html = render.render_page(rep.topic, rep.items)
    assert html.count('<details class="fc">') == 4 and "<section id=\"values\">" in html
    pm = plain.to_plain(rep.topic, rep.items)
    assert pm.startswith("# Acid-base test note") and "**Q:**" in pm


@test
def render_is_deterministic():
    topic, items = good_files()
    rep = validate.validate_bundle(topic, items)
    assert render.render_page(rep.topic, rep.items) == render.render_page(rep.topic, rep.items)


# ----------------------------------------------------------------------------- negative fixtures (structure)

@test
def neg_hdr_missing():
    t, i = good_files()
    expect("E-HDR", t.split("\n", 1)[1], i)


@test
def neg_hdr_mismatch():
    t, i = good_files()
    d = json.loads(i)
    d["rev"] = 3
    expect("E-HDR", t, json.dumps(d))


@test
def neg_items_first_keys():
    t, i = good_files()
    d = json.loads(i)
    expect("E-HDR", t, json.dumps({"cards": d["cards"], **{k: d[k] for k in ("_bundle", "uid", "rev", "dialect")}}))


@test
def neg_dialect():
    t, i = good_files()
    expect("E-DIALECT", t.replace("dialect: 1", "dialect: 2", 1), i.replace('"dialect": 1', '"dialect": 2'))


@test
def neg_json():
    t, i = good_files()
    expect("E-JSON", t, i[:-5])


@test
def neg_frontmatter_bad_json():
    t, i = good_files()
    expect("E-FM", t.replace('title: "Acid base test note"', "title: Acid base test note"), i)


@test
def neg_frontmatter_missing_key():
    t, i = good_files()
    expect("E-FM", t.replace('footer: "Test fixture, not clinical advice."\n', ""), i)


@test
def neg_slug():
    t, i = good_files(slug="Bad Slug!")
    expect("E-SLUG", t, i)


@test
def neg_section_dup():
    t, i = good_files()
    expect("E-SECTION-DUP", t.replace("{#steps}", "{#values}"), i)


@test
def neg_section_id():
    t, i = good_files()
    expect("E-SECTION-ID", t.replace(" {#steps}", ""), i)


@test
def neg_directive_unknown():
    t, i = good_files()
    expect("E-DIRECTIVE", t.replace("::: refs", "::: bogus"), i)


@test
def neg_directive_unclosed():
    t, i = good_files()
    expect("E-DIRECTIVE", t.replace("1. Example reference for the test fixture.\n:::", "1. Example reference for the test fixture."), i)


@test
def neg_table_ragged():
    t, i = good_files()
    expect("E-TABLE", t.replace("| ! pH | 7.35 to 7.45 |", "| ! pH |"), i)


@test
def neg_table_separator():
    t, i = good_files()
    expect("E-TABLE", t.replace("| --- | --- |", "| a | b |"), i)


@test
def neg_inline_unbalanced():
    t, i = good_files()
    expect("E-INLINE", t.replace("Step one is", "Step **one is"), i)


@test
def neg_url_js():
    t, i = good_files()
    expect("E-URL", t.replace("Step one is", "[x](javascript:alert(1)) Step one is"), i)


@test
def neg_url_relative():
    t, i = good_files()
    expect("E-URL", t.replace("Step one is", "[x](other.html) Step one is"), i)


@test
def neg_attr_event_handler():
    t, i = good_files()
    expect("E-ATTR", t.replace("> [!pearl] Read the pH first, then the primary process, then compensation.",
                                '> [!pearl] Read the pH first, then the primary process, then compensation.\n{: onclick="x()"}'), i)


@test
def neg_attr_style_url():
    t, i = good_files()
    expect("E-ATTR", t.replace("> [!pearl] Read", '> [!pearl] Read').replace(
        "Read the pH first, then the primary process, then compensation.",
        'Read the pH first, then the primary process, then compensation.\n{: style="background:url(http://x/y.png)"}'), i)


@test
def neg_raw_in_chat_mode():
    t, i = good_files()
    expect("E-RAW", t.replace("## References {#refs}", "## Extra {#extra}\n\n::: html\n<p>hi</p>\n:::\n\n## References {#refs}"), i)


@test
def neg_size_topic():
    t, i = good_files()
    expect("E-SIZE", t + "\n" + ("x" * (spec.MAX_TOPIC_BYTES + 10)), i)


@test
def neg_size_items():
    t, i = good_files()
    d = json.loads(i)
    d["cards"][0]["tags"] = ["x" * (spec.MAX_ITEMS_BYTES + 10)]
    expect("E-SIZE", t, json.dumps(d))


@test
def neg_taxon_system():
    t, i = good_files()
    expect("E-TAXON", t.replace('system: "Pulmonology"', 'system: "Astrology"'), i)


@test
def neg_taxon_subtopic():
    t, i = good_files()
    d = t.split("\n")
    d = [("subtopic: \"Not A Real Subtopic\"" if x.startswith("subtopic:") else x) for x in d]
    expect("E-TAXON", "\n".join(d).replace('"Not A Real Subtopic"', '"bad/name"'), i)


@test
def warn_taxon_new_subtopic_is_only_a_warning():
    t, i = good_files()
    d = [("subtopic: \"A Brand New Subtopic\"" if x.startswith("subtopic:") else x) for x in t.split("\n")]
    rep = validate.validate_bundle("\n".join(d), i)
    assert rep.ok and any(w.code == "W-TAXON" for w in rep.warnings), rep.render()


@test
def neg_thin():
    t, i = good_files()
    expect("E-THIN", t[:t.index("## Stepwise interpretation")] + "## References {#refs}\n\n::: refs\n1. x\n:::\n", i)


@test
def neg_cite_dangling():
    t, i = good_files()
    expect("E-CITE", t.replace("Step one is", "Step one[^7] is"), i)


# ----------------------------------------------------------------------------- negative fixtures (items)

@test
def neg_item_not_object():
    expect("E-ITEM", *mutate_items(lambda d: d["cards"].append("x")))


@test
def neg_item_missing_field():
    expect("E-ITEM", *mutate_items(lambda d: d["mcqs"][0].pop("stem")))


@test
def neg_key_dup():
    expect("E-KEY-DUP", *mutate_items(lambda d: d["pearls"][1].__setitem__("key", d["pearls"][0]["key"])))


@test
def neg_section_unknown():
    expect("E-SECTION", *mutate_items(lambda d: d["pearls"][0].__setitem__("section", "nope")))


@test
def neg_card_front():
    expect("E-CARD-FRONT", *mutate_items(lambda d: d["cards"][8].__setitem__("front", "Normal pH")))


@test
def neg_card_back_short():
    expect("E-CARD-BACK", *mutate_items(lambda d: d["cards"][8].__setitem__("back", "7.35")))


@test
def neg_card_back_table():
    expect("E-CARD-BACK", *mutate_items(lambda d: d["cards"][8].__setitem__("back", "| a | b |\n| 1 | 2 |\n| 3 | 4 | and then some more words")))


@test
def neg_card_back_repeats_question():
    expect("E-CARD-BACK", *mutate_items(lambda d: d["cards"][8].__setitem__("back", d["cards"][8]["front"] + " yes it is that")))


@test
def neg_card_subtopic_invalid():
    expect("E-CARD-SUBTOPIC", *mutate_items(lambda d: d["cards"][8].__setitem__("subtopic", "bad/deck:name")))


@test
def neg_card_mega():
    mega = "Mechanism first, then more detail on why it matters at the bedside for this patient.\n**Key numbers:** values.\n**Action:** do the thing.\n**Pitfall:** avoid the trap."
    expect("E-CARD-MEGA", *mutate_items(lambda d: d["cards"][8].update({"back": mega, "tier": "concept"})))


@test
def neg_meta_text_in_topic_and_items():
    topic, items = good_files()
    eol = topic.index("\n", topic.index("\n## ") + 1)
    t2 = topic[:eol + 1] + "\n> [!warn] **Correction to the source note:** the note says something else.\n" + topic[eol + 1:]
    expect("E-META", t2, items)
    expect("E-META", *mutate_items(lambda d: d["mcqs"][0].__setitem__("explanation", "The source states that this is right, because the numbers say so clearly.")))
    expect("E-META", *mutate_items(lambda d: d["cards"][8].__setitem__("front", "How do the trials change the source note's advice on this?")))
    rep = validate.validate_bundle(topic, items, mode="chat")
    assert "E-META" not in codes(rep), "the good example must not trip E-META"
    rep = validate.validate_bundle(t2, items, mode="migrate")
    assert rep.ok and "E-META" not in [i.code for i in rep.issues if i.sev == "E"], "migrate mode downgrades E-META to a warning"


def _fig(body, head='fig-a alt="A small test diagram"', caption="Figure 1. A small test diagram."):
    return "::: figure %s\n%s\n%s\n:::\n" % (head, caption, body) if caption else "::: figure %s\n%s\n:::\n" % (head, body)


GOOD_SVG = ('<svg viewBox="0 0 420 200"><defs><marker id="m" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto">'
            '<path d="M0,0 L8,4 L0,8 z" fill="#5a6675"/></marker></defs>'
            '<rect x="10" y="10" width="180" height="60" rx="8" fill="#e3f3f2" stroke="#0d6e6e" stroke-width="1.5"/>'
            '<text x="100" y="45" font-size="13" font-weight="700" fill="#0d6e6e" text-anchor="middle">Node alpha</text>'
            '<path d="M190,40 L260,40" stroke="#5a6675" stroke-width="2" fill="none" marker-end="url(#m)"/></svg>')


def _with_fig(svg_text=GOOD_SVG, **kw):
    topic, items = good_files()
    eol = topic.index("\n", topic.index("\n## ") + 1)
    return topic[:eol + 1] + "\n" + _fig(svg_text, **kw) + topic[eol + 1:], items


@test
def figure_good_renders_safe_and_themed():
    t, it = _with_fig()
    rep = validate.validate_bundle(t, it, mode="chat")
    assert rep.ok and not [i for i in rep.issues if i.code.startswith(("E-FIG", "W-FIG"))], rep.render()
    assert rep.stats.get("figures") == 1
    page = render.render_page(parse.parse_topic(t), parse.parse_items(it), with_template=False)
    assert '<figure class="fig" id="fig-fig-a">' in page and "<figcaption>Figure 1. A small test diagram.</figcaption>" in page
    assert 'fill="var(--teal-l)"' in page and 'stroke="var(--teal)"' in page and "#0d6e6e" not in page, "hex palette colours become tokens"
    assert 'id="fig-a-m"' in page and 'marker-end="url(#fig-a-m)"' in page, "ids are namespaced per figure"
    assert render.render_page(parse.parse_topic(t), parse.parse_items(it), with_template=False) == page, "deterministic"
    topic = parse.parse_topic(t)
    units = [u for s in topic.sections for u in parse.text_units(s.lines)]
    assert any("small test diagram" in u for u in units) and not any("Node alpha" in u for u in units), "caption and alt are text, svg text is not"
    assert "Node alpha" not in plain.to_plain(topic, None) and "A small test diagram." in plain.to_plain(topic, None)


@test
def neg_figure_forbidden_svg():
    bad = {
        "script": GOOD_SVG.replace("</svg>", "<script>alert(1)</script></svg>"),
        "onload": GOOD_SVG.replace("<svg ", '<svg onload="alert(1)" '),
        "foreignObject": GOOD_SVG.replace("</svg>", "<foreignObject><div/></foreignObject></svg>"),
        "image": GOOD_SVG.replace("</svg>", '<image href="https://x.test/a.png"/></svg>'),
        "style element": GOOD_SVG.replace("</svg>", "<style>*{fill:red}</style></svg>"),
        "href": GOOD_SVG.replace("</svg>", '<a href="javascript:alert(1)"><text x="1" y="1">x</text></a></svg>'),
        "xlink": GOOD_SVG.replace("<rect ", '<rect xmlns:xlink="http://www.w3.org/1999/xlink" xlink:href="#m" '),
        "external url": GOOD_SVG.replace('marker-end="url(#m)"', 'marker-end="url(https://x.test/a.svg#m)"'),
        "doctype": '<!DOCTYPE svg [<!ENTITY a "b">]>' + GOOD_SVG,
        "unbalanced": GOOD_SVG.replace("</svg>", ""),
        "duplicate id": GOOD_SVG.replace("</svg>", '<rect id="m" width="1" height="1"/></svg>'),
        "no viewBox": GOOD_SVG.replace('viewBox="0 0 420 200"', ""),
        "bad attr": GOOD_SVG.replace("<rect ", '<rect data-x="1" '),
        "nested svg": GOOD_SVG.replace("</svg>", "<svg viewBox='0 0 1 1'/></svg>"),
        "missing marker": GOOD_SVG.replace('url(#m)', 'url(#nope)'),
    }
    for name, svg_text in bad.items():
        t, it = _with_fig(svg_text)
        rep = validate.validate_bundle(t, it, mode="chat")
        assert not rep.ok and any(c.startswith("E-FIG") for c in codes(rep)), "%s must be rejected, got %s" % (name, sorted(codes(rep)))
    t, it = _with_fig(bad["script"])
    expect("E-FIG", t, it)
    t, it = _with_fig(bad["script"])
    assert validate.validate_bundle(t, it, mode="migrate").ok is False, "migrate mode does not relax figure safety"


@test
def neg_figure_colour():
    t, it = _with_fig(GOOD_SVG.replace('fill="#e3f3f2"', 'fill="#ff00ff"'))
    expect("E-FIG-COLOUR", t, it)
    t, it = _with_fig(GOOD_SVG.replace('fill="#e3f3f2"', 'fill="red"'))
    expect("E-FIG-COLOUR", t, it)
    t, it = _with_fig(GOOD_SVG.replace('fill="#e3f3f2"', 'style="fill:var(--nope)"'))
    expect("E-FIG-COLOUR", t, it)
    t, it = _with_fig(GOOD_SVG.replace('fill="#e3f3f2"', 'style="fill:var(--teal-l);font-family:serif"'))
    assert validate.validate_bundle(t, it, mode="chat").ok, "palette tokens in style are fine; font-family is dropped"


@test
def neg_figure_alt_and_head():
    t, it = _with_fig(head="fig-a")
    expect("E-FIG-ALT", t, it)
    t, it = _with_fig(head='fig-a alt="x"')
    expect("E-FIG-ALT", t, it)
    t, it = _with_fig(head='Fig_A alt="A small test diagram"')
    expect("E-FIG", t, it)
    t, it = _with_fig(head='fig-a alt="A small test diagram" {.x}')
    expect("E-FIG", t, it)
    topic, items = good_files()
    eol = topic.index("\n", topic.index("\n## ") + 1)
    t = topic[:eol + 1] + "\n" + _fig(GOOD_SVG) + "\n" + _fig(GOOD_SVG) + topic[eol + 1:]
    expect("E-FIG", t, items)                                   # duplicate figure id
    t = topic[:eol + 1] + "\n::: figure fig-b alt=\"A diagram without a body\"\nCaption only.\n:::\n" + topic[eol + 1:]
    expect("E-FIG", t, items)


@test
def neg_figure_size():
    big = GOOD_SVG.replace("</svg>", "".join('<rect x="%d" y="1" width="1" height="1"/>' % i for i in range(1000)) + "</svg>")
    assert len(big) > 40000
    t, it = _with_fig(big)
    expect("E-FIG-SIZE", t, it)
    t, it = _with_fig(GOOD_SVG.replace("0 0 420 200", "0 0 100 50"))
    expect("E-FIG-SIZE", t, it)                                 # viewBox too narrow
    t, it = _with_fig(GOOD_SVG.replace("0 0 420 200", "0 0 400 1500"))
    expect("E-FIG-SIZE", t, it)                                 # too tall
    topic, items = good_files()
    eol = topic.index("\n", topic.index("\n## ") + 1)
    many = "\n".join(_fig(GOOD_SVG, head='fig-%s alt="A small test diagram"' % "abcdefghij"[k]) for k in range(9))
    expect("E-FIG-SIZE", topic[:eol + 1] + "\n" + many + topic[eol + 1:], items)


@test
def warn_figure_text_and_caption():
    t, it = _with_fig(GOOD_SVG.replace('font-size="13"', 'font-size="8"'))
    rep = validate.validate_bundle(t, it, mode="chat")
    assert rep.ok and "W-FIG-SMALLTEXT" in [i.code for i in rep.issues], rep.render()
    t, it = _with_fig(caption="")
    rep = validate.validate_bundle(t, it, mode="chat")
    assert rep.ok and "W-FIG-CAPTION" in [i.code for i in rep.issues], rep.render()


@test
def figure_import_script_round_trip():
    import importlib.util
    sp = importlib.util.spec_from_file_location("figure_import", os.path.join(ROOT, "scripts", "figure_import.py"))
    fi = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(fi)
    html = ('<html><body><div class="card"><h2>1 \u00b7 Pathogenesis</h2>%s</div><h2>2 \u00b7 Bad</h2>%s</body></html>'
            % (GOOD_SVG.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" font-family="Arial" aria-label="Pathogenesis sketch" '),
               GOOD_SVG.replace("</svg>", "<script>1</script></svg>")))
    out = fi.import_figures(html)
    assert len(out) == 2 and out[0][0] and out[1][0] is None and "E-FIG" in out[1][1], out
    assert out[0][0].startswith('::: figure pathogenesis alt="Pathogenesis sketch"\nFigure 1. Pathogenesis.\n<svg')
    t, it = good_files()
    eol = t.index("\n", t.index("\n## ") + 1)
    rep = validate.validate_bundle(t[:eol + 1] + "\n" + out[0][0] + t[eol + 1:], it, mode="chat")
    assert rep.ok, rep.render()


@test
def neg_mcq_length_tell():
    def longest(d):
        for q in d["mcqs"]:
            ans = q["answer"]
            for o in q["options"]:
                if o["key"] == ans:
                    o["text"] = o["text"] + " (the longest option by a few words)"
    rep = validate.validate_bundle(*mutate_items(longest), mode="migrate")
    assert "W-MCQ-LENGTH-TELL" in [i.code for i in rep.issues], "expected W-MCQ-LENGTH-TELL"


@test
def neg_card_dup():
    expect("E-CARD-DUP", *mutate_items(lambda d: d["cards"][9].__setitem__("front", d["cards"][8]["front"])))


@test
def neg_card_count():
    expect("E-CARD-COUNT", *mutate_items(lambda d: d.__setitem__("cards", d["cards"][:10])))


@test
def neg_card_page_missing_directive():
    t, i = good_files()
    expect("E-CARD-PAGE", t.replace("::: flashcards from=items\n:::", "Cards are in the deck."), i)


@test
def neg_card_page_no_cards():
    def f(d):
        for c in d["cards"]:
            c["page"] = False
    expect("E-CARD-PAGE", *mutate_items(f))


@test
def neg_mcq_opts_count():
    expect("E-MCQ-OPTS", *mutate_items(lambda d: d["mcqs"][0].__setitem__("options", d["mcqs"][0]["options"][:3])))


@test
def neg_mcq_answer_not_option():
    expect("E-MCQ-OPTS", *mutate_items(lambda d: d["mcqs"][0].__setitem__("answer", "Z")))


@test
def neg_mcq_option_length_11():
    def f(d):
        q = d["mcqs"][0]
        ai = "ABCD".index(q["answer"])
        w = (ai + 1) % 4
        q["options"][w]["text"] = q["options"][ai]["text"] + "x" * 11
    expect("E-MCQ-LEN", *mutate_items(f))


@test
def mcq_option_length_10_is_fine():
    def f(d):
        q = d["mcqs"][0]
        ai = "ABCD".index(q["answer"])
        q["options"][(ai + 1) % 4]["text"] = q["options"][ai]["text"] + "x" * 10
    t, i = mutate_items(f)
    assert "E-MCQ-LEN" not in codes(validate.validate_bundle(t, i))


@test
def neg_mcq_nota():
    def f(d):
        q = d["mcqs"][0]
        ai = "ABCD".index(q["answer"])
        q["options"][(ai + 1) % 4]["text"] = "None of the above".ljust(len(q["options"][ai]["text"]), ".")
    expect("E-MCQ-NOTA", *mutate_items(f))


@test
def neg_mcq_expl():
    expect("E-MCQ-EXPL", *mutate_items(lambda d: d["mcqs"][0].__setitem__("explanation", "Because.")))


@test
def neg_mcq_dup():
    expect("E-MCQ-DUP", *mutate_items(lambda d: d["mcqs"][1].__setitem__("stem", d["mcqs"][0]["stem"])))


@test
def neg_mcq_count():
    expect("E-MCQ-COUNT", *mutate_items(lambda d: d.__setitem__("mcqs", d["mcqs"][:3])))


@test
def neg_pearl_len():
    expect("E-PEARL-LEN", *mutate_items(lambda d: d["pearls"][0].__setitem__("text", "Too short")))


@test
def neg_pearl_dup():
    expect("E-PEARL-DUP", *mutate_items(lambda d: d["pearls"][1].__setitem__("text", d["pearls"][0]["text"])))


@test
def neg_pearl_count():
    expect("E-PEARL-COUNT", *mutate_items(lambda d: d.__setitem__("pearls", d["pearls"][:4])))


@test
def neg_evidence_missing():
    expect("E-EVIDENCE", *mutate_items(lambda d: d["pearls"][0].pop("evidence")))


@test
def neg_evidence_too_short():
    expect("E-EVIDENCE", *mutate_items(lambda d: d["pearls"][0].__setitem__("evidence", "pH")))


@test
def neg_evidence_not_in_topic():
    expect("E-EVIDENCE", *mutate_items(lambda d: d["pearls"][0].__setitem__("evidence", "This sentence never appears in the topic text at all.")))


@test
def neg_evidence_wrong_section():
    expect("E-EVIDENCE", *mutate_items(lambda d: d["pearls"][0].__setitem__("section", "steps")))


@test
def evidence_survives_markup_and_case_of_whitespace():
    def f(d):
        d["pearls"][0]["evidence"] = "Normal   arterial pH lies   between 7.35 and 7.45"
    t, i = mutate_items(f)
    assert "E-EVIDENCE" not in codes(validate.validate_bundle(t, i))


@test
def neg_num_card():
    expect("E-NUM", *mutate_items(lambda d: d["cards"][8].__setitem__("back", d["cards"][8]["back"] + " Typically 777 units.")))


@test
def calc_flag_downgrades_computed_answer():
    def f(d):
        q = d["mcqs"][0]
        ai = "ABCD".index(q["answer"])
        q["options"][ai]["text"] = q["options"][ai]["text"][:-5] + " 4242"
    t, i = mutate_items(f)
    assert "E-NUM" in codes(validate.validate_bundle(t, i))
    d = json.loads(i)
    d["mcqs"][0]["calc"] = True
    rep = validate.validate_bundle(t, json.dumps(d))
    assert "E-NUM" not in codes(rep) and any(w.code == "W-NUM" for w in rep.warnings), rep.render()


@test
def neg_num_pearl():
    expect("E-NUM", *mutate_items(lambda d: d["pearls"][0].__setitem__("text", d["pearls"][0]["text"] + " Also 4242 something.")))


@test
def warn_num_in_explanation_is_only_warning():
    t, i = mutate_items(lambda d: d["mcqs"][0].__setitem__("explanation", d["mcqs"][0]["explanation"] + " Foil value 9191."))
    rep = validate.validate_bundle(t, i)
    assert "E-NUM" not in codes(rep) and any(w.code == "W-NUM" for w in rep.warnings)


@test
def normalisation_bom_crlf():
    t, i = good_files()
    rep = validate.validate_bundle("﻿" + t.replace("\n", "\r\n"), "﻿" + i.replace("\n", "\r\n"))
    assert rep.ok, rep.render()
    assert any(w.code == "W-NORMALISED" for w in rep.warnings)


# ----------------------------------------------------------------------------- store-relative (E-STALE, E-UID, churn, rename)

class FakeStore:
    def __init__(self, uid, slug, rev, items):
        self.uid, self.slug, self.rev, self.items = uid, slug, rev, items

    def find_by_slug(self, slug):
        return self.uid if slug == self.slug else None

    def load(self, uid):
        return {"meta": {"slug": self.slug, "rev": self.rev}, "items": self.items} if uid == self.uid else None


def stored_items(with_ids=True):
    _, i = good_files()
    d = json.loads(i)
    n = 0
    for kind in ("cards", "mcqs", "pearls"):
        for it in d[kind]:
            n += 1
            it["id"] = "id%d" % n if with_ids else None
    return d


@test
def neg_slug_taken_for_new_note():
    t, i = good_files()
    expect("E-SLUG", t, i, mode="ingest", store=FakeStore("abcd2345", "acid-base-test", 1, stored_items()))


@test
def neg_uid_unknown():
    t, i = good_files(uid="zzzzzzzz", rev=1)
    expect("E-UID-UNKNOWN", t, i, mode="ingest", store=FakeStore("abcd2345", "acid-base-test", 1, stored_items()))


@test
def neg_stale_rev():
    t, i = good_files(uid="abcd2345", rev=1)
    expect("E-STALE", t, i, mode="ingest", store=FakeStore("abcd2345", "acid-base-test", 2, stored_items()))


@test
def update_with_matching_rev_is_ok():
    st = stored_items()
    t, _ = good_files(uid="abcd2345", rev=2)
    st2 = copy.deepcopy(st)
    st2["uid"], st2["rev"] = "abcd2345", 2
    rep = validate.validate_bundle(t, json.dumps(st2), mode="ingest", store=FakeStore("abcd2345", "acid-base-test", 2, st))
    assert rep.ok, rep.render()


@test
def neg_key_rename():
    st = stored_items()
    t, _ = good_files(uid="abcd2345", rev=2)
    new = copy.deepcopy(st)
    new["uid"], new["rev"] = "abcd2345", 2
    new["pearls"][0]["key"] = "p-renamed"
    expect("E-KEY-RENAME", t, json.dumps(new), mode="ingest", store=FakeStore("abcd2345", "acid-base-test", 2, st))


@test
def neg_unknown_item_id():
    st = stored_items()
    t, _ = good_files(uid="abcd2345", rev=2)
    new = copy.deepcopy(st)
    new["uid"], new["rev"] = "abcd2345", 2
    new["pearls"][0]["id"] = "not-mine"
    expect("E-ITEM", t, json.dumps(new), mode="ingest", store=FakeStore("abcd2345", "acid-base-test", 2, st))


@test
def neg_churn():
    st = stored_items()
    t, _ = good_files(uid="abcd2345", rev=2)
    new = copy.deepcopy(st)
    new["uid"], new["rev"] = "abcd2345", 2
    new["pearls"] = new["pearls"][:5]                       # 5 of 10 pearls dropped = 50% > 30%
    new["pearls"] += [dict(new["pearls"][0], key="p-extra-%d" % n, id=None, text="Extra pearl number %d with a long enough sentence to count." % n) for n in range(0)]
    rep = validate.validate_bundle(t, json.dumps(new), mode="ingest", store=FakeStore("abcd2345", "acid-base-test", 2, st))
    assert "E-CHURN" in codes(rep), rep.render()
    rep2 = validate.validate_bundle(t, json.dumps(new), mode="ingest", store=FakeStore("abcd2345", "acid-base-test", 2, st), allow_churn=0.9)
    assert "E-CHURN" not in codes(rep2)


# ----------------------------------------------------------------------------- mode behaviour

@test
def migrate_mode_downgrades_item_quality():
    t, i = mutate_items(lambda d: d["cards"][8].__setitem__("back", "7.35"))
    rep = validate.validate_bundle(t, i, mode="migrate")
    assert rep.ok and any(w.code == "E-CARD-BACK" for w in rep.warnings), rep.render()


@test
def migrate_mode_allows_contract_clean_raw():
    t, i = good_files()
    t2 = t.replace("## References {#refs}", "## Extra {#extra}\n\n::: html\n<p>hi</p>\n:::\n\n## References {#refs}")
    rep = validate.validate_bundle(t2, i, mode="migrate")
    assert rep.ok, rep.render()


@test
def migrate_mode_rejects_raw_with_external_resource():
    t, i = good_files()
    t2 = t.replace("## References {#refs}", "## Extra {#extra}\n\n::: html\n<script src=\"http://x/y.js\"></script>\n:::\n\n## References {#refs}")
    expect("E-RAW", t2, i, mode="migrate")


@test
def migrate_mode_never_downgrades_structure():
    t, i = good_files()
    expect("E-DIRECTIVE", t.replace("::: refs", "::: bogus"), i, mode="migrate")


# ----------------------------------------------------------------------------- store

def _meta(uid, slug="acid-base-test", rev=0):
    return {"uid": uid, "slug": slug, "rev": rev, "title": "T", "system": "Pulmonology", "subtopic": "x", "legacy": None}


@test
def store_roundtrip_and_history():
    from acumen_core.note_bundle import store as st
    with tempfile.TemporaryDirectory() as tmp:
        s = st.Store(tmp)
        uid = s.new_uid()
        assert len(uid) == spec.UID_LEN and set(uid) <= set(spec.UID_ALPHABET)
        t, i = good_files(uid=uid)
        d = json.loads(i)
        m = s.write(uid, _meta(uid), t, d, "create")
        assert s.find_by_slug("acid-base-test") == uid and s.exists(uid)
        b = s.load(uid)
        assert b["topic"] == t and b["items"]["_bundle"] == "acid-base-test" and b["meta"]["counts"]["mcqs"] == 8
        assert m["topic_sha"] == st.sha256_text(t)
        m2 = s.write(uid, dict(m, rev=1), t, d, "update", "second")
        h = s.history(uid)
        assert [x["action"] for x in h] == ["create", "update"] and h[1]["rev"] == 1 and h[1]["note"] == "second"
        assert m2["created_at"] == m["created_at"]
        assert not [x for x in os.listdir(tmp) if x.startswith(".")], "temp/old folders must not remain"


@test
def store_scan_cache_invalidates():
    from acumen_core.note_bundle import store as st
    with tempfile.TemporaryDirectory() as tmp:
        s = st.Store(tmp)
        t, i = good_files(uid="abcd2345")
        s.write("abcd2345", _meta("abcd2345"), t, json.loads(i), "create")
        assert [m["slug"] for m in s.scan()] == ["acid-base-test"]
        t2, i2 = good_files(slug="other-note", uid="efgh6789")
        s.write("efgh6789", _meta("efgh6789", "other-note"), t2, json.loads(i2), "create")
        assert sorted(m["slug"] for m in s.scan()) == ["acid-base-test", "other-note"]
        assert st.Store(tmp).find_by_slug("other-note") == "efgh6789"


@test
def store_failed_swap_keeps_previous_version():
    from acumen_core.note_bundle import store as st
    with tempfile.TemporaryDirectory() as tmp:
        s = st.Store(tmp)
        t, i = good_files(uid="abcd2345")
        d = json.loads(i)
        s.write("abcd2345", _meta("abcd2345"), t, d, "create")
        real = os.rename
        calls = {"n": 0}

        def flaky(a, b):
            calls["n"] += 1
            if calls["n"] == 2:                      # 1st: old -> .old-, 2nd: .tmp- -> final  (fail here)
                raise OSError("simulated crash")
            return real(a, b)
        os.rename = flaky
        try:
            try:
                s.write("abcd2345", _meta("abcd2345", rev=1), t + "\nCHANGED", d, "update")
                raise AssertionError("write should have failed")
            except OSError:
                pass
        finally:
            os.rename = real
        b = s.load("abcd2345")
        assert b is not None and b["topic"] == t and b["meta"]["rev"] == 0, "previous version must survive a failed swap"


@test
def store_uid_unique_and_cleanup():
    from acumen_core.note_bundle import store as st
    with tempfile.TemporaryDirectory() as tmp:
        s = st.Store(tmp)
        seen = {s.new_uid() for _ in range(200)}
        assert len(seen) == 200
        os.makedirs(os.path.join(tmp, ".tmp-x-1"))
        os.utime(os.path.join(tmp, ".tmp-x-1"), (1, 1))
        assert s.cleanup_stale() == 1


@test
def spec_doc_lists_every_code_and_limit():
    doc = open(os.path.join(ROOT, "docs", "NOTE_BUNDLE_SPEC.md"), encoding="utf-8").read()
    missing = [c for c in spec.CODES if "`%s`" % c not in doc]
    assert not missing, "codes missing from docs/NOTE_BUNDLE_SPEC.md: %s" % missing
    for d in spec.DIRECTIVES:
        assert "::: %s" % d in doc, "directive %s undocumented" % d


XSS = ['<script>alert(1)</script>', '"><img src=x onerror=alert(1)>', "'><svg onload=alert(1)>", "javascript:alert(1)",
       '</style><script>alert(1)</script>', '<iframe src="http://evil/"></iframe>']


@test
def hostile_text_never_becomes_markup():
    """Every authoring surface that accepts free text: payload must come out escaped, never as a tag."""
    for x in XSS:
        t, i = good_files()
        d = json.loads(i)
        t = t.replace('title: "Acid base test note"', 'title: %s' % json.dumps(x)).replace('h1: "Acid-base test note"', 'h1: %s' % json.dumps(x))
        t = t.replace('chips: ["Fixture", "Acid-base"]', 'chips: [%s]' % json.dumps(x)).replace('footer: "Test fixture, not clinical advice."', 'footer: %s' % json.dumps(x))
        t = t.replace("Step one is", x + " Step one is").replace("## Normal values {#values}", "## %s {#values}" % x)
        t = t.replace("| ! pH | 7.35 to 7.45 |", "| ! %s | 7.35 to 7.45 |" % x.replace("|", ""))
        d["cards"][0]["front"] = x + " What is it?"
        d["cards"][0]["back"] = x
        rep = validate.validate_bundle(t, json.dumps(d))
        try:
            html = render.render_page(rep.topic, rep.items)
        except parse.RenderError:
            continue                                     # refused outright is also safe
        body = html.split("<body>", 1)[1]
        assert body.count("<script>") == 3, "payload %r produced an extra <script>" % x
        for bad in ("<img src=x", "<svg onload", "<iframe", "onerror=alert(1)>", "</style><script>"):
            assert bad not in body, "payload %r leaked %r" % (x, bad)
        assert 'onerror=alert' not in body.replace("&quot;", '"').split("<script>")[0] or "&gt;" in body


@test
def hostile_attribute_surfaces_are_refused_or_escaped():
    t, i = good_files()
    for ln in ('{: onmouseover="x()"}', '{: srcdoc="<script>x</script>"}', '{: href="javascript:x"}', '{: style="x:expression(alert(1))"}',
               '{: class="a" id="b"}', '{: .ok #bad"id}'):
        t2 = t.replace("> [!pearl] Read the pH first, then the primary process, then compensation.",
                       "> [!pearl] Read the pH first, then the primary process, then compensation.\n" + ln)
        rep = validate.validate_bundle(t2, i)
        assert not rep.ok, "attribute line %r was accepted" % ln


@test
def section_id_is_escaped_even_if_invalid():
    t, i = good_files()
    rep = validate.validate_bundle(t.replace("{#steps}", '{#a"b}'), i)
    assert not rep.ok and codes(rep) & {"E-SECTION-ID", "E-ATTR"}, rep.render()
    rep = validate.validate_bundle(t.replace("{#steps}", "{#Bad_Id}"), i)
    assert "E-SECTION-ID" in codes(rep), rep.render()


@test
def every_code_has_a_negative_test():
    names = " ".join(fn.__name__ for fn in TESTS)
    src = open(__file__, encoding="utf-8").read()
    skip = {"W-NORMALISED", "W-NO-CITES", "W-CONCEPT-SHARE", "W-MCQ-ANSWER-SPREAD", "W-NEW", "W-DROP", "W-TAXON", "W-NUM"}
    missing = [c for c in spec.CODES if c not in skip and ('"%s"' % c) not in src]
    assert not missing, "error codes without a test: %s" % missing


# ----------------------------------------------------------------------------- practical notes (kind: practical)

def practical_files(slug="pr-test-iabp", uid=None, rev=0, order=1402, extra_fm=(), body=None):
    body = body or ("## At a glance {#glance toc=\"Glance\"}\n\n::: grid glance\n::: card gl1\n**Key numbers**\n\nInflate at the dicrotic notch, deflate before systole.\n:::\n:::\n\n"
                    "## 1 \u00b7 Working principle {#principle toc=\"1 Principle\"}\n\n- Counterpulsation raises diastolic pressure and lowers afterload.\n"
                    "- The helium balloon sits in the descending aorta, just below the left subclavian artery.\n\n"
                    "## 2 \u00b7 Settings {#settings toc=\"2 Settings\"}\n\n| Setting | Usual |\n| --- | --- |\n| Trigger | ECG |\n| Ratio | 1:1 |\n")
    topic = "\n".join([parse.make_header(slug, uid, rev), "---", 'title: "IABP"', 'h1: "Intra-aortic balloon pump"', 'subtitle: "Counterpulsation device"',
                       'system: "ECMO & Mechanical Circulatory Support"', 'subtopic: "IABP"', 'chips: ["A2", "MCS"]', 'footer: "Viva revision aid."',
                       'kind: "practical"', 'order: %d' % order] + list(extra_fm) + ["---", "", body])
    items = {"_bundle": slug, "uid": uid, "rev": rev, "dialect": 1, "cards": [], "mcqs": [], "pearls": []}
    return topic, json.dumps(items)


@test
def practical_good_fixture_is_clean_and_waives_item_minimums():
    t, i = practical_files()
    rep = validate.validate_bundle(t, i)
    assert rep.ok, rep.render()
    assert not [x for x in rep.errors], rep.render()


@test
def neg_practical_kind_value_and_store_mismatch():
    t, i = practical_files()
    expect("E-KIND", t.replace('kind: "practical"', 'kind: "procedure"'), i)

    class TheoryStore(FakeStore):
        kind = "theory"
    expect("E-KIND", t, i, store=TheoryStore("zzzz2345", "other", 0, {}))
    # a theory note dropped into the practical store is refused the same way
    th, ti = good_files()

    class PracStore(FakeStore):
        kind = "practical"
    expect("E-KIND", th, ti, store=PracStore("zzzz2345", "other", 0, {}))


@test
def neg_practical_order():
    t, i = practical_files()
    expect("E-ORDER", t.replace("order: 1402\n", ""), i)
    expect("E-ORDER", t.replace("order: 1402", 'order: "1402"'), i)
    expect("E-ORDER", t.replace("order: 1402", "order: 1000000"), i)
    th, ti = good_files()
    expect("E-ORDER", th.replace('chips: ["Fixture"', 'order: 5\nchips: ["Fixture"', 1), ti)


@test
def practical_waiver_edges():
    thin = "## Only {#only}\n\n" + "word " * 30 + "\n"
    ok = "## Only {#only}\n\n" + "word " * 60 + "\n"
    t, i = practical_files(body=thin)
    expect("E-THIN", t, i)
    t, i = practical_files(body=ok)
    assert validate.validate_bundle(t, i).ok, validate.validate_bundle(t, i).render()
    # the same one-section body as a theory note keeps the 150-word / 3-section gate
    t, i = practical_files(body=ok)
    th = t.replace('kind: "practical"\n', "").replace("order: 1402\n", "")
    rep = validate.validate_bundle(th, i)
    assert "E-THIN" in codes(rep), rep.render()


@test
def practical_page_renders_with_p1_and_no_auto_number():
    t, i = practical_files()
    rep = validate.validate_bundle(t, i)
    html = render.render_page(rep.topic, rep.items)
    assert 'grid glance' in html and "1 \u00b7 Working principle" in html
    assert ".grid.flow" in html, "p1 addendum css missing"
    th, ti = good_files()
    rep2 = validate.validate_bundle(th, ti)
    thtml = render.render_page(rep2.topic, rep2.items)
    assert ".grid.flow" not in thtml and "p1" not in (rep2.topic.fm.get("template") or ""), "theory page must not load the p1 addendum"


@test
def practical_store_routing_and_ingest_roundtrip():
    from acumen_core.note_bundle import ingest, project, read, store as st
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b, tempfile.TemporaryDirectory() as out:
        ts, ps = st.Store(a), st.Store(b, kind="practical")
        targets = project.Targets(os.path.join(out, "fc"), os.path.join(out, "mcq"), os.path.join(out, "pearls.json"))
        t, i = practical_files()
        tp, ip = os.path.join(out, "x.topic.md"), os.path.join(out, "x.items.json")
        open(tp, "w", encoding="utf-8").write(t)
        open(ip, "w", encoding="utf-8").write(i)
        ent = {"topic": tp, "items": ip, "slug": "pr-test-iabp"}
        assert ingest.store_for_ent(ent, ts, ps) is ps
        th, ti = good_files()
        open(tp, "w", encoding="utf-8").write(th)
        assert ingest.store_for_ent(ent, ts, ps) is ts
        # ingest into the practical store only
        o = ingest.ingest_texts("pr-test-iabp", t, i, ps, targets)
        assert o.action == "new", (o, o.report and o.report.render())
        assert ps.find_by_slug("pr-test-iabp") and not ts.find_by_slug("pr-test-iabp")
        assert not os.path.exists(os.path.join(out, "fc")) and not os.path.exists(os.path.join(out, "pearls.json")), "empty items must project nothing"
        meta = ps.scan()[0]
        assert meta["kind"] == "practical" and meta["order"] == 1402 and meta["template"] == "p1"
        # read side: practical rows only through the practical root; theory scanner sees nothing
        rows = read.rows(b)
        assert len(rows) == 1 and rows[0]["kind"] == "practical" and rows[0]["order"] == 1402
        assert read.rows(a) == []
        html = read.render_html(meta["uid"], b)
        assert html and "Working principle" in html
        # the same text into the theory store is refused
        o2 = ingest.ingest_texts("pr-test-iabp", t, i, ts, targets)
        assert o2.action == "reject" and "E-KIND" in o2.report.codes()
        # a re-drop is a no-op; an edit bumps rev and keeps the uid
        o3 = ingest.ingest_texts("pr-test-iabp", t, i, ps, targets)
        assert o3.ok and o3.rev == 0 and o3.uid == meta["uid"], o3
        t2, i2 = practical_files(uid=meta["uid"], rev=0, body=practical_files()[0].split("---\n\n", 1)[1] + "\nAn added sentence about timing errors.\n")
        o4 = ingest.ingest_texts("pr-test-iabp", t2, i2, ps, targets)
        assert o4.ok and o4.uid == meta["uid"] and o4.rev == 1, (o4, o4.report and o4.report.render())


@test
def practical_uids_never_collide_with_theory_uids():
    from acumen_core.note_bundle import store as st
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
        ps = st.Store(b, kind="practical")
        t, i = good_files(uid="abcd2345")
        st.Store(a).write("abcd2345", _meta("abcd2345"), t, json.loads(i), "create")
        os.environ["NOTE_BUNDLES_DIR"] = a
        try:
            for _ in range(50):
                assert ps.new_uid() != "abcd2345"
        finally:
            os.environ.pop("NOTE_BUNDLES_DIR", None)


# ----------------------------------------------------------------------------- chat skill's generated validator

def _load_generated():
    import importlib.util
    path = os.path.join(ROOT, ".claude", "skills", "hackccm-note-bundle", "validate_bundle.py")
    sp = importlib.util.spec_from_file_location("validate_bundle_generated", path)
    mod = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(mod)
    return mod._load()


@test
def skill_validator_is_current():
    import importlib.util
    sp = importlib.util.spec_from_file_location("build_skill_validator", os.path.join(ROOT, "scripts", "build_skill_validator.py"))
    b = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(b)
    cur = open(b.OUT, encoding="utf-8", newline="").read()
    assert cur == b.build(), "validate_bundle.py is stale: run python scripts/build_skill_validator.py"


@test
def practical_skill_copy_is_current_and_examples_validate():
    import importlib.util
    sp = importlib.util.spec_from_file_location("build_skill_validator", os.path.join(ROOT, "scripts", "build_skill_validator.py"))
    b = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(b)
    assert open(b.POUT, encoding="utf-8", newline="").read() == b.build(), "practical skill validate_bundle.py is stale"
    assert open(b.PDIALECT_OUT, encoding="utf-8", newline="").read() == b.build_dialect(), "practical skill dialect.md is stale"
    exd = os.path.join(b.PSKILL, "examples")
    names = sorted(os.listdir(exd))
    assert names, "practical skill has no examples"
    for n in names:
        t = open(os.path.join(exd, n, "topic.md"), encoding="utf-8").read()
        i = open(os.path.join(exd, n, "items.json"), encoding="utf-8").read()
        rep = validate.validate_bundle(t, i)
        assert rep.ok and rep.topic.fm.get("kind") == "practical", "%s: %s" % (n, rep.render()[:600])


@test
def ask_block_is_collapsible_and_is_topic_text():
    t, i = practical_files()
    t = t.rstrip("\n") + "\n\n## Examiner questions {#viva-questions}\n\n::: ask Why is helium used in the balloon (and not CO2)?\nHelium has a low density, so it shuttles quickly.\n\n- Faster timing\n:::\n"
    rep = validate.validate_bundle(t, i)
    assert rep.ok, rep.render()
    html = render.render_page(rep.topic, rep.items)
    assert '<details class="fc ask">' in html and "<summary>Why is helium used in the balloon (and not CO2)?</summary>" in html
    assert "<li>Faster timing</li>" in html
    text = plain.to_plain(rep.topic, rep.items)
    assert "Why is helium used" in text and "shuttles quickly" in text
    units = parse.text_units(rep.topic.sections[-1].lines)
    assert any("Why is helium" in u for u in units), units


@test
def ask_block_needs_a_question_and_an_answer():
    t, i = practical_files()
    for bad in ("::: ask\nText.\n:::\n", "::: ask Why?\n:::\n"):
        rep = validate.validate_bundle(t.rstrip("\n") + "\n\n## Q {#q}\n\n" + bad, i)
        assert "E-DIRECTIVE" in codes(rep), rep.render()


def _md_to_hcm():
    import importlib.util
    sp = importlib.util.spec_from_file_location("md_to_hcm", os.path.join(ROOT, "scripts", "migrate", "md_to_hcm.py"))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


_LEGACY_MD = """![x]

<img src="https://example.invalid/logo.png" style="height:64px"/>

## Septic Cardiomyopathy (SICM)

Septic cardiomyopathy is a reversible, acute cardiac dysfunction in sepsis. [^1_1][^1_2] It carries a high mortality. [^1_9]

***

## 1. Diagnosis

| Test | Finding |
|---|---|
| Echo | Low EF {x} |
| Troponin | Raised | extra | cell |
| BNP |

- Check lactate
  - repeat in 2 h
1. First step
2. Second step

> **Note:** local protocol applies.

```text
Shock
  |
  v
Echo
```

<span style="display:none">[^1_9]</span>

<div align="center">⁂</div>

[^1_1]: https://example.org/a
[^1_2]: https://example.org/b(c)
"""


@test
def md_to_hcm_converts_a_legacy_note_cleanly():
    m = _md_to_hcm()
    topic_md, st = m.to_topic(_LEGACY_MD, "septic-cardiomyopathy", "Septic Cardiomyopathy", "Sepsis", "Sepsis-Induced Cardiac Dysfunction", "2026-01-01", uid="abcd2345")
    items = json.dumps({"_bundle": "septic-cardiomyopathy", "uid": "abcd2345", "rev": 0, "dialect": 1, "cards": [], "mcqs": [], "pearls": []})
    rep = validate.validate_bundle(topic_md, items, mode="migrate")
    assert not [e for e in rep.errors if not e.code.endswith("COUNT") and e.code != "E-THIN"], [(e.code, e.msg) for e in rep.errors]
    assert st["fences"] == 1 and st["quotes"] == 1 and st["nested_items"] == 1 and st["refs"] == 2
    assert st["cites_dropped"] == 1                                   # [^1_9] has no definition: dropped, never invented
    assert "[^1]" in topic_md and "[^2]" in topic_md and "1_" not in topic_md.split("---")[2].split("::: refs")[0]
    assert "example.invalid" not in topic_md and "display:none" not in topic_md and "⁂" not in topic_md
    assert "- ↳ repeat in 2 h" in topic_md and "https://example.org/b%28c%29" in topic_md
    assert "Raised \\| extra \\| cell" in topic_md and topic_md.count("| --- |") == 1       # ragged rows normalised to the header width
    html = render.render_page(parse.parse_topic(topic_md), None, allow_raw=True, with_template=False)
    assert "<pre" in html and "Shock" in html
    chat = validate.validate_bundle(topic_md, items, mode="chat")
    assert "E-RAW" in chat.codes(), "raw <pre> must stay forbidden in chat mode"


@test
def plain_keeps_text_of_raw_blocks_but_not_scripts():
    m = _md_to_hcm()
    topic_md, _ = m.to_topic(_LEGACY_MD, "septic-cardiomyopathy", "Septic Cardiomyopathy", "Sepsis", "X Y", "2026-01-01")
    pm = plain.to_plain(parse.parse_topic(topic_md), None)
    assert "```" in pm and "Shock" in pm and "Echo" in pm and "<pre" not in pm
    raw = topic_md.replace("::: html", "::: html\n<script>var secret = 1;</script>\n<style>.a{}</style>\n<p>Visible text</p>", 1)
    pm2 = plain.to_plain(parse.parse_topic(raw), None)
    assert "secret" not in pm2 and ".a{}" not in pm2 and "Visible text" in pm2


@test
def skill_dialect_reference_is_current():
    import importlib.util
    sp = importlib.util.spec_from_file_location("build_skill_validator", os.path.join(ROOT, "scripts", "build_skill_validator.py"))
    b = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(b)
    cur = open(b.DIALECT_OUT, encoding="utf-8", newline="").read()
    assert cur == b.build_dialect(), "dialect.md is stale: run python scripts/build_skill_validator.py"


@test
def skill_has_required_files_and_frontmatter():
    sk = os.path.join(ROOT, ".claude", "skills", "hackccm-note-bundle")
    for f in ("SKILL.md", "dialect.md", "validate_bundle.py", "examples/abga-in-icu/topic.md", "examples/abga-in-icu/items.json",
              "examples/mechanical-circulatory-support-icu/topic.md", "examples/mechanical-circulatory-support-icu/items.json"):
        assert os.path.exists(os.path.join(sk, f)), f
    head = open(os.path.join(sk, "SKILL.md"), encoding="utf-8").read().split("---")
    assert head[0] == "" and "name: hackccm-note-bundle" in head[1] and "description:" in head[1]
    text = open(os.path.join(sk, "SKILL.md"), encoding="utf-8").read()
    for ref in ("validate_bundle.py", "dialect.md", "examples/abga-in-icu/", "examples/mechanical-circulatory-support-icu/"):
        assert ref in text, "SKILL.md does not mention " + ref


@test
def skill_examples_validate_clean_in_both_validators():
    pkg = _load_generated()
    sk = os.path.join(ROOT, ".claude", "skills", "hackccm-note-bundle", "examples")
    names = sorted(os.listdir(sk))
    assert len(names) >= 2, names
    for n in names:
        topic = open(os.path.join(sk, n, "topic.md"), encoding="utf-8", newline="").read()
        items = open(os.path.join(sk, n, "items.json"), encoding="utf-8", newline="").read()
        a = validate.validate_bundle(topic, items, mode="chat")
        b = pkg.validate.validate_bundle(topic, items, mode="chat")
        assert a.ok and not a.errors, (n, [e.code for e in a.errors])
        assert a.as_dict() == b.as_dict(), n
        assert b"\r" not in topic.encode() and topic.startswith("<!-- hcm-bundle: %s | uid: - | rev: 0 | dialect: 1 -->" % n), n
        d = json.loads(items)
        assert d["_bundle"] == n and d["uid"] is None and d["rev"] == 0
        for kind in ("cards", "mcqs", "pearls"):
            assert d[kind] and all(x["id"] is None for x in d[kind]), (n, kind)


@test
def read_path_rows_aliases_and_flag():
    """Phase 5: portal row shape, legacy id/rel/alias mapping, retired rels, render cache, flag kill-switch."""
    from acumen_core.note_bundle import read as rd, store as st
    from portal import bundles
    with tempfile.TemporaryDirectory() as tmp:
        s = st.Store(tmp)
        t, i = good_files(uid="abcd2345")
        meta = dict(_meta("abcd2345"), title="Acid-Base", date_added="2026-01-02", shape="html", seed=True,
                    legacy={"id": "Acid_Base.md", "rel": "Pulmonology/x/Acid_Base.md",
                            "aliases": [{"id": "Old.md", "rel": "Pulmonology/x/Old.md"}]})
        s.write("abcd2345", meta, t, json.loads(i), "create")
        rows = rd.rows(os.path.abspath(tmp))
        assert len(rows) == 1
        r = rows[0]
        assert r["id"] == "Acid_Base.md" and r["rel"] == "Pulmonology/x/Acid_Base.md" and r["fmt"] == "html" and r["uid"] == "abcd2345"
        assert r["date_added"] == "2026-01-02" and r["system"] == "Pulmonology" and r["md"].strip() and r["html_rel"] == ""
        assert set(r) >= {"id", "title", "md", "system", "subtopic", "rel", "date_added", "fmt", "html_rel"}
        am = rd.aliases(os.path.abspath(tmp))
        assert am["Old.md"] == "Acid_Base.md" and am["Pulmonology/x/Old.md"] == "Acid_Base.md"
        assert rd.retired_rels(os.path.abspath(tmp)) >= {"Pulmonology/x/Acid_Base.md", "Pulmonology/x/Old.md"}
        h = rd.render_html("abcd2345", os.path.abspath(tmp))
        assert h and h.lstrip().lower().startswith("<!doctype html") and rd.render_html("abcd2345", os.path.abspath(tmp)) is h
        assert rd.render_html("zzzzzzzz", os.path.abspath(tmp)) is None
        # flag off: loader output is returned untouched; flag on: bundle replaces + hides retired file notes
        file_notes = [{"id": "Old.md", "rel": "Pulmonology/x/Old.md", "title": "Old", "system": "Pulmonology", "subtopic": "x"},
                      {"id": "Other.md", "rel": "A/b/Other.md", "title": "Other", "system": "A", "subtopic": "b"}]
        old_env = {k: os.environ.get(k) for k in ("NOTE_BUNDLES", "NOTE_BUNDLES_DIR")}
        from acumen_core import config
        old_dir = config.NOTE_BUNDLES_DIR
        try:
            os.environ["NOTE_BUNDLES_DIR"] = tmp
            os.environ.pop("NOTE_BUNDLES", None)
            config.NOTE_BUNDLES_DIR = tmp
            assert bundles.merge_notes(file_notes) is file_notes and bundles.alias_map() == {}
            assert bundles.remap_progress({"notes": {"Old.md": {"p": 50}}}) == {"notes": {"Old.md": {"p": 50}}}
            os.environ["NOTE_BUNDLES"] = "1"
            merged = bundles.merge_notes(file_notes)
            assert [n["id"] for n in merged] == ["Other.md", "Acid_Base.md"] or {n["id"] for n in merged} == {"Other.md", "Acid_Base.md"}
            prog = bundles.remap_progress({"notes": {"Old.md": {"p": 90, "r": "2026-01-01"}, "Acid_Base.md": {"p": 20}}, "last": {"note": "Old.md"}})
            assert prog["notes"]["Acid_Base.md"] == {"p": 90, "r": "2026-01-01"} and prog["last"]["note"] == "Acid_Base.md"
            bm = bundles.remap_bookmarks({"items": {"note:Old.md": {"ref": "note:Old.md", "kind": "note"}}, "folders": {}})
            assert list(bm["items"]) == ["note:Acid_Base.md"] and bm["items"]["note:Acid_Base.md"]["ref"] == "note:Acid_Base.md"
        finally:
            config.NOTE_BUNDLES_DIR = old_dir
            for k, v in old_env.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v


@test
def zz_skill_validator_matches_repo_on_every_case():
    pkg = _load_generated()
    assert len(CASES) > 40, "expected the negative fixtures to have been recorded (run the whole suite)"
    good = good_files()
    todo = [(good[0], good[1], "chat")] + CASES
    bad = []
    for topic, items, mode in todo:
        a = validate.validate_bundle(topic, items, mode=mode).as_dict()
        b = pkg.validate.validate_bundle(topic, items, mode=mode).as_dict()
        if a != b:
            bad.append((a["errors"][:2], b["errors"][:2]))
    assert not bad, "generated validator disagrees with the repo on %d of %d cases, e.g. %r" % (len(bad), len(todo), bad[0])


# ----------------------------------------------------------------------------- guideline pages (kind: guideline)

GEX = os.path.join(ROOT, ".claude", "skills", "hackccm-guideline-bundle", "examples", "aga-cdi-update-2026")


def guideline_files():
    return (open(os.path.join(GEX, "topic.md"), encoding="utf-8").read(), open(os.path.join(GEX, "items.json"), encoding="utf-8").read())


def _swap(t, a, b):
    assert t.count(a) >= 1, a
    return t.replace(a, b, 1)


@test
def guideline_example_is_clean_and_renders_with_g1():
    t, i = guideline_files()
    rep = validate.validate_bundle(t, i)
    assert rep.ok and not rep.warnings, rep.render()
    assert rep.stats["recommendations"] == 14
    html = render.render_page(rep.topic, rep.items)
    assert html.count('class="trial"') == 14 and '<a href="#bpa-4"><b>200 mg BD</b>' in html
    assert "g1 = guideline pages. Runs after" in html and ".glwrap" in html and 'data-ex="fidaxomicin, ileus, FMT"' in html
    assert "claude.ai" not in html and "All guidelines" not in html
    th, ti = good_files()
    r2 = validate.validate_bundle(th, ti)
    other = render.render_page(r2.topic, r2.items)
    assert "glwrap" not in other and "data-ex" not in other and "<main>" in other, "a theory page must not load the guideline template"
    assert "200 mg BD" in plain.to_plain(rep.topic) and any("200 mg BD oral fidaxomicin" in u for u in parse.text_units(rep.topic.sections[0].lines))


@test
def neg_guideline_source_and_frontmatter():
    t, i = guideline_files()
    line = [x for x in t.split("\n") if x.startswith("source_file:")][0]
    expect("E-GL-SOURCE", t.replace(line + "\n", ""), i)
    expect("E-GL-SOURCE", t.replace(line, 'source_file: "folder/x.pdf"'), i)
    expect("E-GL-SOURCE", t.replace("year: 2026", 'year: "2026"'), i)
    expect("E-FM", t.replace('kind: "guideline"', 'kind: "guideline"\ntemplate: "v2"'), i)
    th, ti = good_files()
    expect("E-FM", th.replace("---\n", '---\nyear: 2026\n', 1), ti)
    assert "E-FM" in codes(validate.validate_bundle(th.replace("---\n", '---\ntemplate: "g1"\n', 1), ti))


@test
def neg_guideline_summary():
    t, i = guideline_files()
    expect("E-GL-SUMMARY", t.replace("> [!pearl] **Bottom line:**", "**Bottom line:**"), i)
    expect("E-GL-SUMMARY", t.replace("{#bottom ", "{#start "), i)


@test
def neg_guideline_recommendations():
    t, i = guideline_files()
    expect("E-GL-REC", _swap(t, "tag neutral: Best practice advice\n", ""), i)                 # no grade
    expect("E-GL-REC", _swap(t, "tag neutral: Best practice advice\n", "tag neutral: Good idea\n"), i)
    expect("E-GL-REC", _swap(t, "meta: BPA 2\n", "meta: BPA 1\n"), i)                          # repeated number
    expect("E-GL-REC", _swap(t, "meta: BPA 2\n", ""), i)
    expect("E-GL-REC", _swap(t, "meta: BPA 2\n", "meta: number two\n"), i)
    ok = _swap(t, "tag neutral: Best practice advice\n", "tag neutral: Ungraded\n")             # ungraded is a legal, honest grade
    assert validate.validate_bundle(ok, i).ok
    for label in ("Rec 4.2.1", "Rec 10A", "GPS 1", "CQ 2", "Statement 5", "Item 7"):             # the ways the 64 saved guidelines number theirs
        rep = validate.validate_bundle(_swap(t, "meta: BPA 2\n", "meta: %s\n" % label), i)
        assert rep.ok, (label, rep.render()[:400])


@test
def neg_guideline_numbers_and_gaps():
    t, i = guideline_files()
    expect("E-GL-NUM", _swap(t, "| BPA 3\n", "| BPA 99\n"), i)
    expect("E-GL-NUM", _swap(t, "::: numbers\n", "::: numbers\n- 5 days | too many lines | BPA 1\n"), i)
    rep = validate.validate_bundle(_swap(t, "- 200 mg BD |", "- 300 mg BD |"), i)
    assert rep.ok and any(w.code == "W-GL-NUM" and "300" in w.msg for w in rep.warnings), rep.render()
    rep = validate.validate_bundle(_swap(t, "meta: BPA 14\n", "meta: BPA 16\n"), i)
    assert any(w.code == "W-GL-GAP" and "14, 15" in w.msg for w in rep.warnings), rep.render()
    th, ti = good_files()
    expect("E-DIRECTIVE", th.rstrip("\n") + "\n\n::: numbers\n- 1 | x | Rec 1\n:::\n", ti)     # guidelines only


@test
def guideline_ingest_roundtrip_projection_and_portal_merge():
    from acumen_core import config as cfg
    from acumen_core.note_bundle import ingest, project, read, store as st
    from portal import guidelines as pg
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as p, tempfile.TemporaryDirectory() as g, tempfile.TemporaryDirectory() as out:
        ts, ps, gs = st.Store(a), st.Store(p, kind="practical"), st.Store(g, kind="guideline")
        targets = project.Targets(os.path.join(out, "fc"), os.path.join(out, "mcq"), os.path.join(out, "pearls.json"))
        t, i = guideline_files()
        tp, ip = os.path.join(out, "x.topic.md"), os.path.join(out, "x.items.json")
        open(tp, "w", encoding="utf-8").write(t)
        open(ip, "w", encoding="utf-8").write(i)
        ent = {"slug": "aga-cdi-update-2026", "topic": tp, "items": ip}
        assert ingest.store_for_ent(ent, ts, ps, gs) is gs
        assert "E-KIND" in ingest.ingest_texts(ent["slug"], t, i, ts, targets).report.codes()
        o = ingest.ingest_pair(ent, gs, targets)
        assert o.action == "new", (o, o.report and o.report.render())
        m = gs.scan()[0]
        sf = "AGA_Clinical_Practice_Update_on_Management_of_Clostridioides_difficile.pdf"
        assert (m["kind"], m["template"], m["source_file"], m["year"]) == ("guideline", "g1", sf, 2026)
        assert ingest.store_for_ent({"topic": None, "items": os.path.join(g, m["uid"], "items.json")}, ts, ps, gs) is gs
        assert ingest.ingest_pair(ent, gs, targets).action == "noop"
        pearls = json.load(open(targets.pearls_path, encoding="utf-8"))
        assert len(pearls) == 11 and all(x["type"] == "Guideline" and x["file_name"] == sf for x in pearls)
        qs = json.load(open(os.path.join(out, "mcq", "Gastroenterology", "Gastrointestinal Infections.json"), encoding="utf-8"))["questions"]
        assert len(qs) == 9 and all(q["source"]["kind"] == "guideline" and q["source"]["ref"] == sf for q in qs)
        # the same source file cannot become a second page, under any extension
        t2, i2 = t.replace("aga-cdi-update-2026", "aga-other", 1).replace(sf, sf[:-4] + ".json"), i.replace("aga-cdi-update-2026", "aga-other", 1)
        assert "E-GL-SOURCE" in ingest.ingest_texts("aga-other", t2, i2, gs, targets).report.codes()
        # portal: the ledger row keeps its id and file name; a page without a row gets its own; nothing without a store
        keep = cfg.GUIDELINE_BUNDLES_DIR
        cfg.GUIDELINE_BUNDLES_DIR = g
        try:
            rows = [{"id": "0", "type": "Review", "file_name": sf}, {"id": "1", "type": "Guideline", "file_name": sf, "title": "old", "system": "x", "subtopic": "x"}]
            got = pg.merge(rows)
            assert len(got) == 2 and got[0] is rows[0] and got[1]["id"] == "1" and got[1]["page"] is True and got[1]["system"] == "Gastroenterology"
            only = pg.merge([])
            assert len(only) == 1 and only[0]["id"] == "g-" + m["uid"] and only[0]["file_name"] == sf and only[0]["year"] == "2026"
            assert pg.page_html(pg.find(sf[:-4] + ".json")) and pg.find("nothing.pdf") is None and pg.find("") is None
            cfg.GUIDELINE_BUNDLES_DIR = os.path.join(g, "missing")
            assert pg.merge(rows) is rows
        finally:
            cfg.GUIDELINE_BUNDLES_DIR = keep
        assert read.rows(a) == [] and read.rows(p) == []


@test
def guideline_pages_in_the_repo_validate_and_render():
    from acumen_core import config as cfg
    from acumen_core.note_bundle import read, store as st
    s = st.Store(cfg.GUIDELINE_BUNDLES_DIR, kind="guideline")
    for m in s.scan():
        b = s.load(m["uid"])
        rep = validate.validate_bundle(b["topic"], json.dumps(b["items"], ensure_ascii=False), mode="ingest", store=s)
        assert rep.ok, "%s: %s" % (m["slug"], rep.render()[:600])
        assert read.render_html(m["uid"], cfg.GUIDELINE_BUNDLES_DIR), m["slug"]


@test
def guideline_skill_is_current_and_its_tool_works():
    import contextlib
    import importlib.util
    import io
    def load(name, path):
        sp = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(mod)
        return mod
    b = load("build_skill_validator", os.path.join(ROOT, "scripts", "build_skill_validator.py"))
    assert open(b.GOUT, encoding="utf-8", newline="").read() == b.build(), "guideline skill validate_bundle.py is stale"
    assert open(b.GDIALECT_OUT, encoding="utf-8", newline="").read() == b.build_dialect(), "guideline skill dialect.md is stale"
    tool = load("guideline_tool", os.path.join(b.GSKILL, "guideline_tool.py"))
    rec = lambda i, s, g, e: {"rec_id": i, "statement": s, "strength": g, "evidence_grade": e}
    src = {"title": "Test Guideline", "year": 2025, "issuing_bodies": ["ABC"], "doi": "https://doi.org/10.1/x", "one_line_summary": "Give *drug* early.",
           "key_pearls": ["Point one"], "recommendation_blocks": [{"topic": "Drugs", "narrative": "- Because it works",
            "recommendations": [rec("R1.1", "We recommend **5 mg/kg** of drug.", "strong", "high"), rec("R1.2", "We suggest against 2*3 mL of other.", "weak", "low"),
                                rec("R1.3", "Consider this.", None, None)]}]}
    with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()):
        j = os.path.join(d, "s.json")
        json.dump(src, open(j, "w"))
        tool.draft(j, "test-guideline", "Sepsis", "Septic Shock", "x.pdf", d)
        tp = os.path.join(d, "test-guideline.topic.md")
        t = open(tp, encoding="utf-8").read()
        assert "meta: Rec 1.1" in t and "tag mixed: Weak, against" in t and "tag neutral: Ungraded" in t and 'doi: "10.1/x"' in t
        errs = codes(validate.validate_bundle(t, open(os.path.join(d, "test-guideline.items.json")).read()))
        assert not errs - {"E-CARD-COUNT", "E-CARD-PAGE", "E-MCQ-COUNT", "E-PEARL-COUNT", "E-THIN"}, errs
        assert tool.compare(tp, j) == 0
        for a, z in (("5 mg/kg", "6 mg/kg"), ("tag benefit: Strong", "tag mixed: Weak"), ("t: Consider this.", "t: Do this.")):
            open(tp, "w", encoding="utf-8").write(t.replace(a, z))
            assert tool.compare(tp, j) == 1, a
        ag = lambda x: tool.grade(rec("1", x, "strong", None))[1].endswith("against")
        assert ag("We do not recommend rFVIIa.") and ag("We suggest not using X.") and ag("X should probably not be used.") and ag("Avoid X.")
        assert not ag("Add an agent active against MRSA.") and not ag("Benefit should be weighed against risk.") and not ag("Use Y and avoid X if possible.")
        assert tool.numbers_for([rec("", "a", 0, 0), rec("2", "b", 0, 0)]) == (["Item 1", "Item 2"], False)


def main():
    only = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "-k" else ""
    failed = []
    run = 0
    for fn in TESTS:
        if only and only not in fn.__name__:
            continue
        run += 1
        try:
            fn()
        except Exception as ex:                                       # noqa: BLE001
            failed.append((fn.__name__, "%s: %s" % (type(ex).__name__, str(ex)[:900])))
    print("%d tests, %d failed" % (run, len(failed)))
    for n, m in failed:
        print("FAIL", n, "\n   ", m.replace("\n", "\n    "))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
