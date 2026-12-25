#!/usr/bin/env python3
"""Dev-only: did an edit of a Practical page drop anything? Compares each page's topic.md with the one at a git ref.

    python scripts/practical_noloss.py                       # every page that differs from the ref
    python scripts/practical_noloss.py pr-ecmo-iabp --ref bbe9742

Lists every number and every **bold** term of the old text that no longer appears anywhere in the new text. A listed item
is not necessarily wrong (a corrected value, a reworded term) but each one needs a reason. Exit 1 if anything is listed.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from acumen_core import config  # noqa: E402

BASE_REF = "bbe9742"                                   # the verbatim conversion of the five viva files
_NUM = re.compile(r"\d+(?:\.\d+)?")
_BOLD = re.compile(r"\*\*(.+?)\*\*")


def body(text):
    t = text.split("\n---\n", 1)[-1]
    t = re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)
    t = re.sub(r"\{[#.][^{}\n]*\}|\{: [^{}\n]*\}|\[\^\d+\]", " ", t)
    return t


def flat(text):
    return re.sub(r"\s+", " ", re.sub(r"[*_`\[\]]", "", text)).lower()


def lost(old, new):
    """(numbers, bold terms) present in `old` and absent from `new`."""
    have = set(_NUM.findall(body(new)))
    nums = sorted(set(_NUM.findall(body(old))) - have, key=float)
    flat_new = flat(body(new))
    bold = sorted({b for b in _BOLD.findall(body(old)) if flat(b).strip(" .:,;") not in flat_new})
    return nums, bold


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slugs", nargs="*")
    ap.add_argument("--ref", default=BASE_REF)
    a = ap.parse_args()
    bad = checked = 0
    for meta_path in sorted(glob.glob(os.path.join(config.PRACTICAL_BUNDLES_DIR, "*", "meta.json"))):
        d = os.path.dirname(meta_path)
        with open(meta_path, encoding="utf-8") as f:
            slug = json.load(f)["slug"]
        if a.slugs and slug not in a.slugs:
            continue
        rel = "practical_bundles/%s/topic.md" % os.path.basename(d)
        r = subprocess.run(["git", "show", "%s:%s" % (a.ref, rel)], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
        if r.returncode != 0:
            continue                                   # a page that did not exist at the ref
        with open(os.path.join(d, "topic.md"), encoding="utf-8") as f:
            new = f.read()
        if new == r.stdout:
            continue
        checked += 1
        nums, bold = lost(r.stdout, new)
        print("%-24s %5d -> %5d words | lost numbers: %s | lost bold: %s" % (
            slug, len(body(r.stdout).split()), len(body(new).split()), ", ".join(nums) or "none", "; ".join(bold) or "none"))
        bad += bool(nums or bold)
    print("%d changed page(s) checked, %d with something to explain" % (checked, bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
