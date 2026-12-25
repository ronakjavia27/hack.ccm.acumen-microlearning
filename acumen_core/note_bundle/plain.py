"""topic.md -> plain markdown (stdlib only): the text every non-visual consumer reads.

This is what the portal puts in a note's `md` field (word/heading counts, print route, search, the
flashcard/pearl/MCQ engines and the linker excerpt), i.e. the replacement for the generated
`Name.md` sidecar. It is derived on the fly, never stored, so it cannot drift from topic.md.

Shape follows acumen_core/html_to_md.py: `# title`, subtitle, `## section`, `###` sub-headings,
lists, GFM tables, `**Q:** / **A:**` pairs for the in-page flashcards, citations as `[N]`.
"""

import html as _html
import re

from .parse import parse_attrs, _split_row

_CITE = re.compile(r"\[\^(\d+)\]")
_SPAN = re.compile(r"\[([^\]]*)\]\{[^{}]*\}")
_FENCE = re.compile(r"^::: (\S+)\s*(.*?)\s*(?:\{[^{}]*\})?\s*$")


def _inl(s):
    s = _CITE.sub(r"[\1]", s)
    s = _SPAN.sub(r"\1", s)
    return s.replace("&nbsp;", " ")


def _tab_label(line):
    m = re.match(r'::: tab \S+ (?:on )?"([^"]*)"', line)
    return m.group(1) if m else ""


_TAGS = re.compile(r"<[^>]*>")


def _plain_raw(s, out, st):
    """Text of a raw `::: html` block (migration-only widgets and ASCII flow charts): tags stripped, script/style
    skipped, a <pre> block emitted as a fenced block so its line breaks survive."""
    low = s.lower()
    if st["skip"]:
        if "</%s" % st["skip"] in low:
            st["skip"] = None
        return
    for tag in ("script", "style"):
        if "<%s" % tag in low and "</%s" % tag not in low:
            st["skip"] = tag
            return
    if "<pre" in low and "</pre" not in low:
        st["pre"] = True
        out.append("```")
    if st["pre"]:
        t = _html.unescape(_TAGS.sub("", s))
        if t.strip():
            out.append(t.rstrip())
        if "</pre" in low:
            st["pre"] = False
            out.append("```")
        return
    if "<pre" in low:                                       # whole block on one line
        out += ["```", _html.unescape(_TAGS.sub("", s)).strip(), "```"]
        return
    t = _html.unescape(_TAGS.sub(" ", s))
    t = re.sub(r"\s+", " ", t).strip()
    if t and not low.startswith(("<script", "<style")):
        out.append(t)


def _plain_lines(lines):
    out = []
    stack = []
    raw = {"skip": None, "pre": False}
    in_svg = False
    for ln in lines:
        s = ln.rstrip()
        if not s.strip():
            out.append("")
            continue
        if s.strip() == ":::":
            in_svg = False
            if stack:
                stack.pop()
            continue
        if stack and stack[-1] == "figure" and (in_svg or s.lstrip().startswith("<svg")):
            in_svg = True
            continue
        m = _FENCE.match(s)
        if m and s.startswith("::: "):
            name = m.group(1)
            stack.append(name)
            if name == "ask" and m.group(2):
                out += ["", "**%s**" % _inl(m.group(2)), ""]
            if name == "tab":
                lab = _tab_label(s)
                if lab:
                    out += ["", "**%s**" % lab, ""]
            continue
        top = stack[-1] if stack else ""
        if top == "flashcards":
            continue
        if top == "html":
            _plain_raw(s, out, raw)
            continue
        if re.match(r"^\{: .*\}$", s):
            continue
        if s.startswith("#### "):                 # sidecar format folds h3 and h4 into ###
            out.append("### " + _inl(s[5:]))
            continue
        if s.startswith("|"):
            row = re.sub(r"\s*\{[^{}]*\}\s*$", "", s) if s.endswith("}") else s
            cells = [c.strip() for c in _split_row(row)]
            if len(cells) == 1 and cells[0].startswith("== "):
                out.append("| **%s** |" % _inl(cells[0][3:]))
                continue
            cells = [re.sub(r"^! ", "", re.sub(r' \{(?:(?:colspan|rowspan)="\d+"\s*)+\}$', "", c)) for c in cells]
            out.append("| " + " | ".join(_inl(c) for c in cells) + " |")
            continue
        m = re.match(r"^> \[!(\w+)\]\s*(.*)$", s)
        if m:
            out.append(_inl(m.group(2)))
            continue
        if s.startswith("> "):
            out.append(_inl(s[2:]))
            continue
        if top == "algo" and " => " in s:
            a, b = s[2:].split(" => ", 1)
            out.append("- %s → %s" % (_inl(a), _inl(b)))
            continue
        if top in ("dist", "numbers") and s.startswith("- "):
            parts = [x.strip() for x in re.sub(r"\s*\{[^{}]*\}\s*$", "", s[2:]).split(" | ")]
            out.append("- " + " · ".join(_inl(x) for x in parts if x))
            continue
        if top == "kv" and s.startswith("- "):
            out.append("- " + _inl(s[2:]))
            continue
        if top == "trial":
            m = re.match(r"^(tag )?([\w -]+): (.*)$", s)
            if m:
                out.append(("**[%s]** " % _inl(m.group(3))) if m.group(1) else (_inl(m.group(3)) + "  "))
                continue
        if top == "steps" and s.startswith("- "):
            out.append("- " + _inl(s[2:]))
            continue
        out.append(_inl(s))
    return out


def to_plain(topic, items=None):
    """Plain markdown for a parsed Topic (+ optional parsed Items for the in-page flashcards)."""
    fm = topic.fm
    out = ["# %s" % _inl(fm.get("h1") or fm.get("title") or ""), "", _inl(fm.get("subtitle") or ""), ""]
    for s in topic.sections:
        out += ["## %s" % _inl(s.title), ""]
        body = []
        in_flash = False
        for ln in s.lines:
            if ln.startswith("::: flashcards"):
                in_flash = True
                if items is not None:
                    for c in items.cards:
                        if isinstance(c, dict) and c.get("page"):
                            body += ["**Q:** %s" % _inl(" ".join(str(c.get("front", "")).split())),
                                     "**A:** %s" % _inl(" ".join(str(c.get("back", "")).split())), ""]
            if in_flash:
                if ln.strip() == ":::":
                    in_flash = False
                continue
            body.append(ln)
        out += _plain_lines(body)
        out.append("")
    text = "\n".join(out)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"(?m)^(- .*)\n(?=[^-\s])", r"\1\n\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
    return text


def counts(plain_md):
    """(words, heads) exactly as redefined_ui._note_index computes them."""
    return len(plain_md.split()), len(re.findall(r"^#{2,3}\s", plain_md, re.M))
