"""topic.md (+ items.json cards) -> the interactive HTML page the portal shows (stdlib only).

Port of the round-trip proof renderer. Differences from the proof, all deliberate:
  * strict: every author mistake raises RenderError(code, msg, line) instead of producing odd HTML, so
    "validate passes" implies "render works";
  * flashcards come from items.json (`::: flashcards from=items`, cards with page=true);
  * attribute names, link schemes and `::: html` are allow-listed (chat-authored bundles cannot inject
    script or event handlers);
  * output is deterministic (no timestamps, no dict-order dependence).
"""

import html as _html
import os
import re

from . import spec
from . import svg as _svg
from .parse import RenderError, Issue, parse_attrs

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.join(HERE, "template")
_tpl_cache = {}


def _read_tpl(name):
    if name not in _tpl_cache:
        with open(os.path.join(TPL, name), encoding="utf-8") as f:
            _tpl_cache[name] = f.read()
    return _tpl_cache[name]


def e(t):
    return _html.escape(t, quote=False)


def _attrs(spec_text, line):
    iss = []
    a = parse_attrs(spec_text, iss, "topic.md", line)
    if iss:
        raise RenderError(iss[0].code, iss[0].msg, line)
    return a


# ----------------------------------------------------------------------------- inline


def find_close(s, i, open_c, close_c):
    depth = 0
    j = i
    while j < len(s):
        if s[j] == "\\":
            j += 2
            continue
        if s[j] == open_c:
            depth += 1
        elif s[j] == close_c:
            depth -= 1
            if depth == 0:
                return j
        j += 1
    return -1


def _url_ok(url):
    return any(url.startswith(p) for p in spec.URL_SCHEMES)


def inline_html(s, line=0):
    out = []
    stack = []
    i = 0
    n = len(s)
    while i < n:
        ch = s[i]
        if ch == "\\" and i + 1 < n:
            out.append(e(s[i + 1]))
            i += 2
            continue
        if s.startswith("&nbsp;", i):
            out.append("&nbsp;")
            i += 6
            continue
        if ch == "`":
            j = s.find("`", i + 1)
            if j > 0:
                out.append("<code>%s</code>" % e(s[i + 1:j]))
                i = j + 1
                continue
            raise RenderError("E-INLINE", "unclosed ` in %r" % s[:50], line)
        if ch == "[":
            m = re.match(r"\[\^(\d+)\]", s[i:])
            if m:
                out.append('<sup class="cite"><a href="#ref-%s">[%s]</a></sup>' % (m.group(1), m.group(1)))
                i += m.end()
                continue
            j = find_close(s, i, "[", "]")
            if j > 0 and j + 1 < n and s[j + 1] == "(":
                k = s.find(")", j + 2)
                if k < 0:
                    raise RenderError("E-INLINE", "link without closing ) in %r" % s[i:i + 50], line)
                url = s[j + 2:k].replace("%29", ")")
                if not _url_ok(url):
                    raise RenderError("E-URL", "link target %r not allowed (use http(s)://, mailto: or #anchor)" % url[:60], line)
                tgt = ' target="_blank" rel="noopener noreferrer"' if url.startswith("http") else ""
                out.append('<a href="%s"%s>%s</a>' % (_html.escape(url, quote=True), tgt, inline_html(s[i + 1:j], line)))
                i = k + 1
                continue
            if j > 0 and j + 1 < n and s[j + 1] == "{":
                k = s.find("}", j + 2)
                if k < 0:
                    raise RenderError("E-INLINE", "span without closing } in %r" % s[i:i + 50], line)
                spec_ = s[j + 2:k]
                if spec_ == "sub":
                    out.append("<sub>%s</sub>" % inline_html(s[i + 1:j], line))
                else:
                    toks = [x for x in spec_.split(".") if x]
                    if not toks or not spec_.startswith(".") or any(not re.fullmatch(r"[\w-]+", x) for x in toks):
                        raise RenderError("E-INLINE", "span spec {%s} must be {sub} or classes like {.warn.b}" % spec_, line)
                    out.append('<span class="%s">%s</span>' % (" ".join(toks), inline_html(s[i + 1:j], line)))
                i = k + 1
                continue
        if ch == "*":
            j = i
            while j < n and s[j] == "*":
                j += 1
            run = j - i
            prev = s[i - 1] if i > 0 else " "
            nxt = s[j] if j < n else " "
            can_close = not prev.isspace() and bool(stack)
            can_open = not nxt.isspace()
            closing = can_close
            left = run
            while left > 0:
                if closing and stack:
                    kind, idx = stack[-1]
                    if kind == "i" and left >= 1:
                        stack.pop()
                        body = "".join(out[idx + 1:])
                        del out[idx:]
                        out.append("<i>%s</i>" % body)
                        left -= 1
                        continue
                    if kind == "b" and left >= 2:
                        stack.pop()
                        body = "".join(out[idx + 1:])
                        del out[idx:]
                        out.append("<b>%s</b>" % body)
                        left -= 2
                        continue
                    closing = False
                if not can_open and not closing:
                    out.append(e("*" * left))     # lone asterisk next to whitespace: literal
                    left = 0
                    break
                if left >= 2:
                    stack.append(("b", len(out)))
                    out.append("")
                    left -= 2
                else:
                    stack.append(("i", len(out)))
                    out.append("")
                    left -= 1
            i = j
            continue
        out.append(e(ch))
        i += 1
    if stack:
        raise RenderError("E-INLINE", "unbalanced ** or * in %r" % s[:60], line)
    return "".join(out)


# ----------------------------------------------------------------------------- blocks


class El:
    def __init__(self, tag, inner="", classes=None, attrs=None):
        self.tag, self.inner = tag, inner
        self.classes = list(classes or [])
        self.attrs = dict(attrs or {})

    def apply(self, spec_text, line):
        a = _attrs(spec_text, line)
        for c in a["classes"]:
            if c not in self.classes:
                self.classes.append(c)
        if a["id"]:
            self.attrs["id"] = a["id"]
        self.attrs.update(a["attrs"])
        return a

    def html(self):
        at = ""
        if self.classes:
            at += ' class="%s"' % " ".join(c for c in self.classes if c)
        for k, v in self.attrs.items():
            at += ' %s="%s"' % (k, _html.escape(v, quote=True))
        return "<%s%s>%s</%s>" % (self.tag, at, self.inner, self.tag)


def split_cells(line):
    line = line.strip()
    if not (line.startswith("|") and line.endswith("|")):
        raise ValueError("row must start and end with |")
    body = line[1:-1]
    cells, cur, i = [], "", 0
    while i < len(body):
        if body[i] == "\\" and i + 1 < len(body):
            cur += body[i:i + 2]
            i += 2
            continue
        if body[i] == "|":
            cells.append(cur)
            cur = ""
        else:
            cur += body[i]
        i += 1
    cells.append(cur)
    return [c.strip() for c in cells]


_CELL_SPEC = re.compile(r'^(.*?) \{((?:(?:colspan|rowspan)="\d{1,2}"\s*)+)\}$')


def render_table(lines, spec_text, base):
    a = _attrs(spec_text, base)
    bare, noclass, thead = "bare" in a["flags"], "noclass" in a["flags"], "thead" in a["flags"]
    try:
        head = split_cells(lines[0])
        sep = split_cells(lines[1]) if len(lines) > 1 else None
    except ValueError as ex:
        raise RenderError("E-TABLE", str(ex), base)
    if sep is None or len(sep) != len(head) or not all(re.fullmatch(r":?-{3,}:?", c) for c in sep):
        raise RenderError("E-TABLE", "second table line must be a separator row like | --- | --- | with %d cells" % len(head), base + 1)
    ncol = len(head)
    rows = ["<tr>%s</tr>" % "".join("<th>%s</th>" % inline_html(c, base) for c in head)]
    for off, ln in enumerate(lines[2:], 2):
        lno = base + off
        rspec = ""
        mr = re.match(r"^(\|.*\|)\s*\{([^{}]*)\}$", ln)
        if mr:
            ln, rspec = mr.group(1), mr.group(2)
        try:
            cells = split_cells(ln)
        except ValueError as ex:
            raise RenderError("E-TABLE", str(ex), lno)
        if len(cells) == 1 and cells[0].startswith("== "):
            rows.append('<tr class="grp"><td colspan="%d">%s</td></tr>' % (ncol, inline_html(cells[0][3:], lno)))
            continue
        short = "short" in parse_attrs(rspec)["flags"] if rspec else False
        tds, width = [], 0
        for c in cells:
            tag = "td"
            if c.startswith("! "):
                tag, c = "th", c[2:]
            cattr = ""
            mc = _CELL_SPEC.match(c)
            if mc:
                c = mc.group(1)
                cattr = " " + mc.group(2).strip()
                width += int(re.search(r'colspan="(\d+)"', cattr).group(1)) if "colspan=" in cattr else 1
            else:
                width += 1
            tds.append("<%s%s>%s</%s>" % (tag, cattr, inline_html(c, lno), tag))
        if width != ncol and not (short and 0 < width < ncol):
            raise RenderError("E-TABLE", "row is %d columns wide, header has %d (a deliberately narrow row needs the {short} flag)" % (width, ncol), lno)
        tr = El("tr", "".join(tds))
        if rspec:
            tr.apply(rspec, lno)
        rows.append(tr.html())
    inner_rows = ("\n<thead>\n%s\n</thead>\n<tbody>\n%s\n</tbody>\n" % (rows[0], "\n".join(rows[1:]))) if thead \
        else "\n" + "\n".join(rows) + "\n"
    t = El("table", inner_rows, [] if noclass else ["wrap"])
    ta = {"classes": a["classes"], "id": a["id"], "attrs": a["attrs"]}
    for c in ta["classes"]:
        if c not in t.classes:
            t.classes.append(c)
    if ta["id"]:
        t.attrs["id"] = ta["id"]
    t.attrs.update(ta["attrs"])
    tws = t.attrs.pop("tw-style", None)
    html_ = t.html()
    return html_ if bare else '<div class="tw"%s>%s</div>' % ((' style="%s"' % _html.escape(tws, quote=True)) if tws else "", html_)


def find_fence_end(lines, i, base):
    depth = 0
    for j in range(i, len(lines)):
        ln = lines[j]
        if re.match(r"::: \S", ln):
            depth += 1
        elif ln.strip() == ":::":
            depth -= 1
            if depth == 0:
                return j
    raise RenderError("E-DIRECTIVE", "directive opened here is never closed with `:::`: %s" % lines[i][:50], base + i)


def split_fence_head(line, lno):
    m = re.match(r"::: (\S+)\s*(.*?)\s*(?:\{([^{}]*)\})?\s*$", line)
    if not m:
        raise RenderError("E-DIRECTIVE", "cannot read directive line %r" % line[:50], lno)
    return m.group(1), m.group(2), m.group(3) or ""


_BLOCK_START = re.compile(r"(::: \S|#{3,4} |> \[!|\||- |\d+\. |\{: )")


class Ctx:
    """Render context: items cards for flashcards, raw policy."""

    def __init__(self, cards=None, allow_raw=False):
        self.cards = cards or []
        self.allow_raw = allow_raw
        self.figs = []                                   # figure ids seen so far (unique, capped)
        self.guideline = False                           # `::: numbers` is allowed (kind guideline)


def render_blocks(lines, base, ctx):
    out = []
    i = 0
    n = len(lines)

    def ial_after(j):
        if j < n and lines[j].startswith("{: ") and lines[j].endswith("}"):
            return lines[j][3:-1], j + 1
        return "", j

    while i < n:
        ln = lines[i]
        lno = base + i
        if not ln.strip():
            i += 1
            continue
        if re.match(r"::: \S", ln):
            end = find_fence_end(lines, i, base)
            name, args, spec_ = split_fence_head(ln, lno)
            out.append(render_container(name, args, spec_, lines[i + 1:end], lno, ctx))
            i = end + 1
            continue
        if ln.strip() == ":::":
            raise RenderError("E-DIRECTIVE", "stray `:::` with no directive open", lno)
        m = re.match(r"(#{3,4}) (.*)$", ln)
        if m:
            tag = "h%d" % len(m.group(1))
            spec_, j = ial_after(i + 1)
            el = El(tag, inline_html(m.group(2), lno))
            if spec_:
                el.apply(spec_, lno + 1)
            out.append(el.html())
            i = j
            continue
        if ln.startswith("> "):
            m = re.match(r"> \[!(\w+)\] ?(.*)$", ln)
            if not m or m.group(1) not in spec.CALLOUTS:
                raise RenderError("E-DIRECTIVE", "callout must start `> [!pearl|warn|info|mnemo] text`, got %r" % ln[:40], lno)
            j = i + 1
            tail = []
            while j < n and lines[j].startswith("> "):
                tail.append(lines[j][2:])
                j += 1
            spec_, j = ial_after(j)
            inner = inline_html(m.group(2), lno)
            if tail:
                inner += "\n" + render_blocks(tail, lno + 1, ctx)
            el = El("div", inner, ["call", m.group(1)])
            if spec_:
                el.apply(spec_, base + j - 1)
            out.append(el.html())
            i = j
            continue
        if ln.startswith("|"):
            j = i
            while j < n and lines[j].startswith("|"):
                j += 1
            spec_, k = ial_after(j)
            out.append(render_table(lines[i:j], spec_, lno))
            i = k
            continue
        if re.match(r"(- |\d+\. )", ln):
            ordered = bool(re.match(r"\d+\. ", ln))
            items = []
            j = i
            while j < n and re.match(r"(- |\d+\. )", lines[j]):
                items.append("<li>%s</li>" % inline_html(re.sub(r"^(- |\d+\. )", "", lines[j]), base + j))
                j += 1
            spec_, k = ial_after(j)
            el = El("ol" if ordered else "ul", "".join(items))
            if spec_:
                el.apply(spec_, base + j)
            out.append(el.html())
            i = k
            continue
        if ln.startswith("{: "):
            raise RenderError("E-ATTR", "attribute line `{: ...}` must directly follow the block it styles", lno)
        # paragraph (or bare cite markers); a new block start ends it
        j = i
        buf = []
        while j < n and lines[j].strip() and not (j > i and _BLOCK_START.match(lines[j])):
            buf.append(lines[j])
            j += 1
        text = " ".join(buf)
        spec_, k = ial_after(j)
        if re.fullmatch(r"(\[\^\d+\])+", text) and not spec_:
            out.append(inline_html(text, lno))
        else:
            el = El("p", inline_html(text, lno))
            if spec_:
                el.apply(spec_, base + j)
            out.append(el.html())
        i = k
    return "\n".join(out)


def _list_items(inner, name, base):
    rows = []
    for k, x in enumerate(inner):
        if not x.strip():
            continue
        if not x.startswith("- "):
            raise RenderError("E-DIRECTIVE", "inside ::: %s every line must be a `- ` item, got %r" % (name, x[:40]), base + k)
        rows.append((base + k, x[2:]))
    return rows


_FIG_HEAD = re.compile(r'^([a-z][a-z0-9-]{1,30})((?: (?:wide|narrow))?) alt="([^"{}]*)"$')


def figure_parts(args, inner, lno):
    """`::: figure <id> [wide|narrow] alt="..."` + body -> (id, wide, alt, caption_text, svg_text). Raises RenderError."""
    if 'alt="' not in args:
        raise RenderError("E-FIG-ALT", 'write `::: figure <id> [wide] alt="what the figure shows"` (alt is required)', lno)
    m = _FIG_HEAD.match(args.strip())
    if not m:
        raise RenderError("E-FIG", 'figure head must read `::: figure <id> [wide|narrow] alt="..."`: id lowercase letters, digits, hyphens (2-31 chars); alt without quotes or braces', lno)
    fid, flag, alt = m.group(1), m.group(2).strip(), " ".join(m.group(3).split())
    if not 3 <= len(alt) <= 200:
        raise RenderError("E-FIG-ALT", "alt must be 3-200 characters", lno)
    k = next((j for j, x in enumerate(inner) if x.lstrip().startswith("<svg")), None)
    if k is None:
        raise RenderError("E-FIG", "a figure needs an <svg ...> ... </svg> body after its caption", lno)
    caption = " ".join(x.strip() for x in inner[:k] if x.strip())
    return fid, flag == "wide", alt, caption, "\n".join(inner[k:])


def render_container(name, args, spec_, inner, lno, ctx):
    base = lno + 1
    if name == "html":
        if not ctx.allow_raw:
            raise RenderError("E-RAW", "raw `::: html` blocks are not allowed in this bundle", lno)
        return "\n".join(inner)
    if name not in spec.DIRECTIVES or name == "tab":
        raise RenderError("E-DIRECTIVE", "unknown or misplaced directive `::: %s` (known: %s)" % (name, ", ".join(spec.DIRECTIVES)), lno)
    if name == "figure":
        if spec_:
            raise RenderError("E-FIG", "a figure takes no {attributes}", lno)
        fid, wide, alt, caption, svg_text = figure_parts(args, inner, lno)
        if fid in ctx.figs:
            raise RenderError("E-FIG", "duplicate figure id %r" % fid, lno)
        ctx.figs.append(fid)
        if len(ctx.figs) > _svg.MAX_FIGS:
            raise RenderError("E-FIG-SIZE", "more than %d figures in one note" % _svg.MAX_FIGS, lno)
        try:
            clean = _svg.sanitize(svg_text, fid, alt)["svg"]
        except _svg.FigError as ex:
            raise RenderError(ex.code, "figure %s: %s" % (fid, ex.msg), lno)
        cap = "<figcaption>%s</figcaption>" % inline_html(caption, lno) if caption else ""
        return '<figure class="fig%s" id="fig-%s"><div class="figsvg">%s</div>%s</figure>' % (" wide" if wide else "", fid, clean, cap)
    if name in ("grid", "card"):
        cls = [name] + [c for c in args.split() if c]
        for c in cls:
            if not re.fullmatch(r"[\w-]+", c):
                raise RenderError("E-ATTR", "bad class %r" % c, lno)
        el = El("div", "\n" + render_blocks(inner, base, ctx) + "\n", cls)
    elif name == "div":
        cls = args.split()
        for c in cls:
            if not re.fullmatch(r"[\w-]+", c):
                raise RenderError("E-ATTR", "bad class %r" % c, lno)
        el = El("div", inline_html(" ".join(inner), base), cls)
    elif name == "kv":
        el = El("div", "".join("<span>%s</span>" % inline_html(t, b) for b, t in _list_items(inner, name, base)), ["kv"])
    elif name == "dist":
        rows = []
        for b, x in _list_items(inner, name, base):
            mfl = re.match(r"^(.*?)(?: \{([^{}]*)\})?$", x)
            parts = [t.strip() for t in mfl.group(1).split(" | ", 2)]
            if len(parts) != 3 or not re.fullmatch(r"\d{1,3}(\.\d+)?", parts[1]):
                raise RenderError("E-DIRECTIVE", "dist line must be `- label | width-percent | value`", b)
            label, width, value = parts
            fl = (mfl.group(2) or "").split()
            bg = [f[3:] for f in fl if f.startswith("bg=")]
            if bg and not re.fullmatch(r"[\w-]+", bg[0]):
                raise RenderError("E-ATTR", "bad bg=%s" % bg[0], b)
            sty = "width:%s%%%s" % (width, ";background:var(--%s)" % bg[0] if bg else "")
            vt = "b" if "b" in fl else "span"
            rows.append('<div class="r"><span>%s</span><div class="bar"><i style="%s"></i></div><%s>%s</%s></div>'
                        % (inline_html(label, b), sty, vt, inline_html(value, b), vt))
        el = El("div", "\n" + "\n".join(rows) + "\n", ["dist"])
    elif name == "numbers":                  # guideline "Numbers to know": g1.js turns each tile into a jump to its recommendation
        if not ctx.guideline:
            raise RenderError("E-DIRECTIVE", "`::: numbers` is only for guidelines", lno)
        rows = []
        for b, x in _list_items(inner, name, base):
            parts = [t.strip() for t in x.split(" | ")]
            if len(parts) != 3 or not all(parts) or not re.match(spec.REC_META_RE, parts[2]):
                raise RenderError("E-GL-NUM", "numbers line must be `- value | what it is | Rec 12`", b)
            rows.append('<a href="#%s"><b>%s</b><span>%s</span><em>%s</em></a>'
                        % (rec_id(parts[2]), inline_html(parts[0], b), inline_html(parts[1], b), e(parts[2])))
        if not 1 <= len(rows) <= spec.NUMBERS_MAX:
            raise RenderError("E-GL-NUM", "`::: numbers` holds 1 to %d lines, got %d" % (spec.NUMBERS_MAX, len(rows)), lno)
        el = El("div", "\n" + "\n".join(rows) + "\n", ["figs"])
    elif name == "steps":
        items = "\n".join('<div class="s">%s</div>' % inline_html(t, b) for b, t in _list_items(inner, name, base))
        el = El("div", "\n" + items + "\n", ["steps"])
    elif name == "algo":
        rows = []
        for b, x in _list_items(inner, name, base):
            if " => " not in x:
                raise RenderError("E-DIRECTIVE", "algo line must be `- condition => action`", b)
            a, c = x.split(" => ", 1)
            rows.append('<div class="row"><div class="a">%s</div><div class="arr">→</div><div class="b">%s</div></div>'
                        % (inline_html(a, b), inline_html(c, b)))
        el = El("div", "\n" + "\n".join(rows) + "\n", ["algo"])
    elif name == "formula":
        el = El("div", inline_html("\n".join(inner), base), ["formula"])
    elif name == "trial":
        parts = []
        for k, x in enumerate(inner):
            if not x.strip():
                continue
            if ": " not in x:
                raise RenderError("E-DIRECTIVE", "trial line must be `class: text` or `tag class: text`", base + k)
            key, v = x.split(": ", 1)
            if key.startswith("tag "):
                cl = key[4:]
                if not re.fullmatch(r"[\w -]+", cl):
                    raise RenderError("E-ATTR", "bad tag class %r" % cl, base + k)
                parts.append('<span class="tag %s">%s</span>' % (cl, inline_html(v, base + k)))
            else:
                if not re.fullmatch(r"[\w-]+", key):
                    raise RenderError("E-DIRECTIVE", "trial line must be `class: text`, got key %r" % key[:30], base + k)
                parts.append('<div class="%s">%s</div>' % (key, inline_html(v, base + k)))
        el = El("div", "".join(parts), ["trial"])
    elif name == "ask":                      # collapsible question: the question is the head, the body is the answer
        if not args.strip():
            raise RenderError("E-DIRECTIVE", "write `::: ask <question>` followed by the answer", lno)
        if not any(x.strip() for x in inner):
            raise RenderError("E-DIRECTIVE", "`::: ask` has no answer", lno)
        el = El("details", '<summary>%s</summary><div class="a">%s</div>' % (inline_html(args.strip(), lno), render_blocks(inner, base, ctx)), ["fc", "ask"])
    elif name == "refs":
        rows = [(base + k, re.sub(r"^\d+\. ", "", x)) for k, x in enumerate(inner) if x.strip()]
        items = "\n".join('<li id="ref-%d">%s</li>' % (k, inline_html(t, b)) for k, (b, t) in enumerate(rows, 1))
        el = El("ol", "\n" + items + "\n", ["refs"], {"id": "refList"})
    elif name == "flashcards":
        if args.strip() != "from=items":
            raise RenderError("E-DIRECTIVE", "write `::: flashcards from=items`", lno)
        cards = ['<details class="fc"><summary>%s</summary><div class="a">%s</div></details>'
                 % (inline_html(" ".join(str(c.get("front", "")).split()), lno), inline_html(" ".join(str(c.get("back", "")).split()), lno))
                 for c in ctx.cards if isinstance(c, dict) and c.get("page")]
        bar = ('<div class="fcbar">\n  <button class="btn" onclick="toggleAll(true)">Show all answers</button>\n'
               '  <button class="btn" onclick="toggleAll(false)">Hide all</button>\n'
               '  <button class="btn" onclick="shuffleCards()">Shuffle</button>\n</div>')
        grid = El("div", "\n" + "\n".join(cards) + "\n", ["grid", "g2"], {"id": "fcgrid"})
        return bar + "\n" + grid.html()
    elif name == "tabs":
        if not re.fullmatch(r"[\w-]+", args or ""):
            raise RenderError("E-DIRECTIVE", "write `::: tabs <group-id>`", lno)
        tabs, panels = [], []
        j = 0
        while j < len(inner):
            if re.match(r"::: tab ", inner[j]):
                end = find_fence_end(inner, j, base)
                m = re.match(r'::: tab (\S+) (on )?"([^"]*)"\s*(?:\{([^{}]*)\})?$', inner[j])
                if not m or not re.fullmatch(r"[\w-]+", m.group(1)):
                    raise RenderError("E-DIRECTIVE", '`::: tab` must read `::: tab key "Label"` (optionally `on`)', base + j)
                key, on, label, pspec = m.group(1), bool(m.group(2)), m.group(3), m.group(4)
                tabs.append('<button%s data-tab="%s">%s</button>' % (' class="on"' if on else "", key, e(label)))
                p = El("div", render_blocks(inner[j + 1:end], base + j + 1, ctx), ["panel"] + (["on"] if on else []),
                       {"data-panel": "%s:%s" % (args, key)})
                if pspec:
                    p.apply(pspec, base + j)
                panels.append(p.html())
                j = end + 1
            elif inner[j].strip():
                raise RenderError("E-DIRECTIVE", "only `::: tab` blocks may appear inside `::: tabs`", base + j)
            else:
                j += 1
        if not tabs:
            raise RenderError("E-DIRECTIVE", "`::: tabs` has no `::: tab` inside", lno)
        t = El("div", "\n  " + "\n  ".join(tabs) + "\n", ["tabs"], {"data-tabs": args})
        return t.html() + "\n" + "\n".join(panels)
    if spec_:
        el.apply(spec_, lno)
    return el.html()


# ----------------------------------------------------------------------------- document


def rec_id(meta):
    """"Rec 13" -> "rec-13": the id g1.js gives the recommendation card with that `meta:` line."""
    return re.sub(r"[^a-z0-9]+", "-", meta.strip().lower())


def toc_label(title, line=0):
    t = re.sub(r"<[^>]+>", "", inline_html(title, line))
    return t.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")


def render_page(topic, items=None, allow_raw=False, with_template=True):
    """Full HTML document for a parsed Topic (+ optional parsed Items). Raises RenderError.

    with_template=False skips reading the CSS/JS template files (used by the validator's trial render, so the
    single-file chat validator needs no template folder). Serving always uses the default True."""
    fm = topic.fm
    ctx = Ctx(items.cards if items is not None else [], allow_raw)
    toc, sec_html = [], []
    ctx.guideline = fm.get("kind") == "guideline"
    tv = "g1" if ctx.guideline else fm.get("template") or ("p1" if fm.get("kind") == "practical" else spec.DEFAULT_TEMPLATE)
    numbered = tv not in ("p1", "g1")                    # p1 (practical): the author types the number in the title ("1 · Working principle")
    for k, s in enumerate(topic.sections, 1):
        label = s.attrs["attrs"].get("toc") or toc_label(s.title, s.line)
        if "notoc" not in s.attrs["flags"]:
            toc.append('<a href="#%s">%s%s</a>' % (_html.escape(s.id, quote=True), ("%d " % k) if numbered else "", e(label)))
        num = '<span class="num">%d</span> ' % k if numbered else ""
        sec_html.append('<section id="%s">\n<h2>%s%s</h2>\n%s\n</section>'
                        % (_html.escape(s.id, quote=True), num, inline_html(s.title, s.line), render_blocks(s.lines, s.line + 1, ctx)))
    if with_template:
        css = _read_tpl("topic.css" if tv == "v2" else "topic.%s.css" % tv)
        if tv in ("p1", "g1"):
            css = _read_tpl("topic.css") + "\n" + css
        scripts = "\n".join("<script>\n%s</script>" % _read_tpl("script%d.js" % i) for i in (1, 2, 3))
        if tv == "g1":
            scripts += "\n<script>\n%s</script>" % _read_tpl("g1.js")
    else:
        css, scripts = "", ""
    chips = "".join("<span>%s</span>" % inline_html(c, 0) for c in fm.get("chips", []))
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="UTF-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>%s</title>\n<style>\n%s</style>\n</head>\n<body>\n'
            '<header class="hero">\n  <button class="hc-theme-toggle" type="button" aria-label="Toggle light or dark colours">Dark</button>\n'
            '  <h1>%s</h1>\n  <p>%s</p>\n  <div class="chips">%s</div>\n</header>\n'
            '<nav class="toc"><div class="inner">\n  %s\n</div></nav>\n<main%s>\n\n%s\n\n</main>\n<footer>%s</footer>\n\n%s\n</body>\n</html>\n'
            % (e(fm["title"]), css, inline_html(fm["h1"]), inline_html(fm["subtitle"]), chips, "".join(toc),
               ' data-ex="%s"' % _html.escape(fm["search_hint"], quote=True) if ctx.guideline and fm.get("search_hint") else "",
               "\n\n".join(sec_html), inline_html(fm["footer"]), scripts))
