#!/usr/bin/env python3
"""DEV-ONLY, stdlib only: convert one legacy plain-Markdown theory note (the 3 md-only notes and the 8
extension-less notes, many of them Perplexity exports) into HCM-Markdown (`topic.md`, dialect 1).

    from md_to_hcm import to_topic
    topic_md, stats = to_topic(md, slug, title, system, subtopic, date_added, uid=None)

What it does (and records in `stats`, nothing is dropped silently):
  * removes export debris: the logo <img>, hidden `<span display:none>` citation lists, the centred "⁂"
    divider, horizontal rules
  * the first heading (`#` or `##`, first non-blank line) becomes the page title (h1); an immediately
    following `###` line becomes the subtitle; text before the first `##` becomes an "Overview" section
  * `##` -> section (stable slug ids), `###`/`####` kept, deeper levels folded into `####`
  * pipe tables are normalised to the header width (ragged rows are padded / the overflow merged)
  * nested list items are flattened (the dialect has no nested lists): children get a "↳ " prefix
  * `> quote` -> `> [!info]` callout
  * fenced blocks (ASCII flow charts) -> a raw `::: html` <pre> block (migrate mode only; Phase 4 may turn
    them into `::: algo`)
  * Perplexity footnotes `[^1_3]` + `[^1_3]: url` -> numbered `[^N]` citations and one `::: refs` list
"""
import html as _html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)

from acumen_core.note_bundle import parse as _parse   # noqa: E402

_DEBRIS = [
    re.compile(r"^\s*<img\b[^>]*/?>\s*$", re.I),
    re.compile(r"^\s*<span\b[^>]*display\s*:\s*none[^>]*>.*</span>\s*$", re.I),
    re.compile(r"^\s*<div\s+align=\"center\">\s*⁂\s*</div>\s*$", re.I),
]
_HR = re.compile(r"^\s{0,3}([-*_])(\s*\1){2,}\s*$")
_REFDEF = re.compile(r"^\[\^([\w]+)\]:\s*(.*)$")
_CITE = re.compile(r"\[\^([\w]+)\]")
_HEAD = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
_BULLET = re.compile(r"^(\s*)([-*+])\s+(.*)$")
_NUMBER = re.compile(r"^(\s*)(\d+)[.)]\s+(.*)$")
_TABLE_SEP = re.compile(r"^\s*\|?\s*:?-{1,}:?\s*(\|\s*:?-{1,}:?\s*)*\|?\s*$")


def slugify(s, n=44):
    s = re.sub(r"[^a-z0-9]+", "-", _parse.norm_text(s).lower()).strip("-")
    return s[:n].strip("-")


def split_row(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    cells, cur, i = [], "", 0
    while i < len(s):
        if s[i] == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            cur += "\\|"
            i += 2
            continue
        if s[i] == "|":
            cells.append(cur.strip())
            cur = ""
        else:
            cur += s[i]
        i += 1
    cells.append(cur.strip())
    return cells


def esc_cell(c):
    # a trailing {...} would be read as a cell-attribute suffix
    return re.sub(r"\{([^{}]*)\}\s*$", r"\\{\1\\}", c)


def table_block(rows, stats):
    head = split_row(rows[0])
    width = len(head)
    out = ["| " + " | ".join(esc_cell(c) for c in head) + " |", "| " + " | ".join(["---"] * width) + " |"]
    for r in rows[2:]:
        cells = split_row(r)
        if len(cells) > width:
            cells = cells[:width - 1] + [" \\| ".join(cells[width - 1:])]
            stats["table_rows_merged"] = stats.get("table_rows_merged", 0) + 1
        elif len(cells) < width:
            cells += [""] * (width - len(cells))
            stats["table_rows_padded"] = stats.get("table_rows_padded", 0) + 1
        out.append("| " + " | ".join(esc_cell(c) for c in cells) + " |")
    return out


def to_topic(md, slug, title, system, subtopic, date_added=None, uid=None):
    stats = {"debris": 0, "hr": 0, "fences": 0, "nested_items": 0, "quotes": 0, "cites": 0, "cites_dropped": 0,
             "refs": 0, "preamble_section": False}
    lines = md.replace("\r\n", "\n").split("\n")
    # ---- strip debris, harvest footnote definitions
    refs, kept, in_fence = {}, [], False
    for ln in lines:
        if ln.lstrip().startswith("```"):
            in_fence = not in_fence
            kept.append(ln)
            continue
        if in_fence:
            kept.append(ln)
            continue
        if any(p.match(ln) for p in _DEBRIS):
            stats["debris"] += 1
            continue
        if _HR.match(ln) and not _TABLE_SEP.match(ln):
            stats["hr"] += 1
            kept.append("")
            continue
        m = _REFDEF.match(ln)
        if m:
            refs[m.group(1)] = m.group(2).strip()
            continue
        kept.append(ln)
    lines = kept
    # ---- title and subtitle
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    h1 = title
    subtitle = ""
    if i < len(lines):
        m = _HEAD.match(lines[i])
        if m and len(m.group(1)) <= 2:
            h1 = m.group(2)
            i += 1
            j = i
            while j < len(lines) and not lines[j].strip():
                j += 1
            m2 = _HEAD.match(lines[j]) if j < len(lines) else None
            if m2 and len(m2.group(1)) == 3 and not any(_HEAD.match(lines[k]) for k in ()):
                subtitle = m2.group(2)
                i = j + 1
    body = lines[i:]
    # ---- cite numbering (order of first appearance in the body)
    order = []
    for ln in body:
        for m in _CITE.finditer(ln):
            if m.group(1) in refs and m.group(1) not in order:
                order.append(m.group(1))
    num = {k: n for n, k in enumerate(order, 1)}

    def cite_sub(text):
        def one(m):
            k = m.group(1)
            stats["cites"] += 1
            if k in num:
                return "[^%d]" % num[k]
            stats["cites_dropped"] += 1
            return ""
        t = _CITE.sub(one, text)
        return re.sub(r"[ \t]{2,}", " ", t)

    # ---- blocks
    sections = []              # [title, id, [lines]]
    cur = None
    used = set()

    def new_section(t):
        base = slugify(t, 40) or "section"
        if not re.match(r"[a-z]", base):
            base = "s-" + base
        base = base[:44]
        sid, k = base, 2
        while sid in used:
            sid = "%s-%d" % (base, k)
            k += 1
        used.add(sid)
        s = [t, sid, []]
        sections.append(s)
        return s

    def emit(block_lines):
        nonlocal cur
        if cur is None:
            cur = new_section("Overview")
            stats["preamble_section"] = True
        cur[2].extend(block_lines)
        cur[2].append("")

    i, n = 0, len(body)
    while i < n:
        ln = body[i]
        if not ln.strip():
            i += 1
            continue
        if ln.lstrip().startswith("```"):
            j = i + 1
            buf = []
            while j < n and not body[j].lstrip().startswith("```"):
                buf.append(body[j].rstrip())
                j += 1
            i = j + 1
            while buf and not buf[-1].strip():
                buf.pop()
            text = _html.escape("\n".join(buf), quote=False)
            if any(x.lstrip().startswith(":::") or x.startswith("{: ") for x in text.split("\n")):
                text = text.replace(":::", "&#58;::")
                text = re.sub(r"(?m)^\{: ", "&#123;: ", text)
            stats["fences"] += 1
            emit(["::: html",
                  '<pre style="white-space:pre;overflow-x:auto;font:12px/1.45 ui-monospace,Menlo,Consolas,monospace;'
                  'background:var(--card);border:1px solid var(--line,#8884);border-radius:8px;padding:12px">' + text + "</pre>",
                  ":::"])
            continue
        m = _HEAD.match(ln)
        if m:
            lvl, text = len(m.group(1)), cite_sub(m.group(2)).strip()
            i += 1
            if lvl <= 2:
                cur = new_section(text)
            else:
                emit(["%s %s" % ("###" if lvl == 3 else "####", text)])
            continue
        if ln.lstrip().startswith("|") and i + 1 < n and _TABLE_SEP.match(body[i + 1]) and "-" in body[i + 1]:
            rows = [ln, body[i + 1]]
            j = i + 2
            while j < n and body[j].lstrip().startswith("|"):
                rows.append(body[j])
                j += 1
            i = j
            emit([cite_sub(x) for x in table_block(rows, stats)])
            continue
        if ln.startswith(">"):
            q = []
            while i < n and body[i].startswith(">"):
                q.append(cite_sub(re.sub(r"^>\s?", "", body[i])).strip())
                i += 1
            q = [x for x in q if x]
            stats["quotes"] += 1
            emit(["> [!info] " + q[0]] + ["> " + x for x in q[1:]])
            continue
        if _BULLET.match(ln) or _NUMBER.match(ln):
            items, kind = [], None
            while i < n:
                lm = _BULLET.match(body[i]) or _NUMBER.match(body[i])
                if lm:
                    ind = len(lm.group(1).replace("\t", "    "))
                    ordered = bool(_NUMBER.match(body[i]) and not _BULLET.match(body[i]))
                    items.append([ind, ordered, lm.group(3).strip()])
                    i += 1
                elif body[i].strip() and body[i].startswith((" ", "\t")) and items:
                    items[-1][2] += " " + body[i].strip()           # wrapped continuation
                    i += 1
                elif not body[i].strip() and i + 1 < n and (_BULLET.match(body[i + 1]) or _NUMBER.match(body[i + 1])) \
                        and body[i + 1].startswith((" ", "\t")):
                    i += 1                                            # blank line inside a nested list
                else:
                    break
            base = min(x[0] for x in items)
            out, count = [], 0
            for ind, ordered, text in items:
                text = cite_sub(text)
                if ind > base:
                    stats["nested_items"] += 1
                    out.append("- ↳ " + text)
                elif ordered:
                    count += 1
                    out.append("%d. %s" % (count, text))
                else:
                    count = 0
                    out.append("- " + text)
            # a mixed ul/ol run must not interleave: the renderer groups by the first marker
            emit(out)
            continue
        buf = []
        while i < n and body[i].strip() and not (body[i].startswith(">") or body[i].lstrip().startswith("```")
                                                  or _HEAD.match(body[i]) or _BULLET.match(body[i]) or _NUMBER.match(body[i])
                                                  or (body[i].lstrip().startswith("|") and i + 1 < n and _TABLE_SEP.match(body[i + 1]))):
            buf.append(body[i].strip())
            i += 1
        if not buf:                                                  # safety: never loop
            buf.append(body[i].strip())
            i += 1
        emit([cite_sub(" ".join(buf))])

    if not sections:
        new_section("Overview")
    if order:
        stats["refs"] = len(order)
        refl = ["::: refs"]
        for k in order:
            url = refs[k].strip()
            m = re.match(r"<?(https?://[^\s>]+)>?\s*(.*)$", url)
            if m:
                u = m.group(1).replace("(", "%28").replace(")", "%29")
                label = (m.group(2).strip() or re.sub(r"^https?://(www\.)?", "", m.group(1)))[:140].replace("[", "(").replace("]", ")")
                refl.append("%d. [%s](%s)" % (num[k], label, u))
            else:
                refl.append("%d. %s" % (num[k], url.replace("[", "(").replace("]", ")")))
        refl.append(":::")
        sections.append(["References", "references", refl + [""]])
        used.add("references")
    # ---- assemble
    fm = {"title": title, "h1": h1, "subtitle": subtitle, "system": system, "subtopic": subtopic, "chips": [],
          "footer": "Converted from a legacy Markdown note. Educational summary, confirm with local protocol."}
    if date_added:
        fm["date_added"] = date_added
    out = [_parse.make_header(slug, uid, 0), "---"]
    out += ["%s: %s" % (k, json.dumps(v, ensure_ascii=False)) for k, v in fm.items()]
    out += ["---", ""]
    for t, sid, body_lines in sections:
        out.append("## %s {#%s}" % (t, sid))
        out.append("")
        while body_lines and not body_lines[-1].strip():
            body_lines.pop()
        out.extend(body_lines)
        out.append("")
    stats["sections"] = len(sections)
    return "\n".join(out).rstrip("\n") + "\n", stats


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--file", required=True)
    ap.add_argument("--slug", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--system", default="General")
    ap.add_argument("--subtopic", default="General")
    a = ap.parse_args()
    md, st = to_topic(open(a.file, encoding="utf-8").read(), a.slug, a.title, a.system, a.subtopic)
    sys.stdout.write(md)
    sys.stderr.write(json.dumps(st) + "\n")
