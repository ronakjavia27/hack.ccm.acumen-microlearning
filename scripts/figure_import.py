#!/usr/bin/env python3
"""Turn the <svg> diagrams of an existing HTML/SVG file into ready `::: figure` blocks for a note's topic.md.

    python scripts/figure_import.py dka-figures.html                 # print the blocks
    python scripts/figure_import.py dka-figures.html --out blocks.md
    python scripts/figure_import.py fig.svg --id sepsis-flow --alt "Sepsis bundle timeline"

Each <svg> goes through the same sanitiser the validator uses (acumen_core/note_bundle/svg.py): hex colours that equal
a palette token become var(--token) (so the figure follows light/dark), font-family/xmlns/width/height are dropped,
marker ids get a per-figure prefix. Anything not allowed (script, style, image, href, other colours...) is reported with
the exact reason and that figure is skipped. The caption comes from the <h2> / <h3> just above the svg (leading "1 · "
numbering becomes "Figure 1."); EDIT the captions and add citations ([^N]) before pasting the blocks into a section.
"""
import argparse
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from acumen_core.note_bundle import svg as S  # noqa: E402


def _slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:28].strip("-")


def _plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()


def import_figures(text, force_id=None, force_alt=None):
    """-> list of (block_text | None, message). One entry per <svg> found."""
    out = []
    pos = 0
    n = 0
    for m in re.finditer(r"<svg\b.*?</svg>", text, re.S | re.I):
        n += 1
        before = text[pos:m.start()]
        pos = m.end()
        heads = re.findall(r"<h[1-4][^>]*>(.*?)</h[1-4]>", before, re.S | re.I)
        title = _plain(heads[-1]) if heads else ""
        label = re.search(r'aria-label="([^"]*)"', m.group(0))
        alt = force_alt or (_plain(label.group(1)) if label else title) or "Figure %d" % n
        alt = alt.replace('"', "'").replace("{", "(").replace("}", ")")[:200]
        if len(alt) < 3:
            alt = "Figure %d" % n
        base = re.sub(r"^\d+\s*[·.:)-]\s*", "", title) or alt
        fid = force_id if (force_id and n == 1) else "fig-" + _slug(base) if not _slug(base)[:1].isalpha() else _slug(base)
        if not re.match(r"^[a-z][a-z0-9-]{1,30}$", fid):
            fid = "fig-%d" % n
        try:
            res = S.sanitize(m.group(0), fid, alt)
        except S.FigError as ex:
            out.append((None, "figure %d (%s): SKIPPED - %s: %s" % (n, fid, ex.code, ex.msg)))
            continue
        num = re.match(r"^(\d+)\s*[·.:)-]\s*(.*)$", title)
        cap = ("Figure %s. %s." % (num.group(1), num.group(2).rstrip(".")) if num else (title.rstrip(".") + "." if title else "Figure %d." % n))
        body = res["svg"].replace("><", ">\n<")
        note = "figure %d (%s): %d bytes, %d elements" % (n, fid, res["bytes"], res["nodes"])
        if res["min_font"] is not None and res["min_font"] < S.SMALL_TEXT_PX:
            note += "; WARNING text renders at %.1f px on a phone" % res["min_font"]
        out.append(('::: figure %s alt="%s"\n%s\n%s\n:::\n' % (fid, alt, cap, body), note))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path")
    ap.add_argument("--out", help="write the blocks here instead of stdout")
    ap.add_argument("--id", help="figure id for the first svg (lowercase letters, digits, hyphens)")
    ap.add_argument("--alt", help="alt text for every figure (default: the svg's aria-label)")
    a = ap.parse_args(argv)
    with open(a.path, encoding="utf-8") as f:
        text = f.read()
    res = import_figures(text, a.id, a.alt)
    if not res:
        print("no <svg> found in %s" % a.path, file=sys.stderr)
        return 1
    blocks = [b for b, _ in res if b]
    for _b, msg in res:
        print(msg, file=sys.stderr)
    data = "\n".join(blocks)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(data)
    else:
        sys.stdout.write(data)
    return 0 if len(blocks) == len(res) else 2


if __name__ == "__main__":
    sys.exit(main())
