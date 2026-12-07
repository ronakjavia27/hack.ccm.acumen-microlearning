"""HTML topic -> markdown (local, deterministic, no LLM).

A theory topic may be authored as one self-contained interactive HTML file
(see .claude/skills/hackccm-html-topic). The portal shows the HTML; every
pipeline step (flashcards, pearls, MCQs, linker, search, word counts) reads a
markdown sidecar with the same stem, written by this module:

    Theory MDs/{System}/{Subtopic}/Name.html   <- what readers see
    Theory MDs/{System}/{Subtopic}/Name.md     <- generated, never edit by hand

Usage:
    python -m acumen_core.html_to_md --file path/to/Name.html [--out Name.md]
    python -m acumen_core.html_to_md --all          # sidecar for every .html in Theory MDs lacking/outdating one

Rules: script/style/nav/buttons dropped; h1-h4 -> #-####; tables -> GFM tables;
<details><summary>Q</summary>A</details> -> "**Q:** ... / **A:** ..."; lists keep
nesting; numbers, doses and units are copied verbatim.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
import unicodedata

from bs4 import BeautifulSoup, NavigableString, Tag

GENERATED_MARK = "<!-- generated from {name}; edit the HTML, not this file -->"

_SKIP = {"script", "style", "noscript", "svg", "nav", "button", "footer", "head", "template", "iframe"}
_SKIP_CLASSES = {"chips", "fcbar", "toc", "btn", "hc-theme-toggle", "hc-skip"}
_HEAD = {"h1": "#", "h2": "##", "h3": "###", "h4": "###", "h5": "####", "h6": "####"}
_INLINE = {"a", "b", "strong", "i", "em", "u", "code", "span", "mark", "sup", "sub", "small", "abbr", "kbd", "br", "font", "s", "del", "cite", "q"}
_WS = re.compile(r"\s+")


def _classes(tag):
    return set(tag.get("class") or [])


def _skipped(tag):
    return tag.name in _SKIP or bool(_classes(tag) & _SKIP_CLASSES) or tag.get("hidden") is not None or tag.get("aria-hidden") == "true"


def _clean(s):
    return _WS.sub(" ", str(s).replace("\xa0", " ")).strip()


def inline_one(ch):
    """Inline markdown for a single child node (text or tag)."""
    if isinstance(ch, NavigableString):
        if type(ch).__name__ in ("Comment", "Doctype", "CData"):
            return ""
        return str(ch).replace("\xa0", " ")
    if not isinstance(ch, Tag) or _skipped(ch):
        return ""
    n = ch.name
    if n == "br":
        return " "
    if n in ("b", "strong"):
        t = _clean(inline(ch))
        return f"**{t}**" if t else ""
    if n in ("i", "em", "cite"):
        t = _clean(inline(ch))
        return f"*{t}*" if t else ""
    if n == "code":
        t = _clean(ch.get_text())
        return f"`{t}`" if t else ""
    if n == "a":
        t = _clean(inline(ch))
        href = ch.get("href") or ""
        return f"[{t}]({href})" if t and href.startswith(("http://", "https://")) else t
    if _classes(ch) & {"num"}:
        return ""                            # section numbers in headings
    if n in _INLINE:
        t = inline(ch)
        if "tag" in _classes(ch) and _clean(t):
            return f" **[{_clean(t)}]** "
        return t
    return " " + inline(ch) + " "            # block element inside inline context


def inline(node):
    """Inline markdown for a node's content (whitespace collapsed by callers)."""
    return "".join(inline_one(ch) for ch in node.children)


def _cell(c):
    t = _clean(inline(c))
    return t.replace("|", "\\|")


def table_md(tbl):
    rows = []
    for tr in tbl.find_all("tr"):
        if tr.find_parent("table") is not tbl:
            continue
        cells = tr.find_all(["th", "td"], recursive=False)
        if not cells:
            continue
        row = []
        for c in cells:
            row.append(_cell(c))
            for _ in range(max(1, int(c.get("colspan", 1) or 1)) - 1):
                row.append("")
        if "grp" in _classes(tr) and len(cells) == 1:
            row = [f"**{row[0]}**"] if row[0] else [""]
        rows.append((row, bool(tr.find("th") and not tr.find("td"))))
    if not rows:
        return []
    width = max(len(r) for r, _ in rows)
    rows = [(r + [""] * (width - len(r)), h) for r, h in rows]
    head_i = next((i for i, (_, h) in enumerate(rows) if h), None)
    if head_i is None:
        header, body = ["" for _ in range(width)], rows
        header = rows[0][0]
        body = rows[1:]
    else:
        header, body = rows[head_i][0], [r for i, r in enumerate(rows) if i != head_i]
    lines = ["| " + " | ".join(header) + " |", "| " + " | ".join("---" for _ in range(width)) + " |"]
    lines += ["| " + " | ".join(r) + " |" for r, _ in body]
    return lines + [""]


def list_md(lst, depth=0):
    lines = []
    ordered = lst.name == "ol"
    pad = "  " * depth
    for i, li in enumerate(lst.find_all("li", recursive=False), 1):
        text_parts, nested = [], []
        for ch in li.children:
            if isinstance(ch, Tag) and ch.name in ("ul", "ol"):
                nested.append(ch)
            elif isinstance(ch, Tag) and _skipped(ch):
                continue
            elif isinstance(ch, Tag):
                text_parts.append(inline_one(ch))
            elif type(ch).__name__ not in ("Comment",):
                text_parts.append(str(ch))
        text = _clean("".join(text_parts))
        lines.append(f"{pad}{i}. {text}" if ordered else f"{pad}- {text}")
        for n in nested:
            lines += list_md(n, depth + 1)
    return lines


def block(node, out):
    """Append markdown lines for `node` (a Tag) to `out`."""
    if _skipped(node):
        return
    n = node.name
    cls = _classes(node)
    if n in _HEAD:
        t = _clean(inline(node))
        if t:
            if n == "h1":                                        # drop a leading emoji on the title
                t = t.lstrip("".join(c for c in set(t[:4]) if unicodedata.category(c)[0] in "SC" or c == "\ufe0f")).lstrip()
            out += [f"{_HEAD[n]} {t}", ""]
        return
    if n == "table":
        out += table_md(node)
        return
    if n in ("ul", "ol"):
        out += list_md(node) + [""]
        return
    if n == "details":
        summ = node.find("summary")
        q = _clean(inline(summ)) if summ else ""
        body = []
        for ch in node.children:
            if isinstance(ch, Tag) and ch.name != "summary":
                block(ch, body)
            elif isinstance(ch, NavigableString) and _clean(ch):
                body.append(_clean(ch))
        a = _clean(" ".join(l for l in body if l.strip()))
        out += [f"**Q:** {q}" if q else "", f"**A:** {a}" if a else "", ""]
        return
    if n == "pre":
        out += ["```", node.get_text().strip("\n"), "```", ""]
        return
    if "formula" in cls:
        t = _clean(node.get_text(" "))
        if t:
            out += [f"`{t}`", ""]
        return
    if "kv" in cls:
        t = " · ".join(x for x in (_clean(inline(s)) for s in node.find_all("span", recursive=False)) if x)
        if t:
            out += [t, ""]
        return
    if "r" in cls and node.name == "div":      # label | bar | value rows
        t = " · ".join(x for x in (_clean(inline(c)) for c in node.find_all(recursive=False) if isinstance(c, Tag) and not _skipped(c)) if x)
        if t:
            out += [f"- {t}"]
        return
    if "lbl" in cls:
        t = _clean(inline(node))
        if t:
            out += [f"**{t}**", ""]
        return
    has_block = any(isinstance(c, Tag) and not _skipped(c) and c.name not in _INLINE for c in node.children)
    if n in ("p", "figcaption", "summary", "caption", "li", "dt", "dd") or not has_block:
        t = _clean(inline(node))
        if t:
            if "t" in cls and n not in ("p",):
                t = f"**{t}**"                # trial / card titles
            out += [t, ""]
        return
    # container: walk children, grouping loose inline runs into paragraphs
    run = []

    def flush():
        t = _clean("".join(run))
        if t:
            out.extend([t, ""])
        run.clear()

    for ch in node.children:
        if isinstance(ch, NavigableString):
            if type(ch).__name__ not in ("Comment", "Doctype", "CData"):
                run.append(str(ch))
        elif isinstance(ch, Tag):
            if _skipped(ch):
                continue
            if ch.name in _INLINE:
                run.append(inline_one(ch))
            else:
                flush()
                block(ch, out)
    flush()


def html_to_md(html, name="topic.html"):
    soup = BeautifulSoup(html, "html.parser")
    out = []
    body = soup.body or soup
    for ch in body.children:
        if isinstance(ch, Tag):
            block(ch, out)
    # title fallback when the page has no h1
    if not any(l.startswith("# ") for l in out):
        t = soup.title.get_text(strip=True) if soup.title else os.path.splitext(name)[0].replace("_", " ")
        out = [f"# {t}", ""] + out
    text = "\n".join(out)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"(?m)^(- .*)\n(?=[^-\s])", r"\1\n\n", text)      # blank line after a loose list
    text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
    return GENERATED_MARK.format(name=name) + "\n\n" + text


def convert_file(src, dest=None):
    """Write the markdown sidecar next to `src` (or at `dest`). Returns the dest path."""
    with open(src, "r", encoding="utf-8", errors="replace") as f:
        html = f.read()
    md = html_to_md(html, os.path.basename(src))
    dest = dest or os.path.splitext(src)[0] + ".md"
    tmp = dest + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(md)
    os.replace(tmp, dest)
    return dest


def main(argv=None):
    from acumen_core import config as cfg
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--file", help="one .html file")
    ap.add_argument("--out", help="output .md path (with --file)")
    ap.add_argument("--all", action="store_true", help="every .html under Theory MDs whose .md sidecar is missing or older")
    a = ap.parse_args(argv)
    if a.file:
        print(convert_file(a.file, a.out))
        return 0
    if a.all:
        n = 0
        for root, dirs, files in os.walk(cfg.THEORY_MDS_DIR):
            dirs[:] = [d for d in dirs if not d.startswith(".")]
            for fn in sorted(files):
                if fn.lower().endswith((".html", ".htm")):
                    p = os.path.join(root, fn)
                    md = os.path.splitext(p)[0] + ".md"
                    if not os.path.exists(md) or os.path.getmtime(md) < os.path.getmtime(p):
                        print(convert_file(p))
                        n += 1
        print(f"[OK] {n} sidecar(s) written")
        return 0
    ap.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
