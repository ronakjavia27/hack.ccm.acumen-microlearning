"""Parsing for note bundles (stdlib only): text normalisation, headers, frontmatter, sections,
attribute grammar, plain-text extraction for evidence checks, items.json.

Nothing here raises for author mistakes: problems are collected as `Issue`s with a 1-based line so a
chat user (or the console) can fix them. Programmer errors still raise normally.
"""

import json
import re
import unicodedata

from . import spec

# ----------------------------------------------------------------------------- issues


class Issue:
    __slots__ = ("code", "msg", "file", "line", "sev")

    def __init__(self, code, msg, file="", line=0, sev=None):
        self.code, self.msg, self.file, self.line = code, msg, file, line
        self.sev = sev                      # None = the code's own severity; "W" = downgraded (migration mode)

    @property
    def severity(self):
        return self.sev or spec.CODES[self.code][0]

    def __repr__(self):
        return "%s %s%s: %s" % (self.code, self.file, (":%d" % self.line) if self.line else "", self.msg)

    def as_dict(self):
        return {"code": self.code, "severity": self.severity, "file": self.file, "line": self.line, "msg": self.msg}


class RenderError(Exception):
    """Raised by the renderer in strict mode; validate.py converts it to an Issue."""

    def __init__(self, code, msg, line=0):
        super().__init__("%s: %s (line %s)" % (code, msg, line))
        self.code, self.msg, self.line = code, msg, line


# ----------------------------------------------------------------------------- normalisation


def normalize(text):
    """Strip BOM, CRLF/CR -> LF, drop NULs. Returns (text, changed_flags)."""
    flags = []
    if text.startswith("\ufeff"):
        text = text[1:]
        flags.append("bom")
    if "\r" in text:
        text = text.replace("\r\n", "\n").replace("\r", "\n")
        flags.append("crlf")
    if "\x00" in text:
        text = text.replace("\x00", "")
        flags.append("nul")
    return text, flags


# ----------------------------------------------------------------------------- headers

_HDR_RE = re.compile(r"^<!--\s*%s:\s*(?P<slug>[^|]+?)\s*\|\s*uid:\s*(?P<uid>\S+)\s*\|\s*rev:\s*(?P<rev>\d+)\s*\|\s*dialect:\s*(?P<dialect>\d+)\s*-->\s*$" % spec.HEADER_TAG)


def make_header(slug, uid=None, rev=0, dialect=spec.DIALECT):
    return "<!-- %s: %s | uid: %s | rev: %d | dialect: %d -->" % (spec.HEADER_TAG, slug, uid or "-", rev, dialect)


def parse_header(line):
    """-> dict(slug, uid|None, rev, dialect) or None."""
    m = _HDR_RE.match(line.strip())
    if not m:
        return None
    return {"slug": m.group("slug"), "uid": None if m.group("uid") == "-" else m.group("uid"),
            "rev": int(m.group("rev")), "dialect": int(m.group("dialect"))}


# ----------------------------------------------------------------------------- attribute grammar

_ATTR_TOK = re.compile(r'\s*(\.[\w-]+|#[\w-]+|[\w:-]+="[^"]*"|[\w-]+)')


def parse_attrs(s, issues=None, file="topic.md", line=0, strict=True):
    """'.a .b #id key="v" flag' -> dict(classes, id, attrs, flags). Unparseable residue and attribute
    names outside spec.ATTR_ALLOW are reported (E-ATTR) when `issues` is given."""
    out = {"classes": [], "id": None, "attrs": {}, "flags": []}
    pos = 0
    s = s or ""
    while pos < len(s):
        m = _ATTR_TOK.match(s, pos)
        if not m:
            if s[pos:].strip():
                if issues is not None:
                    issues.append(Issue("E-ATTR", "cannot parse attribute text near %r" % s[pos:pos + 30], file, line))
            break
        t = m.group(1)
        pos = m.end()
        if t.startswith("."):
            out["classes"].append(t[1:])
        elif t.startswith("#"):
            out["id"] = t[1:]
        elif "=" in t:
            k, v = t.split("=", 1)
            v = _unescape(v[1:-1])
            if strict and k not in spec.ATTR_ALLOW:
                if issues is not None:
                    issues.append(Issue("E-ATTR", "attribute %r is not allowed (allowed: %s)" % (k, ", ".join(spec.ATTR_ALLOW)), file, line))
            elif k in ("style", "tw-style") and not _safe_style(v):
                if issues is not None:
                    issues.append(Issue("E-ATTR", "unsafe %s value %r" % (k, v[:60]), file, line))
            else:
                out["attrs"][k] = v
        else:
            out["flags"].append(t)
    return out


def _unescape(v):
    return v.replace("&quot;", '"').replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")


_STYLE_OK = re.compile(r"^(?:\s*[a-z-]+\s*:\s*[#%\w .,/+\-]*\s*;?)*$", re.I)


def _safe_style(v):
    """Only plain `prop: value;` declarations; no url(), expression(), @import, braces, quotes, backslashes."""
    return bool(_STYLE_OK.match(v)) and "url(" not in v.lower() and "expression" not in v.lower() and len(v) <= 200


# ----------------------------------------------------------------------------- topic.md


class Section:
    __slots__ = ("id", "title", "attrs", "lines", "line")

    def __init__(self, id, title, attrs, lines, line):
        self.id, self.title, self.attrs, self.lines, self.line = id, title, attrs, lines, line


class Topic:
    def __init__(self):
        self.header = None
        self.fm = {}
        self.sections = []
        self.text = ""
        self.body_line0 = 0         # 1-based file line of the first line after the closing --- fence
        self.issues = []
        self.flags = []

    def section(self, sid):
        for s in self.sections:
            if s.id == sid:
                return s
        return None


_FM_LINE = re.compile(r"^([a-z_][a-z0-9_]*):\s*(.+)$")
_SEC_RE = re.compile(r"^(?P<title>.*?)\s+\{(?P<spec>[^{}]*)\}\s*$")


def parse_topic(text, file="topic.md"):
    t = Topic()
    text, t.flags = normalize(text)
    t.text = text
    lines = text.split("\n")
    iss = t.issues
    if len(text.encode("utf-8")) > spec.MAX_TOPIC_BYTES:
        iss.append(Issue("E-SIZE", "topic.md is %d KB, limit %d KB" % (len(text.encode("utf-8")) // 1024, spec.MAX_TOPIC_BYTES // 1024), file, 0))
    if not lines or parse_header(lines[0]) is None:
        iss.append(Issue("E-HDR", "line 1 must be `%s`" % make_header("your-slug"), file, 1))
        return t
    t.header = parse_header(lines[0])
    if t.header["dialect"] != spec.DIALECT:
        iss.append(Issue("E-DIALECT", "dialect %d not supported (this ingester reads %d)" % (t.header["dialect"], spec.DIALECT), file, 1))
    i = 1
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i >= len(lines) or lines[i].rstrip() != "---":
        iss.append(Issue("E-FM", "frontmatter must start with a `---` line right after the header", file, i + 1))
        return t
    j = i + 1
    while j < len(lines) and lines[j].rstrip() != "---":
        ln = lines[j]
        if ln.strip():
            m = _FM_LINE.match(ln)
            if not m:
                iss.append(Issue("E-FM", "expected `key: <JSON value>`, got %r" % ln[:60], file, j + 1))
            else:
                k = m.group(1)
                if k not in spec.FRONTMATTER_KEYS:
                    iss.append(Issue("E-FM", "unknown frontmatter key %r" % k, file, j + 1))
                elif k in t.fm:
                    iss.append(Issue("E-FM", "duplicate frontmatter key %r" % k, file, j + 1))
                else:
                    try:
                        t.fm[k] = json.loads(m.group(2))
                    except ValueError as ex:
                        iss.append(Issue("E-FM", "value of %r is not valid JSON (%s); strings need double quotes" % (k, ex), file, j + 1))
        j += 1
    if j >= len(lines):
        iss.append(Issue("E-FM", "frontmatter is not closed by a `---` line", file, i + 1))
        return t
    _check_frontmatter(t, file, i + 1)
    t.body_line0 = j + 2
    body = lines[j + 1:]
    # sections
    cur = None
    base = j + 2
    pre = []
    for k, ln in enumerate(body):
        if ln.startswith("## "):
            if cur is not None:
                t.sections.append(cur)
            head = ln[3:]
            m = _SEC_RE.match(head)
            if not m:
                iss.append(Issue("E-SECTION-ID", "section heading needs an id: `## Title {#some-id}`", file, base + k))
                cur = Section("", head, parse_attrs(""), [], base + k)
                continue
            a = parse_attrs(m.group("spec"), iss, file, base + k)
            sid = a["id"] or ""
            if not re.match(spec.SECTION_ID_RE, sid):
                iss.append(Issue("E-SECTION-ID", "section id %r is not valid (lowercase letters, digits, hyphen; starts with a letter)" % sid, file, base + k))
            cur = Section(sid, m.group("title").strip(), a, [], base + k)
        elif cur is None:
            pre.append((base + k, ln))
        else:
            cur.lines.append(ln)
    if cur is not None:
        t.sections.append(cur)
    for ln_no, ln in pre:
        if ln.strip():
            iss.append(Issue("E-SECTION-ID", "text before the first `## ` section", file, ln_no))
            break
    seen = {}
    for s in t.sections:
        if s.id and s.id in seen:
            iss.append(Issue("E-SECTION-DUP", "section id %r used twice (lines %d and %d)" % (s.id, seen[s.id], s.line), file, s.line))
        seen.setdefault(s.id, s.line)
    return t


def _check_frontmatter(t, file, line):
    fm, iss = t.fm, t.issues
    for k in spec.FRONTMATTER_REQUIRED:
        if k not in fm:
            iss.append(Issue("E-FM", "missing frontmatter key %r" % k, file, line))
    for k in ("title", "h1", "subtitle", "system", "subtopic", "footer", "template", "date_added"):
        if k in fm and not isinstance(fm[k], str):
            iss.append(Issue("E-FM", "%r must be a JSON string" % k, file, line))
    if "chips" in fm and not (isinstance(fm["chips"], list) and all(isinstance(c, str) for c in fm["chips"])):
        iss.append(Issue("E-FM", "'chips' must be a JSON list of strings", file, line))
    if isinstance(fm.get("template"), str) and fm["template"] not in spec.TEMPLATES:
        iss.append(Issue("E-FM", "template must be one of %s" % ", ".join(spec.TEMPLATES), file, line))
    kind = fm.get("kind")
    if "kind" in fm and kind not in spec.KINDS:
        iss.append(Issue("E-KIND", "kind must be %s (or leave it out for a theory note), got %r" % (" / ".join(repr(k) for k in spec.KINDS), kind), file, line))
    for k in spec.GUIDELINE_KEYS:
        if k in fm and kind != "guideline":
            iss.append(Issue("E-FM", "%r is only for guidelines (kind: \"guideline\")" % k, file, line))
        elif k in fm and k != "year" and not (isinstance(fm[k], str) and fm[k].strip() == fm[k] and fm[k]):
            iss.append(Issue("E-FM", "%r must be a non-empty JSON string" % k, file, line))
    if kind == "guideline":
        for k in spec.GUIDELINE_REQUIRED:
            if k not in fm:
                iss.append(Issue("E-GL-SOURCE", "a guideline needs %r in the frontmatter" % k, file, line))
        y = fm.get("year")
        if "year" in fm and not (isinstance(y, int) and not isinstance(y, bool) and 1980 <= y <= 2100):
            iss.append(Issue("E-GL-SOURCE", "`year` must be a number such as 2026, got %r" % (y,), file, line))
        sf = fm.get("source_file")
        if isinstance(sf, str) and not re.match(r"^[^/\\]{1,240}\.(pdf|json|docx?|html?)$", sf, re.I):
            iss.append(Issue("E-GL-SOURCE", "source_file must be a plain file name with its extension (\"name.pdf\"), got %r" % sf, file, line))
    if isinstance(fm.get("template"), str) and (fm["template"] == "g1") != (kind == "guideline"):
        iss.append(Issue("E-FM", "template g1 belongs to guidelines only (leave `template` out)", file, line))
    order = fm.get("order")
    if kind == "practical":
        if not (isinstance(order, int) and not isinstance(order, bool) and 0 <= order <= spec.ORDER_MAX):
            iss.append(Issue("E-ORDER", "a practical note needs `order` as an integer 0-%d, got %r" % (spec.ORDER_MAX, order), file, line))
    elif "order" in fm:
        iss.append(Issue("E-ORDER", "`order` is only for practical notes (kind: \"practical\")", file, line))


# ----------------------------------------------------------------------------- plain text (evidence, numbers, words)

_CITE = re.compile(r"\[\^\d+\]")
_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
_SPAN = re.compile(r"\[([^\]]*)\]\{[^{}]*\}")
_QUOTES = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u2013": "-", "\u2014": "-", "\u2212": "-", "\u00a0": " "})


def inline_plain(s):
    """Inline markdown -> the text a reader sees (citations removed)."""
    s = _CITE.sub("", s)
    s = _SPAN.sub(r"\1", s)
    s = _LINK.sub(r"\1", s)
    s = s.replace("&nbsp;", " ")
    s = re.sub(r"\\(.)", r"\1", s)
    return s.replace("**", "").replace("*", "").replace("`", "")


def norm_text(s):
    """Normalisation shared by evidence and number checks: NFKC, quote/dash fold, whitespace collapse."""
    s = unicodedata.normalize("NFKC", s).translate(_QUOTES)
    return re.sub(r"\s+", " ", s).strip()


_IAL = re.compile(r"^\{: .*\}$")


def text_units(lines):
    """One plain-text unit per paragraph / list item / callout / heading / table cell / table row, from a
    section's body lines. Evidence must be a substring of ONE unit. Flashcard directives are skipped
    (their text lives in items.json and is not evidence for itself)."""
    units = []
    para = []
    stack = []                      # open directive names
    in_svg = False                  # inside the opaque SVG body of a `::: figure`

    def flush():
        if para:
            units.append(inline_plain(" ".join(para)))
            para.clear()

    for ln in lines:
        s = ln.rstrip()
        if not s.strip():
            flush()
            continue
        m = re.match(r"^::: (\S+)", s)
        if m:
            flush()
            stack.append(m.group(1))
            if m.group(1) == "ask":
                q = re.match(r"^::: ask\s+(.*?)\s*(?:\{[^{}]*\})?\s*$", s)
                if q:
                    units.append(inline_plain(q.group(1)))
            if m.group(1) == "figure":
                am = re.search(r'\balt="([^"]*)"', s)
                if am:
                    units.append(inline_plain(am.group(1)))
            continue
        if s.strip() == ":::":
            flush()
            in_svg = False
            if stack:
                stack.pop()
            continue
        if stack and stack[-1] == "figure" and (in_svg or s.lstrip().startswith("<svg")):
            in_svg = True
            continue
        if "flashcards" in stack or _IAL.match(s) or "html" in stack:
            continue
        if s.startswith("|"):
            flush()
            cells = [c.strip() for c in _split_row(s)]
            if all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                continue
            row = re.sub(r"\s*\{[^{}]*\}\s*$", "", s) if s.endswith("}") else s
            cells = [re.sub(r"^(! |== )", "", c.strip()) for c in _split_row(row)]
            units.extend(inline_plain(c) for c in cells)
            units.append(inline_plain(" | ".join(cells)))
            continue
        m = re.match(r"^> \[!\w+\]\s*(.*)$", s)
        if m:
            flush()
            units.append(inline_plain(m.group(1)))
            continue
        if s.startswith("> "):
            flush()
            units.append(inline_plain(s[2:]))
            continue
        if stack and stack[-1] == "trial":
            m = re.match(r"^([\w -]+): (.*)$", s)
            if m:
                flush()
                units.append(inline_plain(m.group(2)))
                continue
        m = re.match(r"^(?:#{3,4} |- |\d+\. )(.*)$", s)
        if m:
            flush()
            body = m.group(1)
            top = stack[-1] if stack else ""
            if top == "algo" and " => " in body:
                parts = body.split(" => ", 1)
                units.extend(inline_plain(x) for x in parts)
                units.append(inline_plain(" ".join(parts)))
            elif top in ("dist", "numbers"):
                parts = [x.strip() for x in re.sub(r"\s*\{[^{}]*\}\s*$", "", body).split(" | ")]
                units.extend(inline_plain(x) for x in parts)
                units.append(inline_plain(" ".join(parts)))
            else:
                units.append(inline_plain(body))
            continue
        para.append(s.strip())
    flush()
    return [u for u in (norm_text(x) for x in units) if u]


def _split_row(line):
    line = line.strip()
    if not (line.startswith("|") and line.endswith("|")):
        return [line]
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
    return cells


_NUM = re.compile(r"\d+(?:[.,]\d+)*")


def numbers_in(text):
    """Numeric tokens worth checking: >=2 chars or containing '.', thousands commas removed."""
    out = set()
    for m in _NUM.finditer(norm_text(text)):
        tok = m.group(0).rstrip(".,")
        tok = tok.replace(",", "") if re.fullmatch(r"\d{1,3}(?:,\d{3})+", tok) else tok.replace(",", ".")
        if len(tok) >= 2 or "." in tok:
            out.add(tok)
    return out


def topic_numbers(topic):
    """Every numeric token visible anywhere in the topic (frontmatter included)."""
    out = set()
    for k in ("title", "h1", "subtitle", "footer"):
        out |= numbers_in(inline_plain(str(topic.fm.get(k, ""))))
    for c in topic.fm.get("chips", []) or []:
        out |= numbers_in(inline_plain(str(c)))
    for s in topic.sections:
        out |= numbers_in(inline_plain(s.title))
        for u in text_units(s.lines):
            out |= numbers_in(u)
    return out


# ----------------------------------------------------------------------------- items.json


class Items:
    def __init__(self):
        self.header = None
        self.cards, self.mcqs, self.pearls = [], [], []
        self.issues = []
        self.flags = []
        self.raw = None


ITEM_ROOT_KEYS = ("_bundle", "uid", "rev", "dialect", "cards", "mcqs", "pearls")


def parse_items(text, file="items.json"):
    it = Items()
    text, it.flags = normalize(text)
    iss = it.issues
    if len(text.encode("utf-8")) > spec.MAX_ITEMS_BYTES:
        iss.append(Issue("E-SIZE", "items.json is %d KB, limit %d KB" % (len(text.encode("utf-8")) // 1024, spec.MAX_ITEMS_BYTES // 1024), file, 0))
    try:
        data = json.loads(text)
    except ValueError as ex:
        iss.append(Issue("E-JSON", str(ex), file, getattr(ex, "lineno", 0)))
        return it
    if not isinstance(data, dict):
        iss.append(Issue("E-JSON", "top level must be a JSON object", file, 1))
        return it
    it.raw = data
    keys = list(data.keys())
    if keys[:4] != ["_bundle", "uid", "rev", "dialect"]:
        iss.append(Issue("E-HDR", "the first four keys must be _bundle, uid, rev, dialect (in that order); got %s" % keys[:4], file, 1))
        return it
    uid = data["uid"]
    if not (uid is None or isinstance(uid, str)) or not isinstance(data["rev"], int) or isinstance(data["rev"], bool) \
            or not isinstance(data["dialect"], int) or not isinstance(data["_bundle"], str):
        iss.append(Issue("E-HDR", "_bundle must be a string, uid null or string, rev and dialect integers", file, 1))
        return it
    it.header = {"slug": data["_bundle"], "uid": uid or None, "rev": data["rev"], "dialect": data["dialect"]}
    if it.header["dialect"] != spec.DIALECT:
        iss.append(Issue("E-DIALECT", "dialect %d not supported" % it.header["dialect"], file, 1))
    for k in keys[4:]:
        if k not in ("cards", "mcqs", "pearls"):
            iss.append(Issue("E-JSON", "unknown top-level key %r" % k, file, 1))
    for kind in ("cards", "mcqs", "pearls"):
        v = data.get(kind, [])
        if not isinstance(v, list):
            iss.append(Issue("E-JSON", "%r must be a list" % kind, file, 1))
            continue
        setattr(it, kind, v)
    return it
