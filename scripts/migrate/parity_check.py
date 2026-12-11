#!/usr/bin/env python3
"""DEV-ONLY, read-only: do the new bundle validator's item rules agree with the validators already in production?

For every existing card / MCQ / Theory pearl, compare
  cards : note_bundle.validate.card_front_problem/card_back_problem   vs  flashcard_engine.problem
  MCQs  : note_bundle.validate.mcq_option_problems (LEN/NOTA/OPTS)   vs  acumen_core.mcq_quality.option_length_issues
  pearls: no existing validator -> report how many existing pearls the new E-PEARL-LEN rule would flag
A disagreement is a bug in the port (or a rule intentionally stricter, listed explicitly). Writes
migration_work/parity_report.json. No LLM, no network, KV_LOCAL=1 forced.

    KV_LOCAL=1 python scripts/migrate/parity_check.py        # exit 1 on any unexplained disagreement
"""
import collections
import glob
import json
import os
import sys

os.environ.setdefault("KV_LOCAL", "1")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
os.chdir(ROOT)

import flashcard_engine as fe                                         # noqa: E402
from acumen_core import config as C                                   # noqa: E402
from acumen_core import mcq_quality as mq                             # noqa: E402
from acumen_core.note_bundle import spec, validate                    # noqa: E402


def main():
    rep = {"cards": {}, "mcqs": {}, "pearls": {}, "disagreements": []}
    # ---------------- cards
    n = agree = 0
    engine_bad, new_bad = collections.Counter(), collections.Counter()
    for fp in sorted(glob.glob(os.path.join(ROOT, "output_files", "flashcards", "*", "*.json"))):
        for c in json.load(open(fp, encoding="utf-8")).get("cards", []):
            n += 1
            a = fe.problem(c)
            b = validate.card_front_problem(c.get("front")) or validate.card_back_problem(c)
            if a:
                engine_bad[a] += 1
            if b:
                new_bad[b] += 1
            if a == b:
                agree += 1
            else:
                rep["disagreements"].append({"kind": "card", "id": c.get("id"), "source": c.get("source"), "engine": a, "new": b})
    rep["cards"] = {"total": n, "agree": agree, "engine_flagged": sum(engine_bad.values()), "new_flagged": sum(new_bad.values()),
                    "engine_reasons": dict(engine_bad), "new_reasons": dict(new_bad)}
    # ---------------- MCQs
    n = agree = 0
    flagged = collections.Counter()
    for fp in sorted(glob.glob(os.path.join(ROOT, "output_files", "mcqs", "*", "*.json"))):
        for q in json.load(open(fp, encoding="utf-8")).get("questions", []):
            n += 1
            opts = q.get("options") or []
            ans = q.get("answer")
            keys = [o.get("key") for o in opts if isinstance(o, dict)]
            old = bool(mq.option_length_issues(opts, keys.index(ans))) if ans in keys else None
            new_codes = {c for c, _ in validate.mcq_option_problems(opts, ans)}
            new = "E-MCQ-LEN" in new_codes
            for c in new_codes:
                flagged[c] += 1
            if old is None:                         # answer not among the option keys: only the new rule can speak
                agree += 1
                continue
            if old == new:
                agree += 1
            else:
                rep["disagreements"].append({"kind": "mcq", "id": q.get("id"), "origin": q.get("origin"), "old_len_issue": old, "new_len_issue": new})
    rep["mcqs"] = {"total": n, "agree_on_length_rule": agree, "new_flags": dict(flagged)}
    # ---------------- pearls (no existing validator)
    pearls = json.load(open(C.PEARLS_JSON, encoding="utf-8"))
    th = [p for p in pearls if p.get("type") == "Theory"]
    lens = [len(str(p.get("pearl", "")).strip()) for p in th]
    short = sum(1 for x in lens if x < spec.PEARL_LEN[0])
    long_ = sum(1 for x in lens if x > spec.PEARL_LEN[1])
    rep["pearls"] = {"theory_total": len(th), "too_short": short, "too_long": long_, "within": len(th) - short - long_}
    out = os.path.join(ROOT, "migration_work", "parity_report.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(rep, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    c, m, p = rep["cards"], rep["mcqs"], rep["pearls"]
    print("cards : %d total, %d agree (engine flags %d, new flags %d)" % (c["total"], c["agree"], c["engine_flagged"], c["new_flagged"]))
    print("mcqs  : %d total, %d agree on the length rule; new rule flags: %s" % (m["total"], m["agree_on_length_rule"], m["new_flags"]))
    print("pearls: %d Theory; %d too short, %d too long, %d within %s" % (p["theory_total"], p["too_short"], p["too_long"], p["within"], spec.PEARL_LEN))
    print("disagreements: %d  (report: %s)" % (len(rep["disagreements"]), os.path.relpath(out, ROOT)))
    for d in rep["disagreements"][:8]:
        print("  ", d)
    return 1 if rep["disagreements"] else 0


if __name__ == "__main__":
    sys.exit(main())
