"""viva_to_hcm.py - DEV-ONLY (needs beautifulsoup4): DrNB "table station" viva HTML files -> practical note bundles.

    python scripts/migrate/viva_to_hcm.py --src practical/source --out migration_work/practical      # convert only (no store)
    python scripts/migrate/viva_to_hcm.py --src practical/source --ingest                             # convert + ingest into practical_bundles/
    python scripts/migrate/viva_to_hcm.py --src practical/source --report                             # parity report only

One source file = several parts (A/B/C/D); one part = one Practical tile; one `section.inst` (and each hero / part
intro / `#rapid` block) = one bundle (`topic.md` + an empty-items `items.json`), `kind: "practical"`, `order` =
tile number * 100 + position. Output pairs go through the real ingester (`acumen_core.note_bundle.ingest.ingest_texts`),
so uids, hashes and history are identical to a drop-folder ingest. Production code never imports this file.

Reuses the proven emitters of `html_to_hcm.py` (inline, list, table) and adds the viva components:
.glance -> `::: grid glance`, .g2 -> `::: grid g2`, .flow/.circ/.fork/.fs -> `::: grid flow|fork` + `::: card fs`,
.box pearl|trap|mn -> callouts, .svgbox/.wave2/.wave3 -> `::: figure` (palette-mapped, scaled up when narrower than 200).
Nothing is dropped silently: whatever the converter cannot express is listed in the report and the run exits non-zero.
"""
import argparse
import html as _html
import json
import os
import re
import sys

from bs4 import BeautifulSoup, Comment, NavigableString, Tag

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)
import html_to_hcm as H                                            # noqa: E402
from acumen_core.note_bundle import parse as _parse, render as _render   # noqa: E402

DIALECT = 1

# ------------------------------------------------------------------------------------------------ layout of the 5 files
# file key -> (file-name fragment, list of (tile name, tile number) per part in document order, footer fallback)
FILES = {
    "airway": ("Airway_Oxygen", [("Laryngoscopy & Intubation Adjuncts", 1), ("Supraglottic Airways & Tubes", 2),
                                  ("Airway Adjuncts & Rescue", 3), ("Oxygen Delivery & Manual Ventilation", 4)]),
    "neuro": ("Neuromonitoring", [("Neuromonitoring", 5), ("Pleural, Airway & GI-Bleeding Procedures", 6),
                                   ("Vascular, Neuraxial & Enteral Access", 7)]),
    "mon": ("Monitoring_Support", [("Point-of-Care Lab & Metabolic Monitoring", 8), ("Pressure & Temperature Management", 9),
                                    ("Infusion, Feeding & Warming Devices", 10)]),
    "haemo": ("Haemodynamic", [("Invasive Pressure Monitoring", 11), ("Cardiac Output Monitors", 12),
                                ("Tissue Oxygenation & Ultrasound", 13)]),
    "ecmo": ("ECMO_Pacing", [("ECMO & Mechanical Circulatory Support", 14), ("Defibrillation & Pacing", 15),
                              ("Renal Replacement & Blood Purification", 16)]),
}
TOOLKIT = ("Viva Toolkit", 17)
TOOLKIT_NAMES = {"airway": "Airway & Oxygen", "neuro": "Neuromonitoring & Procedures", "mon": "Monitoring & Support Devices",
                 "haemo": "Haemodynamic Monitoring", "ecmo": "ECMO, Pacing & RRT"}
# part-intro blocks that sit between a part header and its first instrument: (file, part index) -> (slug tail, page title)
INTROS = {("airway", 0): ("common-ground", "Common ground for all laryngoscopes"),
          ("airway", 1): ("sga-compared", "Supraglottic devices compared"),
          ("ecmo", 2): ("rrt-physics", "Core physics of RRT")}
# palette mapping of the viva colour tokens inside SVGs (docs/NOTE_BUNDLE_SPEC.md "Figures")
SVG_TOKENS = {"--a": "--blue", "--a-bg": "--blue-l", "--s": "--teal", "--s-bg": "--teal-l", "--d": "--purple", "--d-bg": "--purple-l",
              "--o": "--orange", "--o-bg": "--orange-l", "--go-l": "--green", "--go": "--green-l", "--trap-l": "--red", "--trap": "--red-l",
              "--num-l": "--amber", "--num": "--amber-l", "--pearl-l": "--amber", "--pearl": "--amber-l", "--soft": "--grey-l", "--stop-l": "--red",
              "--stop": "--red-l"}


class Issues:
    def __init__(self):
        self.items = []

    def add(self, where, msg):
        self.items.append((where, msg))


ISS = Issues()


def slugify(t, maxlen=40):
    t = re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    t = re.sub(r"^[^a-z]+", "", t)
    return (t[:maxlen].strip("-")) or "section"


def plain(el):
    return re.sub(r"\s+", " ", el.get_text(" ") if hasattr(el, "get_text") else str(el)).strip()


def jstr(s):
    return json.dumps(s, ensure_ascii=False)


# ------------------------------------------------------------------------------------------------ source clean-up
def normalise(soup):
    """Make the viva markup acceptable to the shared inline/table emitters without changing any text."""
    for t in soup.find_all(["td", "th"]):
        for k in list(t.attrs):
            if k not in ("colspan", "rowspan"):
                del t[k]
    for t in soup.find_all(["b", "i", "span", "strong", "em"]):
        if t.name in ("b", "strong") and "hl" in (t.get("class") or []):
            inner = soup.new_tag("b")
            inner.extend(list(t.contents))
            t.clear()
            t.name = "span"
            t.attrs = {"class": ["hl"]}
            t.append(inner)
            continue
        if t.get("style") is not None:
            del t["style"]
    for t in soup.find_all("tr"):
        if t.get("class") and t["class"] not in (["grp"],):
            del t["class"]
    for a in soup.find_all("a"):
        h = a.get("href", "")
        if h.startswith("http"):
            a["href"] = h.replace("\\", "/").replace(" ", "%20")
            a.attrs = {"href": a["href"], "target": "_blank", "rel": ["noopener", "noreferrer"]}
        elif h.startswith("#"):
            a.unwrap()
    for c in soup.find_all(string=lambda x: isinstance(x, Comment)):
        c.extract()
    return soup


# ------------------------------------------------------------------------------------------------ figures
def _scaled_svg(svg, where):
    vb = [float(x) for x in re.split(r"[ ,]+", svg["viewbox"].strip())]
    w, h = vb[2], vb[3]
    k = 1.0
    if w < 200:
        k = round(200.0 / w + 0.05, 2)
    inner = "".join(str(c) for c in svg.contents)
    for a, b in SVG_TOKENS.items():
        inner = inner.replace("var(%s)" % a, "var(%s)" % b)
    inner = re.sub(r'\s(?:width|height)="[^"]*"', "", inner)
    if k != 1.0:
        inner = '<g transform="scale(%s)">%s</g>' % (k, inner)
    return '<svg viewBox="0 0 %g %g">%s</svg>' % (round(w * k, 1), round(h * k, 1), inner)


def figure_md(svg, caption, ctx, where):
    fid = ctx.fig_id(caption or "figure")
    alt = (caption or "Diagram").replace('"', "'").replace("{", "(").replace("}", ")")[:190]
    if len(alt) < 3:
        alt = "Diagram"
    return ['::: figure %s alt="%s"' % (fid, alt), caption or "", _scaled_svg(svg, where), ":::"]


# ------------------------------------------------------------------------------------------------ blocks
class Ctx:
    def __init__(self, where):
        self.where = where
        self.figs = set()
        self.nfig = 0

    def fig_id(self, caption):
        base = slugify(caption, 24) or "fig"
        base = re.sub(r"[^a-z0-9-]", "", base)
        if len(base) < 2:
            base = "fig"
        fid, n = base, 2
        while fid in self.figs:
            fid = "%s-%d" % (base[:28], n)
            n += 1
        self.figs.add(fid)
        return fid


INLINE = {"b", "strong", "i", "em", "span", "a", "code", "sub", "sup", "br"}


def para(nodes, ctx):
    """Inline nodes -> paragraph lines (a <br> starts a new paragraph)."""
    wrap = BeautifulSoup("<div></div>", "html.parser").div
    parts = [[]]
    for n in nodes:
        if isinstance(n, Tag) and n.name == "br":
            parts.append([])
        else:
            parts[-1].append(n)
    out = []
    for p in parts:
        wrap.clear()
        for n in p:
            wrap.append(n.__copy__() if hasattr(n, "__copy__") else n)
        try:
            t = H.inl(wrap).strip()
        except H.Unsupported as e:
            ISS.add(ctx.where, "inline: %s in %r" % (e, plain(wrap)[:60]))
            t = H.esc_text(plain(wrap))
        if t:
            if re.match(r"(#|>|-|\+|\||\d+\.\s|:::|\{:|!|==)", t):
                t = "\\" + t
            out.append([t])
    return out


def list_blocks(el, ctx):
    """<ul>/<ol> -> blocks. A block element inside an <li> (a table, a nested list) is emitted after the list, in order."""
    ordered = el.name == "ol"
    lines, extras = [], []
    for k, li in enumerate(el.find_all("li", recursive=False), 1):
        wrap = li.__copy__()
        for blk in [c for c in wrap.children if isinstance(c, Tag) and c.name in ("ul", "ol", "div", "table", "p")]:
            extras.append(blk.extract())
        try:
            t = H.inl(wrap).strip()
        except H.Unsupported as e:
            ISS.add(ctx.where, "list item inline: %s" % e)
            t = H.esc_text(plain(wrap))
        lines.append(("%d. " % k if ordered else "- ") + t)
    out = [lines] if lines else []
    if extras:
        ISS.add(ctx.where, "block inside a list item moved after the list (%s)" % ", ".join(H.describe(x) for x in extras))
        out.extend(blocks_of_nodes(extras, ctx))
    return out


def callout(box, ctx, as_section=False):
    cls = box.get("class") or []
    kind = "pearl" if "pearl" in cls else "warn" if "trap" in cls else "mnemo" if "mn" in cls else "info"
    kids = [k for k in box.children if not (isinstance(k, NavigableString) and not k.strip())]
    title = None
    if kids and isinstance(kids[0], Tag) and kids[0].name in ("h4", "h3"):
        title = H.inl(kids[0]).strip()
        kids = kids[1:]
    inner = blocks_of_nodes(kids, ctx)
    head = "> [!%s]" % kind
    if title and not as_section:
        head += " **%s**" % title
    body = []
    for i, b in enumerate(inner):
        if i:
            body.append(">")
        body += ["> " + ln if ln else ">" for ln in b]
    if not body:
        return [head]
    if head == "> [!%s]" % kind:                                    # no title: the first block follows on the callout line
        first = body[0][2:] if body[0].startswith("> ") else ""
        if first and not first.startswith(("- ", "1. ", "|", "#")):
            return ["%s %s" % (head, first)] + body[1:]
    return [head] + body


def card(nodes, cls, ctx):
    inner = blocks_of_nodes(nodes, ctx)
    out = ["::: card%s" % ((" " + cls) if cls else "")]
    for i, b in enumerate(inner):
        if i:
            out.append("")
        out += b
    out.append(":::")
    return out


def fs_card(el, ctx):
    extra = [c for c in (el.get("class") or []) if c != "fs"]
    return card([c for c in el.children], "fs" + ("".join(" " + c for c in extra)), ctx)


def flow_md(el, ctx):
    out = ["::: grid flow"]
    first = True
    for c in el.children:
        if not isinstance(c, Tag):
            continue
        cls = c.get("class") or []
        if "ar" in cls:
            continue
        if not first:
            out.append("")
        first = False
        if "fs" in cls:
            out += fs_card(c, ctx)
        elif "fork" in cls:
            out += ["::: grid fork"]
            for k, br in enumerate([b for b in c.children if isinstance(b, Tag)]):
                if k:
                    out.append("")
                inner = []
                for x in br.children:
                    if isinstance(x, Tag) and "lab" in (x.get("class") or []):
                        inner.append(["[%s]{.lab}" % H.inl(x).strip()])
                    elif isinstance(x, Tag) and "fs" in (x.get("class") or []):
                        inner.append(fs_card(x, ctx))
                    elif isinstance(x, Tag) and "ar" in (x.get("class") or []):
                        continue
                    elif isinstance(x, NavigableString) and not x.strip():
                        continue
                    else:
                        inner += blocks_of_nodes([x], ctx)
                out += ["::: card"]
                for i, b in enumerate(inner):
                    if i:
                        out.append("")
                    out += b
                out += [":::"]
            out += [":::"]
        else:
            ISS.add(ctx.where, "flow child %s kept as plain card" % H.describe(c))
            out += card([x for x in c.children], "fs", ctx)
    out.append(":::")
    return out


def wave_md(el, ctx):
    kids = [k for k in el.children if isinstance(k, Tag) and k.name == "div"]
    n = len(kids)
    out = ["::: grid g%d" % (3 if n >= 3 else 2)]
    for i, k in enumerate(kids):
        if i:
            out.append("")
        svg = k.find("svg")
        label = k.find("b")
        cap = plain(label) if label else ""
        rest = []
        for x in k.children:
            if x is svg or (x is label and svg is not None):
                continue
            rest.append(x)
        inner = [figure_md(svg, cap, ctx, ctx.where)] if svg else []
        inner += para(rest, ctx)
        out += ["::: card"]
        for j, b in enumerate(inner):
            if j:
                out.append("")
            out += b
        out += [":::"]
    out.append(":::")
    return out


def glance_md(el, ctx):
    out = ["::: grid glance"]
    for i, g in enumerate([k for k in el.children if isinstance(k, Tag)]):
        if i:
            out.append("")
        kids = [x for x in g.children]
        head = None
        if kids and isinstance(kids[0], Tag) and "k" in (kids[0].get("class") or []):
            head = H.inl(kids[0]).strip()
            kids = kids[1:]
        inner = ([["#### %s" % head]] if head else []) + para(kids, ctx)
        out += ["::: card %s" % " ".join(g.get("class") or ["gl%d" % (i + 1)])]
        for j, b in enumerate(inner):
            if j:
                out.append("")
            out += b
        out += [":::"]
    out.append(":::")
    return out


def g2_md(el, ctx):
    out = ["::: grid g2"]
    for i, k in enumerate([x for x in el.children if isinstance(x, Tag)]):
        if i:
            out.append("")
        out += card([c for c in k.children], "", ctx)
    out.append(":::")
    return out


def table_block(tw, ctx):
    tbl = tw if tw.name == "table" else tw.find("table")
    try:
        return H.table_md(tbl, tw.name == "table", H.Ctx())
    except H.Unsupported as e:
        ISS.add(ctx.where, "table not converted: %s" % e)
        return ["::: html", str(tw), ":::"]


def blocks_of_nodes(nodes, ctx):
    """A run of sibling nodes -> list of blocks (each a list of lines)."""
    out, run = [], []

    def flush():
        if run:
            out.extend(para(list(run), ctx))
            run.clear()

    for n in nodes:
        if isinstance(n, Comment):
            continue
        if isinstance(n, NavigableString):
            if str(n).strip():
                run.append(n)
            continue
        if n.name in INLINE and not (n.name == "span" and "side" not in (n.get("class") or []) and False):
            run.append(n)
            continue
        flush()
        cls = n.get("class") or []
        if n.name == "p":
            ps = para(list(n.children), ctx)
            if "small" in cls and ps:
                ps[-1].append("{: .small}")
            out.extend(ps)
        elif n.name in ("ul", "ol"):
            out.extend(list_blocks(n, ctx))
        elif n.name in ("h3", "h4", "h5"):
            out.append(["#### " + H.inl(n).strip()])
        elif n.name == "table":
            out.append(table_block(n, ctx))
        elif n.name == "svg":
            out.append(figure_md(n, "", ctx, ctx.where))
        elif n.name == "div":
            if "tw" in cls:
                out.append(table_block(n, ctx))
            elif "g2" in cls:
                out.append(g2_md(n, ctx))
            elif "glance" in cls:
                out.append(glance_md(n, ctx))
            elif "box" in cls:
                out.append(callout(n, ctx))
            elif "flow" in cls or "circ" in cls:
                out.append(flow_md(n, ctx))
            elif "flowtitle" in cls:
                out.append(["#### " + H.inl(n).strip()])
            elif "svgbox" in cls:
                svg = n.find("svg")
                cap = (svg.get("aria-label") or "") if svg else ""
                out.append(figure_md(svg, cap, ctx, ctx.where))
                out.extend(blocks_of_nodes([c for c in n.children if c is not svg], ctx))       # legend / note under the diagram
            elif "wave2" in cls or "wave3" in cls:
                out.append(wave_md(n, ctx))
            elif "fs" in cls:
                out.append(fs_card(n, ctx))
            elif "pt" in cls:
                out.extend(blocks_of_nodes([c for c in n.children], ctx))
            else:
                ISS.add(ctx.where, "unknown <div class=%s> flattened" % " ".join(cls))
                out.extend(blocks_of_nodes([c for c in n.children], ctx))
        elif n.name in ("br", "hr"):
            continue
        else:
            ISS.add(ctx.where, "unknown element <%s> text kept" % n.name)
            run.append(NavigableString(plain(n)))
    flush()
    return out


def join(blocks):
    out = []
    for b in blocks:
        if out:
            out.append("")
        out += b
    return out


# ------------------------------------------------------------------------------------------------ pages
class Page:
    def __init__(self, slug, tile, tile_no, order, title, h1, subtitle, chips, sections, footer, subtopic=None):
        self.slug, self.tile, self.tile_no, self.order = slug, tile, tile_no, order
        self.title, self.h1, self.subtitle, self.chips = title, h1, subtitle, chips
        self.sections, self.footer = sections, footer
        self.subtopic = subtopic or title

    def topic_md(self):
        fm = [("title", self.title), ("h1", self.h1), ("subtitle", self.subtitle), ("system", self.tile),
              ("subtopic", safe_name(self.subtopic)), ("chips", self.chips), ("footer", self.footer),
              ("kind", "practical"), ("order", self.order)]
        out = ["<!-- hcm-bundle: %s | uid: - | rev: 0 | dialect: %d -->" % (self.slug, DIALECT), "---"]
        out += ["%s: %s" % (k, jstr(v)) for k, v in fm]
        out += ["---", ""]
        ids = set()
        for sec in self.sections:
            sid = sec["id"]
            n = 2
            while sid in ids:
                sid = "%s-%d" % (sec["id"][:44], n)
                n += 1
            ids.add(sid)
            spec = "{#%s%s%s}" % (sid, (' toc="%s"' % sec["toc"].replace('"', "'")) if sec.get("toc") else "", " notoc" if sec.get("notoc") else "")
            out += ["## %s %s" % (sec["title"], spec), ""]
            out += sec["lines"]
            out.append("")
        return "\n".join(out).rstrip("\n") + "\n"

    def items_json(self):
        return json.dumps({"_bundle": self.slug, "uid": None, "rev": 0, "dialect": DIALECT, "cards": [], "mcqs": [], "pearls": []},
                          ensure_ascii=False, indent=1) + "\n"


def safe_name(s):
    s = re.sub(r'[\x00-\x1f/\\:*?"<>|]', "-", s).strip()
    s = re.sub(r"\s+", " ", s)
    return s[:80].rstrip(" -") or "Topic"


def short_toc(n, title):
    t = re.sub(r"\s*[&·—–-].*$", "", title).strip() or title
    w = t.split()
    t = " ".join(w[:2])
    return ("%s %s" % (n, t))[:24].strip()


def section_from_pt(pt, ctx):
    h3 = pt.find("h3")
    n = plain(h3.find("span", class_="n")) if h3 and h3.find("span", class_="n") else ""
    title = plain(h3).replace(n, "", 1).strip() if h3 else "Section"
    kids = [c for c in pt.children if c is not h3]
    lines = join(blocks_of_nodes(kids, ctx))
    return {"id": slugify(title), "title": ("%s · %s" % (n, title)) if n else title, "toc": short_toc(n, title), "lines": lines}


def instrument_page(sec, fkey, tile, tile_no, order, part_label, foot):
    sid = sec["id"]
    ctx = Ctx("%s/%s" % (fkey, sid))
    ih = sec.find(class_="ih")
    h2 = ih.find("h2")
    tag = plain(ih.find(class_="tag")) if ih.find(class_="tag") else ""
    title = plain(h2)
    h1 = H.inl(h2).strip()
    one = ih.find("p", class_="one")
    subtitle = H.inl(one).strip() if one else ""
    chips = [c for c in ([tag] if tag and tag != "★" else ["Summary"]) + [part_label] if c]
    body = sec.find(class_="body")
    sections = []
    pending = []                                                    # blocks not inside a .pt (kept with the previous section)
    for c in body.children:
        if isinstance(c, NavigableString):
            continue
        cls = c.get("class") or []
        if "pt" in cls:
            sections.append(section_from_pt(c, ctx))
        elif "glance" in cls:
            sections.append({"id": "glance", "title": "At a glance", "toc": "Glance", "lines": join([glance_md(c, ctx)])})
        elif "box" in cls and sections and c.find(["h4"]) and c.find("h4").parent is c and (c.get("class") or []) and "trap" in cls:
            h4 = plain(c.find("h4"))
            sections.append({"id": slugify(h4), "title": h4, "toc": h4[:24], "lines": join([callout(c, ctx, as_section=True)])})
        elif "top" in cls:
            continue
        else:
            blks = blocks_of_nodes([c], ctx)
            if sections:
                sections[-1]["lines"] += [""] + join(blks)
            else:
                pending.extend(blks)
    if not sections:                                                # summary / comparison page: one section holds all blocks
        sections.append({"id": "overview", "title": "Overview", "toc": "Overview", "lines": join(pending)})
    elif pending:
        sections[0]["lines"] = join(pending) + [""] + sections[0]["lines"]
    return Page("pr-%s-%s" % (fkey, sid), tile, tile_no, order, title, h1, subtitle, chips, sections, foot, subtopic=title)


def intro_page(el, fkey, idx, tile, tile_no, order, foot):
    tail, title = INTROS[(fkey, idx)]
    ctx = Ctx("%s/%s" % (fkey, tail))
    kids = [c for c in el]
    h4 = el.find("h4")
    sec_title = plain(h4) if h4 else None
    nodes = []
    for c in kids:
        if isinstance(c, Tag) and "box" in (c.get("class") or []):
            inner = [k for k in c.children if not (isinstance(k, Tag) and k.name == "h4")]
            nodes += inner
        else:
            nodes.append(c)
    lines = join(blocks_of_nodes(nodes, ctx))
    return Page("pr-%s-%s" % (fkey, tail), tile, tile_no, order, title, H.esc_text(title), "Part introduction", ["Overview", tile],
                [{"id": "key-points", "title": sec_title or ("Comparison" if lines and lines[0].startswith("|") else "Key points"), "toc": "Key points", "lines": lines}], foot, subtopic=title)


def toolkit_pages(soup, fkey, foot, order0):
    """Hero + the 'what's new' box -> 'approach' page; `#rapid` block -> 'rapid revision' page."""
    wrap = soup.find(class_="wrap")
    hero = wrap.find(class_="hero")
    name = TOOLKIT_NAMES[fkey]
    ctx = Ctx("%s/approach" % fkey)
    secs = []
    sub = hero.find("p", class_="sub")
    intro = []
    if sub:
        intro.extend(para(list(sub.children), ctx))
    seven = hero.find(class_="seven")
    if seven:
        items = []
        for d in seven.find_all("div", recursive=False):
            n = plain(d.find("span", class_="n")) if d.find("span", class_="n") else ""
            items.append("- " + H.esc_text(plain(d).replace(n, "", 1).strip()))
        secs.append({"id": "frame", "title": "The 7-point frame", "toc": "7-point frame", "lines": ["::: steps"] + items + [":::"]})
    for b in hero.find_all(class_="box", recursive=False):
        h4 = b.find("h4")
        t = plain(h4) if h4 else "Notes"
        inner = [k for k in b.children if k is not h4]
        secs.append({"id": slugify(t), "title": t, "toc": t[:24], "lines": join(blocks_of_nodes(inner, ctx))})
    # the "what's new" box sits right after the hero
    nxt = hero.find_next_sibling()
    while nxt is not None and not (isinstance(nxt, Tag) and (nxt.name == "nav" or "part" in (nxt.get("class") or []) or nxt.name == "section")):
        if isinstance(nxt, Tag) and "box" in (nxt.get("class") or []):
            h4 = nxt.find("h4")
            t = plain(h4) if h4 else "Notes"
            inner = [k for k in nxt.children if k is not h4]
            secs.append({"id": slugify(t), "title": t, "toc": t[:24], "lines": join(blocks_of_nodes(inner, ctx))})
        nxt = nxt.find_next_sibling()
    if intro and secs:
        secs[0]["lines"] = join(intro) + [""] + secs[0]["lines"]
    approach = Page("pr-%s-approach" % fkey, TOOLKIT[0], TOOLKIT[1], TOOLKIT[1] * 100 + order0, "%s: how to approach the table station" % name,
                    H.esc_text("%s: how to approach the table station" % name), "The same 7-point frame for every instrument, the opening line, and what is new since 2023.",
                    ["Viva toolkit", name], secs, foot, subtopic="%s approach" % name)
    # rapid revision
    rp = wrap.find(id="rapid")
    ctx = Ctx("%s/rapid" % fkey)
    rsecs, nodes = [], []
    for sib in rp.find_next_siblings():
        if isinstance(sib, Tag) and "foot" in (sib.get("class") or []):
            continue
        nodes.append(sib)
    first = True
    for n in nodes:
        if isinstance(n, Tag) and ("tw" in (n.get("class") or [])) and first:
            rsecs.append({"id": "numbers", "title": "Numbers to quote", "toc": "Numbers", "lines": table_block(n, ctx)})
            first = False
        elif isinstance(n, Tag) and "box" in (n.get("class") or []):
            h4 = n.find("h4")
            t = plain(h4) if h4 else "Notes"
            if n.find("ul", class_="src"):
                inner = [k for k in n.children if k is not h4]
                rsecs.append({"id": "sources", "title": t, "toc": "Sources", "lines": join(blocks_of_nodes(inner, ctx))})
            else:
                inner = [k for k in n.children if k is not h4]
                rsecs.append({"id": slugify(t), "title": t, "toc": t[:24], "lines": join(blocks_of_nodes(inner, ctx))})
        else:
            blk = blocks_of_nodes([n], ctx)
            if blk:
                if rsecs:
                    rsecs[-1]["lines"] += [""] + join(blk)
                else:
                    ISS.add(ctx.where, "rapid: leading content dropped?")
    rapid = Page("pr-%s-rapid" % fkey, TOOLKIT[0], TOOLKIT[1], TOOLKIT[1] * 100 + order0 + 1, "%s: rapid revision" % name,
                 H.esc_text("%s: rapid revision" % name), "One row per instrument: the numbers to quote and the landmark evidence.",
                 ["Viva toolkit", name], rsecs, foot, subtopic="%s rapid revision" % name)
    return [approach, rapid]


def convert_file(path, fkey, order_base):
    soup = normalise(BeautifulSoup(open(path, encoding="utf-8").read(), "html.parser"))
    wrap = soup.find(class_="wrap")
    foot_el = wrap.find("p", class_="foot")
    foot = H.inl(foot_el).strip() if foot_el else "Educational summary for revision; confirm doses and protocols locally."
    tiles = FILES[fkey][1]
    pages, part_idx, count, gap = [], -1, 0, []

    def close_gap():
        nonlocal gap, count
        if gap and part_idx >= 0:
            if (fkey, part_idx) in INTROS:
                wrapper = BeautifulSoup("<div class='box'></div>", "html.parser").div
                for g in gap:
                    wrapper.append(g.__copy__())
                pages.append(intro_page(wrapper, fkey, part_idx, tiles[part_idx][0], tiles[part_idx][1], tiles[part_idx][1] * 100, foot))
            else:
                ISS.add("%s/part%d" % (fkey, part_idx), "part intro content not converted: %s" % plain(gap[0])[:60])
        gap = []

    for el in wrap.children:
        if not isinstance(el, Tag):
            continue
        cls = el.get("class") or []
        if "part" in cls and el.get("id") != "rapid" and (set(cls) & {"ca", "cs", "cd", "co"}):
            close_gap()
            part_idx += 1
            count = 0
        elif el.name == "section" and "inst" in cls and part_idx >= 0:
            close_gap()
            count += 1
            pages.append(instrument_page(el, fkey, tiles[part_idx][0], tiles[part_idx][1], tiles[part_idx][1] * 100 + count, tiles[part_idx][0], foot))
        elif part_idx >= 0 and count == 0 and ("box" in cls or "tw" in cls):
            gap.append(el)
        elif el.get("id") == "rapid":
            close_gap()
            break
    close_gap()
    return pages + toolkit_pages(soup, fkey, foot, 1 + 2 * list(FILES).index(fkey))   # toolkit orders 1701..1720, one pair per file


def find_sources(src):
    out = {}
    for fn in sorted(os.listdir(src)):
        for k, (frag, _) in FILES.items():
            if frag in fn and fn.endswith(".html"):
                out[k] = os.path.join(src, fn)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--src", required=True, help="folder with the 5 viva HTML files")
    ap.add_argument("--out", default=os.path.join(ROOT, "migration_work", "practical"), help="where the topic.md / items.json pairs are written")
    ap.add_argument("--ingest", action="store_true", help="ingest the pairs into practical_bundles/ through the real ingester")
    ap.add_argument("--update", action="store_true", help="allow updating bundles whose slug already exists (uid + rev are taken from the store)")
    ap.add_argument("--report", action="store_true", help="print the conversion + parity report only")
    a = ap.parse_args(argv)
    srcs = find_sources(a.src)
    if len(srcs) != len(FILES):
        print("missing source files: %s" % sorted(set(FILES) - set(srcs)))
        return 2
    pages = []
    for k in FILES:
        pages += convert_file(srcs[k], k, 0)
    slugs = [p.slug for p in pages]
    dup = {s for s in slugs if slugs.count(s) > 1}
    if dup:
        print("duplicate slugs: %s" % sorted(dup))
        return 2
    os.makedirs(a.out, exist_ok=True)
    for p in pages:
        with open(os.path.join(a.out, p.slug + ".topic.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(p.topic_md())
        with open(os.path.join(a.out, p.slug + ".items.json"), "w", encoding="utf-8", newline="\n") as f:
            f.write(p.items_json())
    print("converted %d pages -> %s" % (len(pages), os.path.relpath(a.out, ROOT)))
    for where, msg in ISS.items:
        print("  [issue] %s: %s" % (where, msg))
    rc = 1 if ISS.items else 0
    if a.ingest:
        rc = max(rc, ingest_all(pages, a.out, a.update))
    return rc


def ingest_all(pages, out, update):
    from acumen_core.note_bundle import ingest, project
    from acumen_core.note_bundle.store import Store
    from acumen_core import config
    store = Store(config.PRACTICAL_BUNDLES_DIR, kind="practical")
    targets = project.real_targets()
    bad = 0
    for p in pages:
        topic, items = p.topic_md(), p.items_json()
        old = store.find_by_slug(p.slug)
        if old:
            if not update:
                print("  [skip] %s already in the store (use --update)" % p.slug)
                continue
            b = store.load(old)
            if b["meta"]["rev"] > 0:          # edited or elaborated since the conversion: topic.md is now the source of truth
                print("  [keep] %s is at rev %s (edited in the store); not overwritten" % (p.slug, b["meta"]["rev"]))
                continue
            topic = topic.replace("uid: - | rev: 0", "uid: %s | rev: %s" % (old, b["meta"]["rev"]), 1)
            d = json.loads(items)
            d.update({"uid": old, "rev": b["meta"]["rev"]})
            items = json.dumps(d, ensure_ascii=False, indent=1) + "\n"
        o = ingest.ingest_texts(p.slug, topic, items, store, targets)
        if o.action == "reject":
            bad += 1
            print("  [REJECT] %s: %s" % (p.slug, "; ".join(o.report.codes() if o.report else [o.message])))
            for i in (o.report.errors if o.report else [])[:4]:
                print("      %s %s" % (i.code, i.msg[:160]))
        else:
            print("  [%s] %s -> %s rev %s" % (o.action, p.slug, o.uid, o.rev))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
