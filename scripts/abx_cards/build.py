#!/usr/bin/env python3
"""Rebuild the Antibiotics cards and copy the four files the portal reads into antibiotic_cards/.

    python scripts/abx_cards/build.py            # build, then copy
    python scripts/abx_cards/build.py --check    # build, then only report what differs from antibiotic_cards/
"""
import filecmp
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.join(HERE, "generator")
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
from acumen_core import config  # noqa: E402

PORTAL_FILES = ("bugs.json", "cells.json", "drugs.json", "sources.json")
PRIVATE = ("clsi_table.py", "clsipatch.py")


def main():
    missing = [n for n in PRIVATE if not os.path.isfile(os.path.join(GEN, n))]
    if missing:
        # Without them the later cards would be written with wrong intrinsic-resistance verdicts, so stop here.
        sys.exit("Missing %s in %s.\nThey come from a licensed CLSI copy and are not in git. See %s."
                 % (", ".join(missing), GEN, os.path.join(HERE, "README.md")))
    for script in ("build.py", "build_full.py"):
        subprocess.run([sys.executable, "-B", os.path.join(GEN, script)], check=True, stdout=subprocess.DEVNULL)
    changed = [n for n in PORTAL_FILES
               if not filecmp.cmp(os.path.join(HERE, n), os.path.join(config.ABX_CARDS_DIR, n), shallow=False)]
    if "--check" not in sys.argv:
        for n in changed:
            shutil.copyfile(os.path.join(HERE, n), os.path.join(config.ABX_CARDS_DIR, n))
    print(("differs: " if "--check" in sys.argv else "copied: ") + (", ".join(changed) or "nothing"))


if __name__ == "__main__":
    main()
