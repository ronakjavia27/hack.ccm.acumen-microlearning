#!/usr/bin/env python3
"""DEV-ONLY (bs4): prove html -> topic.md -> html is lossless for every interactive topic.

For each Theory MDs/**/*.html:  to_bundle -> parse_topic -> render_page (PRODUCTION code) -> DOM compare
with the original, and md -> html -> md idempotency. Raw `::: html` fallbacks are counted and listed.
Writes nothing into the repo; artefacts go to --out (default migration_work/roundtrip/).

    python scripts/migrate/roundtrip_corpus.py [--limit N] [--only NAME] [--out DIR] [--keep]
Exit 0 only if every file converts, renders, has no real DOM difference and is idempotent.
"""
import argparse
import collections
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, ROOT)

import dom_compare                                                    # noqa: E402
import html_to_hcm as h2m                                             # noqa: E402
from acumen_core.note_bundle import parse, render                     # noqa: E402

THEORY = os.path.join(ROOT, "output_files", "Theory MDs")


class _Items:
    def __init__(self, cards):
        self.cards = cards


def slug_of(name):
    s = re.sub(r"[^a-z0-9]+", "-", os.path.splitext(name)[0].lower()).strip("-")
    return (s + "-note")[:64] if len(s) < 3 else s[:64]


def one(path):
    orig = h2m.read(path)
    rel = os.path.relpath(path, THEORY).split(os.sep)
    system, subtopic = (rel[0], rel[1]) if len(rel) > 2 else ("General", "General")
    slug = slug_of(os.path.basename(path))
    md, cards, st = h2m.to_bundle(orig, slug, system, subtopic, "2026-01-01")
    topic = parse.parse_topic(md)
    if topic.issues:
        raise RuntimeError("parse issues: %r" % topic.issues[:3])
    rebuilt = render.render_page(topic, _Items(cards), allow_raw=True)
    _, _, diff = dom_compare.compare(orig, rebuilt)
    changed = [d for d in diff if d[:1] in "+-" and not d.startswith(("---", "+++"))]
    ws = [d for d in changed if d.strip("+- ").startswith("#' '")]
    # idempotency: convert the rebuilt page again and require the identical topic.md and cards
    md2, cards2, _ = h2m.to_bundle(rebuilt, slug, system, subtopic, "2026-01-01")
    return {"md": md, "cards": cards, "rebuilt": rebuilt, "orig": orig, "stats": st,
            "real": len(changed) - len(ws), "ws": len(ws), "idem": (md == md2 and cards == cards2),
            "diff": changed}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--only", default="")
    ap.add_argument("--out", default=os.path.join(ROOT, "migration_work", "roundtrip"))
    ap.add_argument("--keep", action="store_true", help="write topic.md / rebuilt.html per file")
    a = ap.parse_args()
    files = sorted(glob.glob(os.path.join(THEORY, "**", "*.html"), recursive=True))
    if a.only:
        files = [f for f in files if a.only.lower() in os.path.basename(f).lower()]
    if a.limit:
        files = files[:a.limit]
    os.makedirs(a.out, exist_ok=True)
    errs, rows, fb = [], [], collections.Counter()
    b_html = b_md = 0
    for f in files:
        n = os.path.relpath(f, THEORY).replace(os.sep, "__")           # unique even when two notes share a file name (R7)
        try:
            r = one(f)
        except Exception as ex:                                       # noqa: BLE001 - report, never hide
            errs.append((n, repr(ex)[:200]))
            continue
        b_html += len(r["orig"].encode())
        b_md += len(r["md"].encode())
        for w, why in r["stats"]["fallbacks"]:
            fb[(w + " - " + why)[:90]] += 1
        rows.append((n, r["real"], r["ws"], len(r["stats"]["fallbacks"]), r["idem"], len(r["cards"])))
        if a.keep:
            base = os.path.join(a.out, os.path.splitext(n)[0])
            open(base + ".topic.md", "w", encoding="utf-8", newline="\n").write(r["md"])
            open(base + ".cards.json", "w", encoding="utf-8").write(json.dumps(r["cards"], ensure_ascii=False, indent=1))
            open(base + ".rebuilt.html", "w", encoding="utf-8").write(r["rebuilt"])
            open(base + ".orig.html", "w", encoding="utf-8").write(r["orig"])
            open(base + ".diff.txt", "w", encoding="utf-8").write("\n".join(r["diff"]))
    bad = [r for r in rows if r[1] or not r[4]]
    print("files: %d; converted+rendered: %d; errors: %d" % (len(files), len(rows), len(errs)))
    for e in errs[:15]:
        print("  ERR", e)
    print("real DOM differences: %d file(s)%s" % (len([r for r in rows if r[1]]), "" if not bad else " -> " + str([(r[0], r[1]) for r in rows if r[1]][:10])))
    print("not idempotent (md -> html -> md): %d" % len([r for r in rows if not r[4]]))
    print("whitespace-only node differences: %d file(s) (documented, pixel-checked)" % len([r for r in rows if r[2]]))
    print("raw-html fallbacks: %d in %d file(s)" % (sum(r[3] for r in rows), len([r for r in rows if r[3]])))
    for k, v in fb.most_common(8):
        print("   %2dx %s" % (v, k))
    if b_html:
        print("HTML %s B -> topic.md %s B (%.0f%%); page cards extracted: %d" % ("{:,}".format(b_html), "{:,}".format(b_md), 100.0 * b_md / b_html, sum(r[5] for r in rows)))
    return 0 if (not errs and not bad) else 1


if __name__ == "__main__":
    sys.exit(main())
