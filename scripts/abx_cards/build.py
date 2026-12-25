#!/usr/bin/env python3
"""Rebuild the Antibiotics cards and copy the four files the portal reads into antibiotic_cards/.

    python scripts/abx_cards/build.py            # build, then copy
    python scripts/abx_cards/build.py --check    # build, then only report what differs from antibiotic_cards/

The portal gets the pilot cards plus the batches listed below, each bug with every loaded drug.
Loading the next batch means adding its ids to BATCH_BUGS and BATCH_DRUGS.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.join(HERE, "generator")
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
from acumen_core import config  # noqa: E402

PRIVATE = ("clsi_table.py", "clsipatch.py")

BATCH_BUGS = ["eco-wt", "sau-mssa", "efa-wt", "spn-s", "bfr-wt",  # batch 1, common bugs
              "eco-ndm", "kpn-esbl", "kpn-ndm-oxa48", "kpn-ncp", "kpn-cre-pmbr",  # batch 2, resistant Gram-negatives
              "pae-mbl", "aba-wt", "aba-ndm",
              "cns-mr", "spn-r", "spy-wt", "lmo-wt", "cdi-wt", "nme-wt",  # batch 3, ICU Gram-positives and syndromes
              "pmp-wt", "sty-cipr", "bcc-wt", "bps-wt", "leg-wt", "mpn-wt", "ots-wt", "lep-wt", "noc-spp"]  # batch 4, atypical and tropical
BATCH_DRUGS = ["benzylpenicillin", "ampicillin", "amoxicillin-clavulanate", "cloxacillin", "cefazolin",
               "ceftazidime", "imipenem", "metronidazole", "nitrofurantoin",
               "cefoperazone-sulbactam", "aztreonam", "imipenem-relebactam", "cefepime-enmetazobactam",
               "cefepime-zidebactam", "gentamicin", "colistin", "fosfomycin-iv", "minocycline", "ciprofloxacin",
               "ceftaroline", "teicoplanin", "clindamycin", "doxycycline", "azithromycin"]
# The order drugs are listed in on the page.
DRUG_ORDER = ["benzylpenicillin", "ampicillin", "cloxacillin", "amoxicillin-clavulanate", "ampicillin-sulbactam",
              "piperacillin-tazobactam", "cefoperazone-sulbactam", "cefazolin", "ceftriaxone", "ceftazidime", "cefepime",
              "cefepime-enmetazobactam", "cefepime-zidebactam", "ceftaroline", "ceftazidime-avibactam", "ceftolozane-tazobactam",
              "cefiderocol", "ertapenem", "imipenem", "meropenem", "imipenem-relebactam", "meropenem-vaborbactam",
              "aztreonam", "aztreonam-avibactam", "sulbactam-durlobactam", "gentamicin", "amikacin", "polymyxin-b",
              "colistin", "minocycline", "doxycycline", "tigecycline", "ciprofloxacin", "levofloxacin", "azithromycin", "co-trimoxazole",
              "nitrofurantoin", "fosfomycin-iv", "metronidazole", "clindamycin", "vancomycin", "teicoplanin", "linezolid", "daptomycin"]


def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return json.load(f)


def write(path, data):
    """Atomic, in the generator's own layout so that a diff shows only what changed."""
    with open(path + ".tmp", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    os.replace(path + ".tmp", path)


def source_ids(obj):
    """Every source id cited anywhere inside a card."""
    if isinstance(obj, dict):
        cited = {s["id"] for s in obj.get("src") or []}
        return cited.union(*(source_ids(v) for v in obj.values()))
    if isinstance(obj, list):
        return set().union(*(source_ids(v) for v in obj)) if obj else set()
    return set()


def pick(rows, ids):
    """The rows with these ids, in this order; stop if one is missing."""
    have = {r["id"]: r for r in rows}
    missing = [i for i in ids if i not in have]
    if missing:
        sys.exit("Not in the drafts: %s" % ", ".join(missing))
    return [have[i] for i in ids]


def apply_signoff(bugs):
    """Fill signoff.by and signoff.on for the bugs the owner signed (signoff.json); held bugs stay unsigned."""
    with open(os.path.join(HERE, "signoff.json"), encoding="utf-8") as f:
        s = json.load(f)
    ids = {b["id"] for b in bugs}
    assert s["by"] and s["on"], "signoff.json needs a name and a date"
    assert set(s["bugs"]) <= ids and not set(s["bugs"]) & set(s["held"]), "signoff.json names a bug that is not loaded, or both signs and holds one"
    return [dict(b, signoff=dict(b["signoff"], by=s["by"], on=s["on"])) if b["id"] in s["bugs"] else b for b in bugs]


def portal_files():
    """{file name: content} for the portal: the pilot cards plus the loaded batches."""
    bugs = read("bugs.json") + pick(read("bugs-new.json"), BATCH_BUGS)
    drugs = read("drugs.json") + pick(read("drugs-new.json"), BATCH_DRUGS)
    drugs = pick(drugs, sorted((d["id"] for d in drugs), key=DRUG_ORDER.index))
    bug_ids, drug_ids = {b["id"] for b in bugs}, {d["id"] for d in drugs}
    cells = read("cells.json") + [c for c in read("cells-new.json") if c["bug"] in bug_ids and c["drug"] in drug_ids]
    keys = [(c["bug"], c["drug"], c["site"]) for c in cells]
    assert len(keys) == len(set(keys)), "a bug, drug and site is in both the pilot and the later cards"
    missing = {(b, d) for b in bug_ids for d in drug_ids} - {(b, d) for b, d, _ in keys}
    assert not missing, "no card row for %s" % sorted(missing)[:5]
    assert not any(b["signoff"]["by"] for b in bugs), "the draft files stay unsigned; sign-offs come from signoff.json"
    bugs = apply_signoff(bugs)
    pilot, later = read("sources.json"), read("sources-new.json")
    clash = sorted(i for i in set(pilot) & set(later) if pilot[i]["url"] != later[i]["url"])
    assert not clash, "one source id, two links: %s" % clash
    sources = dict(pilot)
    for i in sorted(source_ids([bugs, drugs, cells]) - set(pilot)):
        sources[i] = later[i]
    return {"bugs.json": bugs, "cells.json": cells, "drugs.json": drugs, "sources.json": sources}



def main():
    missing = [n for n in PRIVATE if not os.path.isfile(os.path.join(GEN, n))]
    if missing:
        # Without them the later cards would be written with wrong intrinsic-resistance verdicts, so stop here.
        sys.exit("Missing %s in %s.\nThey come from a licensed CLSI copy and are not in git. See %s."
                 % (", ".join(missing), GEN, os.path.join(HERE, "README.md")))
    for script in ("build.py", "build_full.py"):
        subprocess.run([sys.executable, "-B", os.path.join(GEN, script)], check=True, stdout=subprocess.DEVNULL)
    changed = []
    for name, data in portal_files().items():
        path = os.path.join(config.ABX_CARDS_DIR, name)
        with open(path, encoding="utf-8") as f:
            if json.load(f) == data:
                continue
        changed.append(name)
        if "--check" not in sys.argv:
            write(path, data)
    print(("differs: " if "--check" in sys.argv else "copied: ") + (", ".join(changed) or "nothing"))


if __name__ == "__main__":
    main()
