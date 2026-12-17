"""viva_parity.py - DEV-ONLY (bs4): every word of the five viva source files must appear in the generated practical bundles.

    PRACTICAL_BUNDLES_DIR=<store> python scripts/migrate/viva_parity.py --src practical/source [--store <dir>]

Per source file: multiset of lower-case word tokens of the body (nav, "top" links, styles dropped) minus the multiset of
tokens of every rendered bundle page of that file (pr-<key>-*). Anything missing is printed; exit 1 if any word is missing.
Also compares table and SVG counts. Order of words is not compared (the page is re-sectioned on purpose).
"""
import argparse
import collections
import os
import re
import sys

from bs4 import BeautifulSoup

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)
import viva_to_hcm as V                                            # noqa: E402
from acumen_core import config                                     # noqa: E402
from acumen_core.note_bundle import read                           # noqa: E402

TOK = re.compile(r"[a-z0-9\u00b0-\u024f\u0370-\u03ff\u2080-\u209f\u2070-\u207f%]+", re.I)


def words(soup, drop_nav=True):
    for t in soup(["style", "script"]):
        t.decompose()
    if drop_nav:
        for t in soup.find_all("nav"):
            t.decompose()
        for t in soup.find_all("a", class_="top"):
            t.decompose()
    return collections.Counter(w.lower() for w in TOK.findall(soup.get_text(" ")))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--store", default=config.PRACTICAL_BUNDLES_DIR)
    a = ap.parse_args()
    srcs = V.find_sources(a.src)
    rows = {r["uid"]: r for r in read.rows(a.store)}
    bad = 0
    for key, path in srcs.items():
        soup = BeautifulSoup(open(path, encoding="utf-8").read(), "html.parser")
        body = soup.find("body")
        for t in body.find_all(class_="part"):          # structural chrome: part headers become tile names, the hero h1 becomes the page titles
            t.decompose()
        for t in body.select(".hero h1, .seven .n"):
            t.decompose()
        src_w = words(BeautifulSoup(str(body), "html.parser"))
        n_tbl, n_svg = len(body.find_all("table")), len(body.find_all("svg"))
        out_w, o_tbl, o_svg = collections.Counter(), 0, 0
        for uid, r in rows.items():
            if not r["rel"] or not str(r.get("title")) or not _is_file(uid, r, key, a.store):
                continue
            page = read.render_html(uid, a.store)
            ps = BeautifulSoup(page, "html.parser")
            o_tbl += len(ps.find_all("table"))
            o_svg += len(ps.find_all("svg"))
            for t in ps.find_all("section"):
                pass
            out_w += words(BeautifulSoup(page, "html.parser").find("body") and BeautifulSoup(str(ps.find("body")), "html.parser"))
        miss = src_w - out_w
        # tokens that exist only because of navigation chrome / numbering
        miss = {w: n for w, n in miss.items()}
        print("%-6s source words %6d  missing %4d  tables %d/%d  svg %d/%d" % (key, sum(src_w.values()), sum(miss.values()), o_tbl, n_tbl, o_svg, n_svg))
        for w, n in sorted(miss.items(), key=lambda x: -x[1])[:40]:
            print("    missing %-20s x%d" % (w, n))
        bad += bool(miss) or o_tbl != n_tbl or o_svg != n_svg
    return 1 if bad else 0


def _is_file(uid, r, key, store):
    import json
    m = json.load(open(os.path.join(store, uid, "meta.json"), encoding="utf-8"))
    return str(m.get("slug", "")).startswith("pr-%s-" % key)


if __name__ == "__main__":
    sys.exit(main())
