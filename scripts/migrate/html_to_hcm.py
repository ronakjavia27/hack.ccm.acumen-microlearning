"""html_to_hcm.py - DEV-ONLY (needs beautifulsoup4): interactive HTML topic -> note-bundle topic.md + page cards.

    python scripts/migrate/html_to_hcm.py --file Name.html --slug name-slug --system Cardiology --subtopic "Arrhythmias"

Library use:  to_bundle(html_text, slug, system, subtopic, date_added) -> (topic_md, page_cards, stats)

This is the proven round-trip converter (see docs/NOTE_BUNDLE_SPEC.md) moved to the dialect-1 grammar:
frontmatter is one `key: <JSON>` per line, line 1 is the bundle header, and the in-page flashcards are
extracted into card items (`page: true`) while the page keeps `::: flashcards from=items`.
Production code never imports this file; the portal and the ingester are stdlib-only.
"""
import html as _html
import json
import os
import re
import sys

from bs4 import BeautifulSoup, Comment, NavigableString, Tag

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from acumen_core.note_bundle import parse as _parse            # noqa: E402
from acumen_core.note_bundle import render as _render          # noqa: E402

TPL = _render.TPL


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


class Unsupported(Exception):
    pass


# ----------------------------------------------------------------------------- attributes

def fmt_attrs(parts):
    return " ".join(parts)


def parse_attrs(s):
    """'.a .b #id key="v" flag' -> dict(classes=[], id=None, attrs={}, flags=[])"""
    out = {"classes": [], "id": None, "attrs": {}, "flags": []}
    for m in re.finditer(r'(\.[\w-]+|#[\w-]+|[\w:-]+="[^"]*"|[\w-]+)', s):
        t = m.group(1)
        if t.startswith("."):
            out["classes"].append(t[1:])
        elif t.startswith("#"):
            out["id"] = t[1:]
        elif "=" in t:
            k, v = t.split("=", 1)
            out["attrs"][k] = _html.unescape(v[1:-1])
        else:
            out["flags"].append(t)
    return out


def extras(el, expected_classes=(), expected_attrs=()):
    """Everything on `el` that the renderer will not regenerate -> list of attr tokens."""
    toks = []
    for c in el.get("class", []):
        if c not in expected_classes:
            toks.append("." + c)
    for k, v in el.attrs.items():
        if k == "class" or k in expected_attrs:
            continue
        if k == "id":
            toks.append("#" + v)
        else:
            toks.append('%s="%s"' % (k, _html.escape(v, quote=True)))
    return toks


# ----------------------------------------------------------------------------- HTML -> MD (inline)

_SPECIAL = re.compile(r"([\\*`\[\]{}])")


def esc_text(t):
    t = re.sub(r"\s+", " ", t.replace("\xa0", "\u0001"))
    t = _SPECIAL.sub(r"\\\1", t)
    return t.replace("\u0001", "&nbsp;")


def inl(node):
    out = []
    for ch in node.children:
        if isinstance(ch, Comment):
            continue
        if isinstance(ch, NavigableString):
            out.append(esc_text(str(ch)))
            continue
        n = ch.name
        cls = ch.get("class", [])
        if n in ("b", "strong") and not ch.attrs:
            t = inl(ch)
            out.append("**%s**" % t if t.strip() else t)
        elif n in ("i", "em") and not ch.attrs:
            t = inl(ch)
            out.append("*%s*" % t if t.strip() else t)
        elif n == "code" and not ch.attrs:
            out.append("`%s`" % ch.get_text())
        elif n == "sup" and cls == ["cite"]:
            a = ch.find("a")
            m = re.fullmatch(r"#ref-(\d+)", (a.get("href") if a else "") or "")
            if not (a and m and a.get_text() == "[%s]" % m.group(1) and len(ch.contents) == 1):
                raise Unsupported("odd cite")
            out.append("[^%s]" % m.group(1))
        elif n == "a":
            href = ch.get("href", "")
            attrs = {k: v for k, v in ch.attrs.items() if k != "href"}
            if href.startswith("http"):
                if attrs != {"target": "_blank", "rel": ["noopener", "noreferrer"]}:
                    raise Unsupported("link attrs %r" % attrs)
            elif attrs:
                raise Unsupported("link attrs %r" % attrs)
            out.append("[%s](%s)" % (inl(ch), href.replace(")", "%29")))
        elif n == "sub" and not ch.attrs:
            out.append("[%s]{sub}" % inl(ch))
        elif n == "span" and cls and set(ch.attrs) == {"class"}:
            out.append("[%s]{%s}" % (inl(ch), "".join("." + c for c in cls)))
        else:
            raise Unsupported("inline <%s%s>" % (n, "." + ".".join(cls) if cls else ""))
    return "".join(out)


def inl_line(node):
    t = inl(node).strip()
    # protect block-start characters
    if re.match(r"(#|>|-|\+|\||\d+\.\s|:::|\{:|!|==)", t):
        t = "\\" + t
    return t


def has_block_child(el):
    return any(isinstance(c, Tag) and c.name in ("p", "ul", "ol", "div", "table", "h3", "h4", "details")
               for c in el.children)


# ----------------------------------------------------------------------------- HTML -> MD (blocks)

class Ctx:
    def __init__(self):
        self.fallbacks = []   # (what, reason)
        self.native = 0       # blocks written natively
        self.kinds = {}       # native block kinds counter
        self.cards = []       # in-page flashcards extracted from the page

    def count(self, kind):
        self.native += 1
        self.kinds[kind] = self.kinds.get(kind, 0) + 1


def describe(el):
    return "<%s%s>" % (el.name, "." + ".".join(el.get("class", [])) if el.get("class") else "")


def raw_block(el):
    return ["::: html", str(el).strip(), ":::"]


def table_md(tbl, bare, ctx):
    direct = [k for k in tbl.children if isinstance(k, Tag)]
    has_thead = any(k.name == "thead" for k in direct)
    if has_thead:
        if [k.name for k in direct] != ["thead", "tbody"] or any(k.attrs for k in direct) or len(direct[0].find_all("tr")) != 1:
            raise Unsupported("thead/tbody shape")
    elif any(k.name != "tr" for k in direct):
        raise Unsupported("table child <%s>" % [k.name for k in direct if k.name != "tr"][0])
    rows = tbl.find_all("tr")
    if not rows:
        raise Unsupported("empty table")
    tcls = tbl.get("class", [])
    if tcls not in (["wrap"], []):
        raise Unsupported("table class %r" % tcls)
    head = rows[0].find_all(["th", "td"], recursive=False)
    if not head or any(c.name != "th" for c in head):
        raise Unsupported("no header row")
    ncol = len(head)
    lines = []

    def cell(c, prefix=""):
        bad = set(c.attrs) - {"colspan", "rowspan"}
        if bad or any(not re.fullmatch(r"\d{1,2}", str(c.attrs[k])) for k in c.attrs):
            raise Unsupported("cell attrs %r" % c.attrs)
        t = inl_line(c) if False else inl(c).strip()
        t = t.replace("|", "\\|")
        if re.match(r"(!|==)", t):
            t = "\\" + t
        if c.attrs:
            t += " {%s}" % " ".join('%s="%s"' % (k, c.attrs[k]) for k in ("colspan", "rowspan") if k in c.attrs)
        return prefix + t

    lines.append("| " + " | ".join(cell(c) for c in head) + " |")
    lines.append("|" + "|".join(" --- " for _ in head) + "|")
    for tr in rows[1:]:
        cells = tr.find_all(["th", "td"], recursive=False)
        rcls = tr.get("class", [])
        if rcls == ["grp"] and len(cells) == 1 and int(cells[0].get("colspan", 1)) == ncol and not tr.attrs.get("style"):
            lines.append("| == " + inl(cells[0]).strip().replace("|", "\\|") + " |")
            continue
        rex = extras(tr)
        width = sum(int(c.get("colspan", 1) or 1) for c in cells)
        if width > ncol or not cells:
            raise Unsupported("ragged row")
        if width < ncol:
            rex = ["short"] + rex          # narrower than the header (rowspan above / short row): kept exactly, flagged
        lines.append("| " + " | ".join(cell(c, "! " if c.name == "th" else "") for c in cells) + " |"
                     + ((" {%s}" % fmt_attrs(rex)) if rex else ""))
    ex = [t for t in extras(tbl, {"wrap"})]
    if bare:
        ex.insert(0, "bare")
    if tcls == []:
        ex.insert(0, "noclass")
    if has_thead:
        ex.insert(0, "thead")
    if ex:
        lines.append("{: %s}" % fmt_attrs(ex))
    return lines


def list_md(el, ctx):
    lines = []
    ordered = el.name == "ol"
    for k, li in enumerate(el.find_all("li", recursive=False), 1):
        if li.attrs:
            raise Unsupported("li attrs")
        if has_block_child(li) or li.find(["ul", "ol"]):
            raise Unsupported("nested list/blocks in li")
        lines.append(("%d. " % k if ordered else "- ") + inl(li).strip())
    ex = extras(el)
    if ex:
        lines.append("{: %s}" % fmt_attrs(ex))
    return lines


def conv_children(parent, ctx, skip=None):
    """Return list of blocks (each a list of lines) for a container's children."""
    blocks = []
    kids = [c for c in parent.children if not isinstance(c, Comment)]
    i = 0
    while i < len(kids):
        c = kids[i]
        if isinstance(c, NavigableString):
            if c.strip():
                raise Unsupported("bare text in container: %r" % str(c).strip()[:40])
            i += 1
            continue
        if skip and skip(c):
            i += 1
            continue
        used = 1
        try:
            if c.name == "div" and "tabs" in c.get("class", []):
                panels = []
                j = i + 1
                while j < len(kids):
                    k = kids[j]
                    if isinstance(k, NavigableString) and not k.strip():
                        j += 1
                        continue
                    if isinstance(k, Tag) and k.name == "div" and "panel" in k.get("class", []):
                        panels.append(k)
                        j += 1
                        continue
                    break
                lines = tabs_md(c, panels, ctx)
                used = j - i
            else:
                lines = conv_block(c, ctx)
        except Unsupported as e:
            ctx.fallbacks.append((describe(c), str(e)))
            lines = raw_block(c)
            if c.get("id") == "fcgrid":
                pv = c.find_previous_sibling()
                if is_fcbar(pv):
                    lines = raw_block(pv) + [""] + lines
            if c.name == "div" and "tabs" in c.get("class", []):
                used = 1
        if (blocks and len(lines) == 1 and re.fullmatch(r"(\[\^\d+\])+", lines[0])
                and len(blocks[-1]) == 1 and re.fullmatch(r"(\[\^\d+\])+", blocks[-1][0])):
            blocks[-1] = [blocks[-1][0] + lines[0]]       # adjacent <sup> markers stay glued together
        else:
            blocks.append(lines)
        i += used
    return blocks


def join_blocks(blocks):
    out = []
    for b in blocks:
        if out:
            out.append("")
        out.extend(b)
    return out


def fence(name, args, el, expected_classes, ctx, inner_blocks, kind=None):
    ex = extras(el, expected_classes)
    head = "::: " + name + ((" " + args) if args else "") + ((" {%s}" % fmt_attrs(ex)) if ex else "")
    ctx.count(kind or name)
    return [head] + join_blocks(inner_blocks) + [":::"]


def tabs_md(tabs, panels, ctx):
    tid = tabs.get("data-tabs")
    if not tid or set(tabs.attrs) - {"class", "data-tabs"}:
        raise Unsupported("tabs attrs")
    btns = tabs.find_all("button", recursive=False)
    if len(btns) != len(panels):
        raise Unsupported("tabs/panels mismatch")
    inner = []
    for b, p in zip(btns, panels):
        key = b.get("data-tab")
        if p.get("data-panel") != "%s:%s" % (tid, key) or set(b.attrs) - {"class", "data-tab"}:
            raise Unsupported("tab key mismatch")
        on = "on" in b.get("class", [])
        if on != ("on" in p.get("class", [])):
            raise Unsupported("tab on mismatch")
        label = inl(b).strip()
        sub = conv_children(p, ctx)
        ex = extras(p, {"panel", "on"}, {"data-panel"})
        head = '::: tab %s %s%s%s' % (key, "on " if on else "", '"%s"' % label.replace('"', "'"), (" {%s}" % fmt_attrs(ex)) if ex else "")
        inner.append([head] + join_blocks(sub) + [":::"])
    ctx.count("tabs")
    return ["::: tabs " + tid] + join_blocks(inner) + [":::"]


FC_BAR_TXT = ("Show all answers", "Hide all", "Shuffle")


def conv_block(c, ctx):
    n, cls = c.name, c.get("class", [])
    scls = set(cls)
    if n == "p":
        t = inl_line(c)
        ex = extras(c)
        ctx.count("p")
        return [t] + (["{: %s}" % fmt_attrs(ex)] if ex else [])
    if n in ("h3", "h4"):
        t = inl(c).strip()
        ex = extras(c)
        ctx.count(n)
        return [("###" if n == "h3" else "####") + " " + t] + (["{: %s}" % fmt_attrs(ex)] if ex else [])
    if n in ("ul", "ol") and "refs" not in cls:
        ctx.count("list")
        return list_md(c, ctx)
    if n == "ol" and "refs" in cls:
        if c.get("id") != "refList" or scls != {"refs"}:
            raise Unsupported("refs attrs")
        items = []
        for k, li in enumerate(c.find_all("li", recursive=False), 1):
            if li.attrs != {"id": "ref-%d" % k}:
                raise Unsupported("ref li attrs")
            items.append("%d. %s" % (k, inl(li).strip()))
        ctx.count("refs")
        return ["::: refs"] + items + [":::"]
    if n == "div" and "tw" in cls:
        kids = [k for k in c.children if isinstance(k, Tag)]
        if scls != {"tw"} or len(kids) != 1 or kids[0].name != "table" or c.attrs.keys() - {"class", "style"}:
            raise Unsupported("tw wrapper")
        ctx.count("table")
        lines = table_md(kids[0], False, ctx)
        if c.get("style"):
            tok = 'tw-style="%s"' % _html.escape(c["style"], quote=True)
            if lines[-1].startswith("{: "):
                lines[-1] = lines[-1][:-1] + " " + tok + "}"
            else:
                lines.append("{: %s}" % tok)
        return lines
    if n == "table":
        ctx.count("table")
        return table_md(c, True, ctx)
    if n == "sup" and cls == ["cite"]:
        mm = re.fullmatch(r"#ref-(\d+)", (c.find("a") or {}).get("href", ""))
        if not mm or len(c.contents) != 1:
            raise Unsupported("odd block cite")
        ctx.count("cite")
        return ["[^%s]" % mm.group(1)]
    if n == "div" and "call" in cls:
        kind = [k for k in cls if k != "call"]
        if len(kind) != 1 or kind[0] not in ("pearl", "warn", "info", "mnemo"):
            raise Unsupported("call kind %r" % kind)
        ex = extras(c, {"call", kind[0]})
        kids = [k for k in c.children if not isinstance(k, Comment)]
        lst = [k for k in kids if isinstance(k, Tag) and k.name in ("ul", "ol")]
        tail = []
        if lst:
            if len(lst) != 1 or kids[-1] is not lst[0] and str(kids[-1]).strip():
                raise Unsupported("callout list not last")
            tail = ["> " + x for x in list_md(lst[0], ctx)]
            head = BeautifulSoup("<div></div>", "html.parser").div
            for k in kids[:-1]:
                head.append(BeautifulSoup(str(k), "html.parser"))
            if has_block_child(head):
                raise Unsupported("callout with blocks")
            first = inl(head).strip()
        else:
            if has_block_child(c):
                raise Unsupported("callout with block children")
            first = inl(c).strip()
        ctx.count("callout")
        return ["> [!%s] %s" % (kind[0], first)] + tail + (["{: %s}" % fmt_attrs(ex)] if ex else [])
    if n == "div" and "grid" in cls:
        if c.get("id") == "fcgrid":
            return flash_md(c, ctx)
        g = [k for k in cls if k in ("g2", "g3")]
        if len(g) != 1:
            raise Unsupported("grid cols")
        return fence("grid", g[0], c, {"grid", g[0]}, ctx, conv_children(c, ctx))
    if n == "div" and "card" in cls:
        col = [k for k in cls if k != "card"]
        if len(col) != 1 or col[0] not in ("teal", "blue", "orange", "purple", "red", "green", "amber"):
            raise Unsupported("card colour %r" % col)
        return fence("card", col[0], c, {"card", col[0]}, ctx, conv_children(c, ctx))
    if n == "div" and "steps" in cls:
        items = []
        for s in c.find_all(recursive=False):
            if s.name != "div" or s.get("class") != ["s"] or s.attrs.keys() - {"class"} or has_block_child(s):
                raise Unsupported("step item")
            items.append("- " + inl(s).strip())
        ctx.count("steps")
        ex = extras(c, {"steps"})
        return ["::: steps" + ((" {%s}" % fmt_attrs(ex)) if ex else "")] + items + [":::"]
    if n == "div" and "algo" in cls:
        items = []
        for r in c.find_all(recursive=False):
            parts = r.find_all(recursive=False)
            if (r.get("class") != ["row"] or [p.get("class") for p in parts] != [["a"], ["arr"], ["b"]]
                    or parts[1].get_text().strip() != "→" or any(p.attrs.keys() - {"class"} for p in parts)):
                raise Unsupported("algo row")
            items.append("- %s => %s" % (inl(parts[0]).strip(), inl(parts[2]).strip()))
        ctx.count("algo")
        return ["::: algo"] + items + [":::"]
    if n == "div" and "formula" in cls:
        if has_block_child(c):
            raise Unsupported("formula blocks")
        ex = extras(c, {"formula"})
        ctx.count("formula")
        return ["::: formula" + ((" {%s}" % fmt_attrs(ex)) if ex else ""), inl(c).strip(), ":::"]
    if n == "div" and "trial" in cls:
        lines = []
        for k in c.find_all(recursive=False):
            kc = k.get("class", [])
            if k.name == "span" and kc and kc[0] == "tag":
                lines.append("tag %s: %s" % (" ".join(kc[1:]), inl(k).strip()))
            elif k.name == "div" and kc in (["t"], ["meta"], ["row"], ["take"]):
                lines.append("%s: %s" % (kc[0], inl(k).strip()))
            else:
                raise Unsupported("trial child")
        ctx.count("trial")
        return ["::: trial"] + lines + [":::"]
    if n == "div" and cls and not has_block_child(c) \
            and "kv" not in cls and "dist" not in cls and set(c.attrs) == {"class"}:
        ctx.count("textdiv")
        return ["::: div %s" % " ".join(cls), inl(c).strip(), ":::"]
    if n == "div" and cls == ["kv"] and set(c.attrs) == {"class"}:
        kids = c.find_all(recursive=False)
        if any(k.name != "span" or k.attrs for k in kids):
            raise Unsupported("kv child")
        ctx.count("kv")
        return ["::: kv"] + ["- " + inl(k).strip() for k in kids] + [":::"]
    if n == "div" and cls == ["dist"] and set(c.attrs) == {"class"}:
        rows = []
        for r in c.find_all(recursive=False):
            kids = r.find_all(recursive=False)
            if (r.get("class") != ["r"] or len(kids) != 3 or kids[0].name != "span" or kids[0].attrs or kids[1].get("class") != ["bar"]
                    or kids[2].name not in ("b", "span") or kids[2].attrs):
                raise Unsupported("dist row")
            i = kids[1].find("i")
            sty = (i.get("style") or "") if i else None
            m = re.fullmatch(r"width:(\d+)%(?:;background:var\(--(\w+)\))?", sty or "")
            if not m or len(kids[1].find_all(True)) != 1 or kids[1].attrs.keys() - {"class"}:
                raise Unsupported("dist bar style %r" % sty)
            flags = []
            if kids[2].name == "b":
                flags.append("b")
            if m.group(2):
                flags.append("bg=" + m.group(2))
            rows.append("- %s | %s | %s%s" % (inl(kids[0]).strip(), m.group(1), inl(kids[2]).strip(), (" {%s}" % " ".join(flags)) if flags else ""))
        ctx.count("dist")
        return ["::: dist"] + rows + [":::"]
    raise Unsupported("no native form for %s" % describe(c))


def flash_md(grid, ctx):
    if set(grid.get("class", [])) != {"grid", "g2"} or set(grid.attrs) - {"class", "id"}:
        raise Unsupported("fcgrid attrs")
    if getattr(ctx, "cards", None):
        raise Unsupported("more than one flashcard grid")
    cards = []
    for d in grid.find_all(recursive=False):
        s_ = d.find("summary", recursive=False)
        a = d.find("div", recursive=False)
        if d.name != "details" or d.get("class") != ["fc"] or not s_ or not a or a.get("class") != ["a"] or len(d.find_all(recursive=False)) != 2:
            raise Unsupported("flashcard shape")
        cards.append({"front": re.sub(r"\s+", " ", inl(s_)).strip(), "back": re.sub(r"\s+", " ", inl(a)).strip()})
    ctx.cards = cards
    ctx.count("flashcards")
    return ["::: flashcards from=items", ":::"]


def is_fcbar(c):
    return isinstance(c, Tag) and c.name == "div" and c.get("class") == ["fcbar"]


# ----------------------------------------------------------------------------- HTML -> MD (document)

def to_bundle(html_text, slug, system, subtopic, date_added=None):
    soup = BeautifulSoup(html_text, "html.parser")
    ctx = Ctx()
    title = soup.title.get_text()
    hero = soup.select_one("header.hero")
    h1 = hero.find("h1")
    sub = hero.find("p")
    chips = [inl(s).strip() for s in hero.select("div.chips > span")]
    foot = soup.find("footer")
    toc = {}
    order = []
    for a in soup.select("nav.toc a"):
        toc[a["href"].lstrip("#")] = a.get_text()
        order.append(a["href"].lstrip("#"))
    secs = soup.select("main > section")
    css_txt = "".join(st.get_text() for st in soup.find_all("style"))
    tver = None
    for ver, fn in (("v2", "topic.css"), ("v1", "topic.v1.css")):
        p = os.path.join(TPL, fn)
        if os.path.exists(p) and re.sub(r"\s+", "", css_txt) == re.sub(r"\s+", "", read(p)):
            tver = ver
            break
    scr_ok = [re.sub(r"\s+", "", s.get_text()) for s in soup.find_all("script")] == [re.sub(r"\s+", "", read(os.path.join(TPL, "script%d.js" % i))) for i in (1, 2, 3)]
    fm = {"title": title, "h1": inl(h1).strip(), "subtitle": inl(sub).strip(), "chips": chips, "footer": inl(foot).strip()}
    if tver is None:
        fm["template"] = "CUSTOM-CSS"
    elif tver != "v2":
        fm["template"] = tver
    fm_full = {"title": fm["title"], "h1": fm["h1"], "subtitle": fm["subtitle"], "system": system, "subtopic": subtopic,
               "chips": fm["chips"], "footer": fm["footer"]}
    if "template" in fm:
        fm_full["template"] = fm["template"]
    if date_added:
        fm_full["date_added"] = date_added
    out = [_parse.make_header(slug), "---"]
    out += ["%s: %s" % (k, json.dumps(v, ensure_ascii=False)) for k, v in fm_full.items()]
    out += ["---", ""]
    issues = []
    if tver is None:
        issues.append("stylesheet matches no known template version")
    if not scr_ok:
        issues.append("scripts differ from template scripts")
    sec_ids = [s.get("id") for s in secs]
    if [i for i in order if i in sec_ids] != [i for i in sec_ids if i in toc]:
        issues.append("TOC order differs from section order")
    for k, sec in enumerate(secs, 1):
        h2 = sec.find("h2", recursive=False)
        num = h2.find("span", class_="num")
        if num.get_text().strip() != str(k):
            issues.append("section %s number %s != %d" % (sec.get("id"), num.get_text(), k))
        num.extract()
        title_md = inl(h2).strip()
        plain = h2.get_text().strip()
        toks = ["#" + sec["id"]]
        if sec.get("id") not in toc:
            toks.append("notoc")
        else:
            lab = toc[sec["id"]]
            lab = re.sub(r"^\d+\s+", "", lab).strip()
            if lab != plain:
                toks.append('toc="%s"' % _html.escape(lab, quote=True))
        if set(sec.attrs) - {"id"} or h2.attrs:
            issues.append("section/h2 extra attrs on %s" % sec.get("id"))
        out.append("## %s {%s}" % (title_md, " ".join(toks)))
        out.append("")
        h2.extract()
        blocks = conv_children(sec, ctx, skip=is_fcbar)
        out.extend(join_blocks(blocks))
        out.append("")
    # structural checks of template-owned markup
    fb = soup.select_one("div.fcbar")
    if fb is not None and tuple(b.get_text().strip() for b in fb.find_all("button")) != FC_BAR_TXT:
        issues.append("fcbar differs from template")
    stats = {"native_blocks": ctx.native, "kinds": ctx.kinds, "fallbacks": ctx.fallbacks, "issues": issues,
             "sections": len(secs), "md_bytes": len("\n".join(out).encode("utf-8"))}
    stats["page_cards"] = len(getattr(ctx, "cards", []) or [])
    cards = [dict(c, page=True) for c in (getattr(ctx, "cards", []) or [])]
    return "\n".join(out) + "\n", cards, stats


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--file", required=True)
    ap.add_argument("--slug", required=True)
    ap.add_argument("--system", required=True)
    ap.add_argument("--subtopic", required=True)
    ap.add_argument("--date-added", default=None)
    ap.add_argument("--out", help="write topic.md here (default: stdout)")
    a = ap.parse_args(argv)
    md, cards, stats = to_bundle(read(a.file), a.slug, a.system, a.subtopic, a.date_added)
    if a.out:
        with open(a.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(md)
    else:
        sys.stdout.write(md)
    sys.stderr.write(json.dumps({k: stats[k] for k in ("native_blocks", "fallbacks", "issues", "sections", "page_cards")}, ensure_ascii=False) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
