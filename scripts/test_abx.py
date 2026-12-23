#!/usr/bin/env python3
"""Checks for the Antibiotics page: card data integrity and who may read it.

    python scripts/test_abx.py            # needs the portal requirements and httpx; uses the local KV only
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.environ["KV_LOCAL"] = "1"

from acumen_core import config  # noqa: E402
from portal import abx  # noqa: E402

VERDICTS = {"first", "works", "test", "trap", "none", "ungraded"}
HEDGE = re.compile(r"—|–|verify|probabl|\bmaybe\b|\bmight\b|appears|\blikely\b", re.I)


def load(name):
    with open(os.path.join(config.ABX_CARDS_DIR, name), encoding="utf-8") as f:
        return json.load(f)


def check_cards():
    bugs, cells, drugs, sources = (load(n) for n in ("bugs.json", "cells.json", "drugs.json", "sources.json"))
    bug_ids, drug_ids = {b["id"] for b in bugs}, {d["id"] for d in drugs}
    for c in cells:
        key = (c["bug"], c["drug"], c["site"])
        assert c["bug"] in bug_ids and c["drug"] in drug_ids, key
        assert c["verdict"] in VERDICTS, key
        if c["verdict"] != "ungraded":
            assert c["reason"] and c["src"], "graded pair needs a reason and a source: %s" % (key,)
            assert not HEDGE.search(c["reason"]), "hedge wording: %s" % (key,)
        for s in c["src"]:
            assert s["id"] in sources, (key, s["id"])
    keys = [(c["bug"], c["drug"], c["site"]) for c in cells]
    assert len(keys) == len(set(keys)), "a bug, drug and site appears twice"
    data = abx.payload(include_unsigned=True)
    for b in data["bugs"]:
        assert len(b["why"]["o"]) == 4 and 0 <= b["why"]["k"] < 4, b["id"]
        assert set(data["cells"][b["id"]]) <= drug_ids, b["id"]
    for b in data["bugs"]:
        assert b["n"] and b["t"], b["id"]
    assert all(1 <= len(d["s"]) <= 2 and all(d["s"]) for d in data["drugs"]), "drug column name"
    listed = [b for d in data["decks"] for b in d["bugs"]]
    assert sorted(listed) == sorted(b["id"] for b in data["bugs"] if b["play"]), "every playable bug sits in one deck"
    assert all(len(d["bugs"]) >= 2 for d in data["decks"]), "a wheel needs two bugs"
    # the drafts too, so that adding one never leaves it off the wheel
    with open(os.path.join(ROOT, "scripts", "abx_cards", "bugs-new.json"), encoding="utf-8") as f:
        drafts = json.load(f)
    assert {b["group"] for b in drafts} <= set(abx._GROUP), "a draft bug's group has no heading"
    every = bug_ids | {b["id"] for b in drafts if b.get("playable", True)}
    deck_ids = [b for _, _, ids in abx._DECKS for b in ids]
    assert len(deck_ids) == len(set(deck_ids)) and set(deck_ids) == every, set(deck_ids) ^ every
    off = sorted({b["id"] for b in bugs if b.get("playable", True)} - set(listed))
    if off:
        print("library only, under %d drugs graded at their site: %s" % (abx._BET, ", ".join(off)))
    signed = {b["id"] for b in bugs if b["signoff"]["by"] and b["signoff"]["on"]}
    public = abx.payload()
    assert {b["id"] for b in public["bugs"]} == signed and set(public["cells"]) <= signed, "unsigned card in the signed-only payload"
    return len(data["bugs"]), sum(len(r) for b in data["cells"].values() for r in b.values()), len(signed)


# Runs in its own process: whether the caller is auto-logged-in is decided when portal.auth is imported.
HTTP = """
import sys
sys.path.insert(0, {root!r})
from fastapi.testclient import TestClient
import webapp_redefined as w
c = TestClient(w.app)
{body}
"""


def http(body, **env):
    e = dict(os.environ, KV_LOCAL="1", **env)
    r = subprocess.run([sys.executable, "-c", HTTP.format(root=ROOT, body=body)], cwd=ROOT, env=e, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-2000:]


def main():
    print("cards: %d bugs, %d graded pairs, %d signed" % check_cards())
    http("""
r = c.get('/api/redefined/abx'); assert r.status_code == 200 and r.json()['bugs'], r.status_code
for n in ('abx.js', 'abx.css'): assert c.get('/assets/' + n).status_code == 200, n
page = c.get('/').text; assert '/assets/abx.js?v=' in page and '__ABX' not in page
assert c.get('/assets/cells.json').status_code == 404
""")
    print("local admin: 200")
    # On Vercel nobody is logged in for free.
    http("""
assert c.get('/api/redefined/abx').status_code == 401
import redefined_ui
redefined_ui._user_or_401 = lambda request: {'email': 'learner@example.com', 'is_admin': False}
assert c.get('/api/redefined/abx').status_code == 403
""", VERCEL="1", AUTH_SECRET="test-only-secret")
    print("signed out: 401, learner: 403")


if __name__ == "__main__":
    main()
