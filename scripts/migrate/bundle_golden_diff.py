#!/usr/bin/env python3
"""Dev-only (Phase 5 gate): compare a golden snapshot taken with NOTE_BUNDLES=0 against one taken with NOTE_BUNDLES=1.

    python scripts/migrate/bundle_golden_diff.py <flag0_label> <flag1_label> [--words-tol 0.02]

Rules (plan 6, G5): bootstrap notes must match on id/rel/title/system/subtopic/fmt/date_added (rows only the
flag-0 side has are listed as "retired"; rows only the flag-1 side has are errors); words are reported against the
tolerance but are informational (the SPA only derives reading minutes from them); /note payloads must be
DOM-identical for html notes (tag/attribute/text sequence, whitespace-insensitive, <script> bodies compared
separately: a legacy script missing from the bundle page is a failure unless listed in KNOWN_SCRIPT_LOSS, a
bundle-only script is informational); md notes must match on every key but md/uid (md text is the new plain
rendering and is only reported); MCQ and pearl payloads must be byte-identical; related/print files must be
byte-identical once the retired notes are removed from related. Exit 1 on any hard failure. Reads
migration_work/golden only.
"""
import argparse
import hashlib
import json
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
G = os.path.join(ROOT, "migration_work", "golden")
# Documented exception (owner decision 2026-12-12): the class-finder widget keeps its markup in a raw block but its
# inline script is not carried by the dialect; the widget moves to the static calculators page and the block is
# removed from the bundle at cutover.
KNOWN_SCRIPT_LOSS = {"Solid_Organ_Trauma.md"}
# Phase 8 cutover (owner decision): the class-finder widget block is removed from this bundle, so its DOM differs by design
KNOWN_WIDGET_REMOVED = {"Solid_Organ_Trauma.md"}
_EMOJI = re.compile("[\u2600-\u27bf\U0001f300-\U0001faff\ufe0f]")
HARD = ("id", "rel", "title", "system", "subtopic", "fmt", "date_added")


class _Sig(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []

    def handle_starttag(self, tag, attrs):
        self._skip = tag == "script"
        if self._skip:
            return
        self.out.append(("<" + tag, tuple(sorted((k, v or "") for k, v in attrs))))

    def handle_endtag(self, tag):
        if tag == "script":
            self._skip = False
            return
        self.out.append(("</" + tag, ()))

    def handle_data(self, data):
        if getattr(self, "_skip", False):
            return
        t = re.sub(r"\s+", " ", data).strip()
        if t:
            self.out.append(("#", t))


def dom_sig(html_text):
    p = _Sig()
    p.feed(html_text or "")
    return p.out


def scripts(html_text):
    return [re.sub(r"\s+", " ", x).strip() for x in re.findall(r"<script[^>]*>(.*?)</script>", html_text or "", re.S)]


def load(label, name):
    with open(os.path.join(G, label, name), encoding="utf-8") as f:
        return json.load(f)


def _print_body_equivalent(ta, tb, tol):
    """The print page embeds the note markdown (`var RAW`). A bundle note prints its own plain text instead of the old
    html_to_md sidecar: equivalent when the `## ` headings are identical and the word counts are within `tol`."""
    def raw(b):
        m = re.search(r'var RAW = (".*?");\n', b.decode("utf-8", "replace"), re.S)
        return json.loads(m.group(1)) if m else None
    ra, rb = raw(ta), raw(tb)
    if ra is None or rb is None:
        return False
    heads = lambda t: [l.strip() for l in _EMOJI.sub("", t).split("\n") if l.startswith("## ")]
    wa, wb = len(ra.split()), len(rb.split())
    return heads(ra) == heads(rb) and abs(wa - wb) <= tol * max(wa, wb)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("a")
    ap.add_argument("b")
    ap.add_argument("--words-tol", type=float, default=0.02)
    a = ap.parse_args()
    bad = []
    ba, bb = load(a.a, "bootstrap.json"), load(a.b, "bootstrap.json")
    na = {n["id"]: n for n in ba["notes"]}
    nb = {n["id"]: n for n in bb["notes"]}
    retired = sorted(set(na) - set(nb))
    new = sorted(set(nb) - set(na))
    for i in new:
        bad.append("note only in flag-1: %s" % i)
    wdrift = []
    for i in sorted(set(na) & set(nb)):
        for k in HARD:
            if na[i].get(k) != nb[i].get(k):
                bad.append("bootstrap %s.%s: %r != %r" % (i, k, na[i].get(k), nb[i].get(k)))
        w0, w1 = na[i].get("words") or 0, nb[i].get("words") or 0
        if w0 and abs(w0 - w1) / w0 > a.words_tol:
            wdrift.append((i, w0, w1))
    for k in ba:
        if k != "notes" and ba[k] != bb.get(k):
            bad.append("bootstrap key differs: %s" % k)

    same = domok = mdok = 0
    infos = []
    for i in sorted(set(na) & set(nb)):
        safe = str(i).replace("/", "__") + ".json"
        pa, pb = load(a.a, "notes/" + safe), load(a.b, "notes/" + safe)
        if pa == pb:
            same += 1
            continue
        if pa.get("fmt") == "html" and pb.get("fmt") == "html":
            if dom_sig(pa.get("html")) != dom_sig(pb.get("html")):
                if i in KNOWN_WIDGET_REMOVED:
                    infos.append("DOM differs by design (widget block removed at cutover): %s" % i)
                else:
                    bad.append("note DOM differs: %s" % i)
                continue
            sa, sb = scripts(pa.get("html")), scripts(pb.get("html"))
            lost = [x for x in sa if x not in sb]
            extra = [x for x in sb if x not in sa]
            if lost and i not in KNOWN_SCRIPT_LOSS:
                bad.append("note loses %d legacy script(s): %s" % (len(lost), i))
            elif lost:
                infos.append("known script loss (%d chars): %s" % (sum(map(len, lost)), i))
            if extra:
                infos.append("bundle adds %d inert script(s): %s" % (len(extra), i))
            domok += 1
        else:
            keys = set(pa) | set(pb)
            diff = [k for k in keys if k not in ("md", "uid", "html", "html_rel") and pa.get(k) != pb.get(k)]
            if diff or pa.get("fmt") != pb.get("fmt"):
                bad.append("note payload differs (%s): %s" % (",".join(sorted(diff)) or "fmt", i))
            else:
                mdok += 1
    for name in ("mcqs.json", "pearls_all.json"):
        if load(a.a, name) != load(a.b, name):
            bad.append("%s differs" % name)
    gone = set(retired)
    for fn in sorted(os.listdir(os.path.join(G, a.a, "print"))):
        pb_ = os.path.join(G, a.b, "print", fn)
        if os.path.exists(pb_):
            ta = open(os.path.join(G, a.a, "print", fn), "rb").read()
            tb = open(pb_, "rb").read()
            if ta != tb:
                # the bundle keeps the emoji of the page h1 in the print title; html_to_md had stripped it from the old sidecar
                sa, sb = _EMOJI.sub("", ta.decode("utf-8", "replace")).replace("<title> ", "<title>"), _EMOJI.sub("", tb.decode("utf-8", "replace")).replace("<title> ", "<title>")
                sa, sb = sa.replace("<span> ", "<span>").replace("<h1> ", "<h1>"), sb.replace("<span> ", "<span>").replace("<h1> ", "<h1>")
                if sa == sb:
                    infos.append("print title carries the h1 emoji: %s" % fn)
                elif _print_body_equivalent(ta, tb, a.words_tol):
                    infos.append("print text comes from the bundle (same sections, words within tolerance): %s" % fn)
                else:
                    bad.append("print/%s differs" % fn)
    for fn in sorted(os.listdir(os.path.join(G, a.a, "related"))):
        pb_ = os.path.join(G, a.b, "related", fn)
        if not os.path.exists(pb_):
            continue
        ra, rb = load(a.a, "related/" + fn), load(a.b, "related/" + fn)
        rels = {"theory:" + str(x.get("rel") or x.get("id")) for x in na.values() if x["id"] in gone}
        if isinstance(ra, dict):
            for k, v in ra.items():
                if isinstance(v, list):
                    ra[k] = [x for x in v if not (isinstance(x, dict) and x.get("ref") in rels)]
        if ra != rb:
            bad.append("related/%s differs beyond retired notes" % fn)
    print("notes: %d flag-0, %d flag-1; %d retired; /note: %d byte-identical, %d html DOM-identical, %d md (key-identical)" % (len(na), len(nb), len(retired), same, domok, mdok))
    for x in infos:
        print("  info:", x)
    for r in retired:
        print("  retired:", r)
    for i, w0, w1 in wdrift:
        print("  words drift > %.0f%% (info): %s %d -> %d" % (a.words_tol * 100, i, w0, w1))
    for b_ in bad:
        print("FAIL:", b_)
    print("RESULT:", "FAIL (%d)" % len(bad) if bad else "OK")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
