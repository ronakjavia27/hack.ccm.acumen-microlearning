"""Build the unified trial store (hackccm.trial/v1) from the two legacy trial sets.

Inputs (read-only):
  output_files/esbicm_trials/<Specialty>/<Subtopic>/<slug>.json   (ESBICM PDF parse)
  output_files/trials_database_condensed/<System>/<Name>.json      (condensed set)
  trials_curation/*.json                                          (hand/Claude curation patches)

Outputs:
  output_files/trials/<Area>/<id>.json      one record per trial
  output_files/trials/trials_index.json     list rows for the portal
  output_files/trials/_report.json          coverage + conflicts (not served)

No LLM calls. Deterministic: identical inputs give identical output; files whose
content did not change are not rewritten.

  python scripts/unify_trials.py --dry-run     # report only
  python scripts/unify_trials.py               # write
  python scripts/unify_trials.py --digest esbicm|arms|conflicts  # curation worksheets (stdout)
"""
import argparse
import copy
import glob
import json
import math
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from acumen_core.config import (  # noqa: E402
    CONDENSED_TRIALS_DIR, ESBICM_TRIALS_DIR, TRIALS_CURATION_DIR, UNIFIED_TRIALS_DIR, UNIFIED_TRIALS_INDEX_FILE,
)
from acumen_core.tracking import save_json_atomic  # noqa: E402

SCHEMA = "hackccm.trial/v1"

# ---------------------------------------------------------------- taxonomy
AREAS = {  # ICU trial area -> portal system (acumen_core/vocabulary.py)
    "Sepsis & Septic Shock": "Sepsis",
    "ARDS & Mechanical Ventilation": "Pulmonology",
    "Airway & Procedures": "Pulmonology",
    "Cardiac Arrest & Resuscitation": "Cardiology",
    "Cardiovascular & Shock": "Cardiology",
    "Neurocritical Care": "Neurology",
    "Sedation, Analgesia & Delirium": "Neurology",
    "Renal & Electrolytes": "Nephrology",
    "Nutrition & Metabolic": "Nutrition",
    "GI & Liver": "Gastroenterology",
    "Hematology & Transfusion": "Hematology",
    "Trauma, Hemorrhage & VTE": "Trauma",
    "Infection & Antimicrobials": "Infectious Diseases",
    "General ICU": "Multisystem",
}
ESBICM_AREA = {
    "Sepsis & Septic Shock": "Sepsis & Septic Shock",
    "ARDS & Mechanical Ventilation": "ARDS & Mechanical Ventilation",
    "Airway & Procedures": "Airway & Procedures",
    "Cardiac Arrest & Post-Resuscitation Care": "Cardiac Arrest & Resuscitation",
    "Cardiovascular Critical Care": "Cardiovascular & Shock",
    "Neurological Critical Care": "Neurocritical Care",
    "Sedation, Analgesia & Delirium": "Sedation, Analgesia & Delirium",
    "Renal & Electrolytes (AKI, RRT)": "Renal & Electrolytes",
    "Nutrition, GI & Glycemic Control": "Nutrition & Metabolic",
    "Hematology & Transfusion": "Hematology & Transfusion",
    "Trauma, Hemorrhage, Coagulopathy & VTE": "Trauma, Hemorrhage & VTE",
    "Infection & Antibiotic Stewardship": "Infection & Antimicrobials",
    "General ICU & Miscellaneous": "General ICU",
}
CONDENSED_AREA = {
    "Airway": "Airway & Procedures", "Circulatory": "Cardiovascular & Shock", "Endocrine": "Nutrition & Metabolic",
    "Gastrointestinal": "GI & Liver", "Haematology": "Hematology & Transfusion", "Liver": "GI & Liver",
    "Miscellaneous": "General ICU", "Neuro": "Neurocritical Care", "Nutrition": "Nutrition & Metabolic",
    "Renal": "Renal & Electrolytes", "Respiratory": "ARDS & Mechanical Ventilation",
    "Resuscitation": "Cardiac Arrest & Resuscitation", "Sepsis": "Sepsis & Septic Shock",
    "Trauma": "Trauma, Hemorrhage & VTE",
}
# (condensed system, subtopic regex) -> area, checked before CONDENSED_AREA
CONDENSED_SUB_AREA = [
    (None, r"weaning|ventilation|ARDS|ECMO|noninvasive|oxygenation", "ARDS & Mechanical Ventilation"),
    (None, r"pneumonia|infection|antibiotic", "Infection & Antimicrobials"),
    (None, r"delirium|sedation", "Sedation, Analgesia & Delirium"),
    ("Resuscitation", r"hemodynamic|fluid", "Cardiovascular & Shock"),
    ("Resuscitation", r"quality|recovery", "General ICU"),
    ("Haematology", r"massive|haemorrhagic|hemorrhagic", "Trauma, Hemorrhage & VTE"),
    ("Endocrine", r"adrenal", "Sepsis & Septic Shock"),
]
SUB_SYSTEM = [(r"glyc|insulin|diabet|adrenal|thyroid|bone", "Endocrinology"), (r"liver|cirrho|hepat", "Hepatology")]

# Record status (Phase 4): drives portal visibility. verified/reviewed are shown to everyone with the
# `trials` flag, draft (not matched in PubMed) is admin-only. Derived from provenance.check.
STATUS_OF_CHECK = {"pubmed": "verified", "reviewed": "reviewed", "source": "draft"}
RESULT_LABEL = {"positive": "Positive", "neutral": "Neutral", "harm": "Harm", "mixed": "Mixed", "association": "Association"}
# provenance.check: how far a record was verified -> "pubmed" (numbers checked against the PubMed abstract),
# "reviewed" (read and corrected in curation), "source" (as converted from the source files).
CHECK_LEVELS = ("pubmed", "reviewed", "source")

# ---------------------------------------------------------------- helpers
def norm(s):
    return re.sub(r"[^a-z0-9]", "", str(s or "").lower())


def bare_doi(s):
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", str(s or "").strip(), flags=re.I).strip().rstrip(".").lower()
    return s if re.match(r"^10\.\d{4,}/\S{4,}$", s) and not s.endswith(("(", "-")) else ""


def slugify(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", str(s).lower())).strip("-")


def to_int(x):
    if isinstance(x, (int, float)) and not isinstance(x, bool):
        return int(x) if x and x > 0 else None
    m = re.search(r"\d[\d,]*", str(x or ""))
    return int(m.group(0).replace(",", "")) if m else None


# An en/em dash directly before a digit at the start of a value or after a space or bracket is a minus sign
# (source text such as "–0.03 to 0.20"); a dash between digits ("0.8–1.2") stays a range separator.
_DASH_MINUS = re.compile(r"(^|[\s(\[])[–—−](?=\d)")


def _minus(s):
    return _DASH_MINUS.sub(r"\1-", str(s or "").replace("·", ".").replace("−", "-"))


def num(s):
    m = re.match(r"^\s*(-?\d+(?:\.\d+)?)", _minus(s))
    return float(m.group(1)) if m else None


def ci_pair(s):
    s = _minus(s)
    m = re.search(r"(-?\d+(?:\.\d+)?)\s*(?:–|—|-|to|,)\s*(-?\d+(?:\.\d+)?)", s)
    if not m:
        return None
    lo, hi = float(m.group(1)), float(m.group(2))
    return [lo, hi] if lo <= hi else [hi, lo]


FRAC = re.compile(r"(\d[\d,]*)\s*/\s*(\d[\d,]*)")
OF = re.compile(r"(\d[\d,]*)\s+of\s+(\d[\d,]*)")


def events(s):
    s = str(s or "")
    m = FRAC.search(s) or OF.search(s)
    if not m:
        return None
    e, t = int(m.group(1).replace(",", "")), int(m.group(2).replace(",", ""))
    return {"events": e, "total": t} if 0 <= e <= t and t > 0 else None


MEASURES = [
    (r"^(adjusted\s+)?hazard ratio|^a?hr\b", "HR"), (r"^(adjusted\s+)?odds ratio|^a?or\b|common or", "OR"),
    (r"^(adjusted\s+)?(relative risk|risk ratio)|^a?rr\b", "RR"),
    (r"risk difference|absolute (risk )?difference|^rd\b|^ard\b|percentage[- ]point", "RD"),
    (r"median difference", "Median diff"), (r"mean difference|^md\b|^difference", "MD"),
]


def measure(s):
    t = str(s or "").strip().lower()
    if not t or t in ("not reported", "—", "-", "n/a", "na", "none"):
        return ""
    for rx, name in MEASURES:
        if re.search(rx, t):
            return name
    return str(s).strip()[:24]


def is_ratio(m):
    return m in ("HR", "OR", "RR")


def computed_rr(a, b):
    """RR of arm a vs arm b with a Katz log CI; None when not computable."""
    if not a or not b or not a["events"] or not b["events"] or a["events"] == a["total"] and b["events"] == b["total"]:
        return None
    pa, pb = a["events"] / a["total"], b["events"] / b["total"]
    r = pa / pb
    var = 1 / a["events"] - 1 / a["total"] + 1 / b["events"] - 1 / b["total"]
    se = math.sqrt(max(var, 0))
    return {"value": round(r, 3), "ci": [round(r * math.exp(-1.96 * se), 3), round(r * math.exp(1.96 * se), 3)]}


# ---------------------------------------------------------------- ESBICM text cleanup
def clean_pdf_text(text):
    """PDF-extracted ESBICM bullets -> markdown list."""
    t = str(text or "").replace("\r", "")
    out = []
    for chunk in re.split(r"(?:^|\n)\s*•\s*\n?", t):
        if not chunk.strip():
            continue
        parts = re.split(r"\n\s*\n?\s*o\s+", chunk)
        for i, p in enumerate(parts):
            p = re.sub(r"\s*\n\s*", " ", p).strip()
            p = re.sub(r"(\w)- (?=[a-z])", r"\1-", p)
            p = re.sub(r"\s{2,}", " ", p)
            if not p:
                continue
            m = re.match(r"^([A-Z][^:.]{1,60}):\s+(.*)$", p)
            if m:
                p = "**" + m.group(1) + ":** " + m.group(2)
            out.append(("  - " if i else "- ") + p)
    return "\n".join(out)


def esbicm_section(e, heading):
    for s in e.get("sections", []):
        if s.get("heading", "").lower().startswith(heading.lower()):
            return s.get("content", "")
    return ""


def esbicm_labelled(text, label):
    """Text after 'Label:' in a cleaned ESBICM section, up to the next bold label."""
    md = clean_pdf_text(text)
    m = re.search(r"\*\*" + label + r"[^*]*:\*\*\s*(.*?)(?=\n- \*\*|\n  - \*\*|$)", md, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def esbicm_pico(e):
    q = re.sub(r"\s+", " ", esbicm_section(e, "The Clinical Question").replace("•", "")).strip()
    out = {}
    for key, tag in (("population", "Population"), ("intervention", "Intervention"),
                     ("comparison", "Comparison"), ("outcome", "Outcome")):
        pass
    # "In X (Population), does Y (Intervention) compared to Z (Comparison) affect W (Outcome)?"
    m = re.search(r"In (.+?) \(Population\),?\s*(?:does|do|is|are|can|would|will)?\s*(.+?) \(Intervention\),?\s*(?:compared (?:to|with)\s*)?(.+?) \(Comparison\),?\s*(.+?) \(Outcome\)", q)
    if m:
        out = {"population": m.group(1).strip(), "intervention": m.group(2).strip(),
               "comparison": m.group(3).strip(), "outcome": re.sub(r"^(affect|improve|reduce|change|alter|lower|increase)\s+", "", m.group(4).strip())}
    return out, q


def esbicm_n(e):
    n = to_int(e.get("sample_size"))
    if n:
        return n
    kr = re.sub(r"\s+", " ", esbicm_section(e, "Key Results"))
    m = re.search(r"(\d[\d,]{1,6})\s+(?:patients|participants|adults|children|infants|women|subjects|neonates)\s+(?:were|was)\s+(?:randomi[sz]ed|enrolled|included|analy[sz]ed)", kr) \
        or re.search(r"(?:randomi[sz]ed|enrolled|included)\s+(\d[\d,]{1,6})\s+(?:patients|participants)", kr) \
        or re.search(r"(\d[\d,]{1,6})\s+(?:patients|participants)", kr)
    return to_int(m.group(1)) if m else None


# ---------------------------------------------------------------- loading
def load_esbicm():
    recs = {}
    for f in sorted(glob.glob(os.path.join(ESBICM_TRIALS_DIR, "*", "*", "*.json"))):
        with open(f, encoding="utf-8") as fh:
            e = json.load(fh)
        if e.get("doc_type") == "esbicm_trial":
            recs[e["slug"]] = e
    return recs


def load_condensed():
    files = []
    for f in sorted(glob.glob(os.path.join(CONDENSED_TRIALS_DIR, "*", "*.json"))):
        with open(f, encoding="utf-8") as fh:
            k = json.load(fh)
        rel = os.path.relpath(f, CONDENSED_TRIALS_DIR).replace(os.sep, "/")
        files.append((rel[:-5], k, os.path.getsize(f)))
    groups = {}
    for ref, k, size in files:
        key = bare_doi(k.get("doi")) or "name:" + norm(k.get("id"))
        groups.setdefault(key, []).append((ref, k, size))
    out = {}
    for key, items in groups.items():
        items.sort(key=lambda x: -x[2])
        out[key] = {"key": key, "primary": items[0][1], "refs": [r for r, _, _ in items],
                    "systems": [r.split("/")[0] for r, _, _ in items]}
    return out


def load_curation():
    cur = {"merge": {}, "doi": {}, "id": {}, "patch": {}, "exclude": {}, "duplicate": {}, "group_alias": {}}
    if not os.path.isdir(TRIALS_CURATION_DIR):
        return cur
    for f in sorted(glob.glob(os.path.join(TRIALS_CURATION_DIR, "*.json"))):
        with open(f, encoding="utf-8") as fh:
            d = json.load(fh)
        for k in ("merge", "doi", "id", "exclude", "duplicate", "group_alias"):
            cur[k].update(d.get(k, {}))
        for tid, patch in d.get("patch", {}).items():
            cur["patch"][tid] = deep_merge(cur["patch"].get(tid, {}), patch)
    return cur


def deep_merge(a, b):
    a = copy.deepcopy(a)
    for k, v in b.items():
        if isinstance(v, dict) and isinstance(a.get(k), dict):
            a[k] = deep_merge(a[k], v)
        else:
            a[k] = copy.deepcopy(v)
    return a


# ---------------------------------------------------------------- matching
def esbicm_names(e):
    toc = e.get("toc_name", "")
    names = {norm(toc), norm(re.sub(r"\(.*?\)|\bet al\.?|\b(19|20)\d\d\b", "", toc))}
    for inner in re.findall(r"\((.*?)\)", toc):
        if not re.match(r"^\d{4}$", inner.strip()):
            names.add(norm(inner))
    names.add(norm(e.get("trial_name", "").split(":")[0]))
    return {n for n in names if len(n) >= 2}


def condensed_names(g):
    k = g["primary"]
    names = {norm(k.get("id")), norm(re.split(r"\s+[—–-]\s+", k.get("trial_name", ""))[0]),
             norm(re.sub(r"\b(19|20)\d\d\b", "", re.split(r"\s+[—–-]\s+", k.get("trial_name", ""))[0]))}
    return {n for n in names if len(n) >= 2}


def match(esb, cond, cur):
    by_doi = {g["key"]: g for g in cond.values() if not g["key"].startswith("name:")}
    by_name = {}
    for g in cond.values():
        for n in condensed_names(g):
            by_name.setdefault(n, []).append(g)
    pairs, notes = {}, []
    for slug, e in esb.items():
        forced = cur["merge"].get(slug)
        if forced is not None:
            if forced and forced != "none":
                pairs[slug] = cond[forced]["key"] if forced in cond else forced
            continue
        y = to_int(e.get("year"))
        cands = []
        for n in esbicm_names(e):
            for g in by_name.get(n, []):
                gy = to_int(g["primary"].get("year"))
                if not y or not gy or abs(gy - y) <= 1:
                    cands.append(g["key"])
        d = bare_doi(e.get("doi"))
        dg = by_doi.get(d)
        cands = list(dict.fromkeys(cands))
        if len(cands) == 1:
            pairs[slug] = cands[0]
            if dg and dg["key"] != cands[0]:
                notes.append({"esbicm": slug, "issue": "name match but ESBICM DOI points at another condensed trial",
                              "name_match": cands[0], "doi_match": dg["key"]})
        elif len(cands) > 1:
            pick = dg["key"] if dg and dg["key"] in cands else None
            notes.append({"esbicm": slug, "issue": "several name matches", "candidates": cands, "picked": pick})
            if pick:
                pairs[slug] = pick
        elif dg:
            pairs[slug] = dg["key"]
            notes.append({"esbicm": slug, "issue": "DOI match only (names differ)", "condensed": dg["refs"],
                          "esbicm_name": e.get("toc_name"), "condensed_name": dg["primary"].get("id")})
    taken = {}
    for slug, key in pairs.items():
        taken.setdefault(key, []).append(slug)
    for key, slugs in taken.items():
        if len(slugs) > 1:
            notes.append({"issue": "one condensed trial matched by several ESBICM trials", "condensed": key, "esbicm": slugs})
    return pairs, notes


# ---------------------------------------------------------------- building
def area_for(e, g):
    if e:
        a = ESBICM_AREA.get(e.get("specialty"))
        if a:
            return a
    if g:
        k = g["primary"]
        system, sub = g["systems"][0], str(k.get("subtopic") or "")
        for sysname, rx, area in CONDENSED_SUB_AREA:
            if (sysname is None or sysname == system) and re.search(rx, sub, re.I):
                return area
        return CONDENSED_AREA.get(system, "General ICU")
    return "General ICU"


def system_for(area, subtopic):
    for rx, sysname in SUB_SYSTEM:
        if re.search(rx, subtopic or "", re.I) and area in ("Nutrition & Metabolic", "GI & Liver"):
            return sysname
    return AREAS[area]


def split_name(trial_name):
    t = str(trial_name or "")
    m = re.match(r"^(.*?)\s+[—–]\s+(.*?)(?:\s*\((\d{4})\))?\s*$", t) or re.match(r"^(.*?):\s+(.*?)(?:\s*\((\d{4})\))?\s*$", t)
    if m:
        return m.group(1).strip(), m.group(2).strip()
    return t.strip(), ""


def result_from(cat):
    c = str(cat or "").lower()
    if "mixed" in c:
        return "mixed"
    if "harm" in c:
        return "harm"
    if c.startswith("positive"):
        return "positive"
    if c.startswith("negative/neutral") or c.startswith("neutral") or c.startswith("negative"):
        return "neutral"
    return "neutral"


def outcomes_from_condensed(k):
    rows = ((k.get("sections") or {}).get("results") or {}).get("outcomes_table") or []
    out = []
    for i, r in enumerate(rows):
        name = str(r.get("outcome", "")).strip()
        if not name:
            continue
        role = "primary" if ("primary" in name.lower() or (i == 0 and not any("primary" in str(x.get("outcome", "")).lower() for x in rows))) else "secondary"
        if re.search(r"adverse|safety|bleed|haemorrhage|hemorrhage|infection|complication|hypophosph|arrhythm|serious", name, re.I) and role != "primary":
            role = "safety"
        m = measure(r.get("effect_measure"))
        v = num(r.get("effect_value"))
        ci = ci_pair(r.get("ci_95"))
        o = {"name": re.sub(r"\s*\((primary[^)]*)\)", "", name, flags=re.I).strip() or name, "role": role,
             "a": dict(events(r.get("group_a")) or {}, text=str(r.get("group_a", "")).strip()),
             "b": dict(events(r.get("group_b")) or {}, text=str(r.get("group_b", "")).strip()),
             "effect": {"measure": m, "value": v, "ci": ci, "p": str(r.get("p_value", "")).strip().lstrip("Pp= ").strip() or "",
                        "text": " ".join(x for x in (str(r.get("effect_measure", "")), str(r.get("effect_value", "")), str(r.get("ci_95", ""))) if x and x not in ("—", "Not reported"))},
             "note": str(r.get("note", "")).strip()}
        if "adjusted" in name.lower():
            o["adjusted"] = True
        for arm in ("a", "b"):
            if o[arm]["text"] in ("—", "-", ""):
                o[arm]["text"] = ""
        if o["effect"]["p"] in ("—", "-"):
            o["effect"]["p"] = ""
        out.append(o)
    return out


def md_list(items):
    return "\n".join("- " + str(x) for x in items if x)


def sections_from_condensed(k):
    S = k.get("sections") or {}
    out = []
    bg = S.get("background") or {}
    if bg:
        out.append({"key": "background", "heading": "Background", "md": "\n\n".join(
            f"**{lab}.** {bg[key]}" for key, lab in (("existing_knowledge", "What was known"), ("knowledge_gap", "Gap"), ("hypothesis", "Hypothesis")) if bg.get(key))})
    me = S.get("methods") or {}
    if me:
        pop = me.get("population") or {}
        parts = []
        for key, lab in (("design", "Design"), ("setting", "Setting")):
            if me.get(key):
                parts.append(f"**{lab}:** {me[key]}")
        if isinstance(pop, dict):
            if pop.get("inclusion"):
                parts.append("**Inclusion**\n" + md_list(pop["inclusion"]))
            if pop.get("exclusion"):
                parts.append("**Exclusion**\n" + md_list(pop["exclusion"]))
        elif pop:
            parts.append(f"**Population:** {pop}")
        for key, lab in (("intervention", "Intervention"), ("comparison", "Comparison"), ("blinding", "Blinding"),
                         ("sample_size_power", "Sample size & power"), ("primary_outcome", "Primary outcome")):
            if me.get(key):
                parts.append(f"**{lab}:** {me[key]}")
        if me.get("secondary_outcomes"):
            parts.append("**Secondary outcomes**\n" + md_list(me["secondary_outcomes"]))
        if me.get("follow_up"):
            parts.append(f"**Follow-up:** {me['follow_up']}")
        out.append({"key": "methods", "heading": "Methods", "md": "\n\n".join(parts)})
    res = S.get("results") or {}
    if res.get("headline_bullets"):
        out.append({"key": "results", "heading": "Key results", "md": md_list(res["headline_bullets"])})
    if res.get("subgroup_table"):
        rows = res["subgroup_table"]
        if isinstance(rows, list) and rows and isinstance(rows[0], dict):
            cols = list(rows[0].keys())
            md = "| " + " | ".join(c.replace("_", " ") for c in cols) + " |\n|" + "---|" * len(cols) + "\n"
            md += "\n".join("| " + " | ".join(str(r.get(c, "")).replace("|", "/") for c in cols) + " |" for r in rows)
            out.append({"key": "subgroups", "heading": "Subgroups", "md": md})
    if S.get("safety"):
        out.append({"key": "safety", "heading": "Safety", "md": md_list(S["safety"]) if isinstance(S["safety"], list) else str(S["safety"])})
    for key, heading in (("internal_validity", "Internal validity"), ("external_validity", "External validity")):
        v = S.get(key) or {}
        if v:
            md = "\n".join(f"- **{d.get('domain', '')}:** {d.get('notes', '')}" for d in v.get("domains", []))
            if v.get("verdict"):
                md += f"\n\n**Verdict:** {v['verdict']}"
            out.append({"key": key, "heading": heading, "md": md.strip()})
    if S.get("strengths") or S.get("limitations"):
        out.append({"key": "strengths_limitations", "heading": "Strengths and limitations",
                    "md": ("**Strengths**\n" + md_list(S.get("strengths") or []) + "\n\n**Limitations**\n" + md_list(S.get("limitations") or [])).strip()})
    if S.get("authors_conclusion"):
        out.append({"key": "conclusion", "heading": "Authors' conclusion", "md": str(S["authors_conclusion"])})
    cont = S.get("controversies") or []
    if cont:
        out.append({"key": "controversies", "heading": "Controversies", "md": "\n".join(
            f"- **{c.get('topic', '')}:** {c.get('notes', '')}" if isinstance(c, dict) else f"- {c}" for c in cont)})
    if S.get("unresolved_questions"):
        out.append({"key": "unresolved", "heading": "Unresolved questions", "md": md_list(S["unresolved_questions"])})
    return [s for s in out if s["md"].strip()]


ESBICM_SKIP = ("publication details", "keywords", "external links", "the clinical question")
ESBICM_KEYS = {"background and rationale": "background", "study design and methods": "methods", "key results": "results",
               "medical statistics": "statistics", "strengths of the study": "strengths", "limitations and weaknesses": "limitations",
               "conclusion of the authors": "conclusion", "to summarize": "summary", "context and related studies": "context",
               "unresolved questions & future directions": "unresolved", "framework for critical appraisal": "appraisal"}


def sections_from_esbicm(e):
    out = []
    for s in e.get("sections", []):
        h = s.get("heading", "")
        if h.lower() in ESBICM_SKIP:
            continue
        md = clean_pdf_text(s.get("content", ""))
        if md:
            out.append({"key": ESBICM_KEYS.get(h.lower(), slugify(h)), "heading": h, "md": md})
    return out


def build(esb, cond, cur):
    for src, dst in cur["group_alias"].items():  # fold a mislabelled condensed group into another
        if src in cond and dst in cond:
            cond[dst]["refs"] += cond[src]["refs"]
            cond[dst]["systems"] += cond[src]["systems"]
            del cond[src]
    dropped = {s: cur["exclude"][s] for s in cur["exclude"] if s in esb}
    dups = {s: t for s, t in cur["duplicate"].items() if s in esb}
    esb = {s: e for s, e in esb.items() if s not in dropped and s not in dups}
    pairs, notes = match(esb, cond, cur)
    notes += [{"esbicm": s, "issue": "excluded", "reason": r} for s, r in dropped.items()]
    used_groups = set(pairs.values())
    records, ids = [], set()

    def new_id(base, year):
        i = cur["id"].get(base) or slugify(base) or "trial"
        if i in ids:
            i = f"{i}-{year}" if year and f"{i}-{year}" not in ids else i
        n = 2
        while i in ids:
            i, n = f"{slugify(base)}-{n}", n + 1
        ids.add(i)
        return i

    units = [(slug, esb[slug], cond.get(pairs.get(slug))) for slug in sorted(esb)]
    units += [(None, None, g) for key, g in sorted(cond.items()) if key not in used_groups]
    for slug, e, g in units:
        k = g["primary"] if g else {}
        S = k.get("sections") or {}
        acr_c, title_c = split_name(k.get("trial_name")) if k else ("", "")
        acr_e, title_e = split_name(e.get("trial_name")) if e else ("", "")
        acronym = (re.sub(r"\s*\(\d{4}\)$", "", acr_c) if k else "") or (e.get("toc_name") if e else "") or acr_e
        if e and k and len(acronym) > 40:
            acronym = e.get("toc_name")
        year = to_int(k.get("year")) or to_int(e.get("year") if e else None)
        title = re.sub(r"\s*\((19|20)\d\d\)$", "", title_c) if title_c else ((e.get("trial_title") if e else "") or title_e or acronym)
        title = re.sub(r"(\w)- (\w)", r"\1-\2", re.sub(r"\s+", " ", title)).strip().rstrip(".")
        tid = (cur["id"].get(slug) or slug) if slug else new_id(k.get("id") or acronym, year)
        if slug:
            ids.add(tid)
        area = area_for(e, g)
        subtopic = re.sub(r"^\d+\.\s*", "", str(k.get("subtopic") or "")).strip()
        if not subtopic and e and e.get("subtopic") not in ("", "General", None):
            subtopic = e["subtopic"]
        doi_c, doi_e = bare_doi(k.get("doi")), bare_doi(e.get("doi") if e else "")
        doi = cur["doi"].get(tid) or doi_c or doi_e
        reg = str(k.get("registration") or "").strip()
        if not reg:
            m = re.search(r"\b(NCT\d{8}|ISRCTN\d{8}|ACTRN\d{14}|CTRI/\d{4}/\d+/\d+|EudraCT\s*\d{4}-\d{6}-\d{2})\b", json.dumps(k) + json.dumps(e or {}))
            reg = m.group(1) if m else ""
        conflicts = []
        if doi_c and doi_e and doi_c != doi_e:
            conflicts.append({"field": "citation.doi", "condensed": doi_c, "esbicm": doi_e})

        # design
        ttype_c = str(k.get("trial_type") or "")
        dtype = "RCT"
        blob = (ttype_c + " " + json.dumps((S.get("methods") or {}).get("design", "")) + " " + (esbicm_section(e, "Study Design") if e else "")).lower()
        if re.search(r"meta-analys", ttype_c.lower()) or (e and e.get("trial_type") == "Meta-analysis" and not k):
            dtype = "Meta-analysis"
        elif re.search(r"cluster", blob):
            dtype = "Cluster RCT"
        elif re.search(r"randomi[sz]", blob) or ttype_c.upper().startswith("RCT"):
            dtype = "RCT"
        elif re.search(r"observational|cohort|registry|before-and-after|case series", blob):
            dtype = "Observational"
        if e and e.get("trial_type") == "Observational" and dtype in ("RCT", "Cluster RCT"):
            conflicts.append({"field": "design.type", "esbicm": "Observational", "resolved": dtype})
        features = [f for f in ("multicentre", "single-centre", "open-label", "double-blind", "pragmatic", "non-inferiority",
                                "factorial", "crossover", "adaptive", "stopped early", "placebo-controlled")
                    if re.search(f.replace("centre", "cent(re|er)").replace("-", "[- ]?"), blob)]
        n_c, n_e = to_int(k.get("sample_size")), (esbicm_n(e) if e else None)
        n = n_c or n_e

        # pico
        pico = dict(k.get("pico") or {})
        pico_q = ""
        if e:
            pe, pico_q = esbicm_pico(e)
            for f2 in ("population", "intervention", "comparison", "outcome"):
                if not pico.get(f2) and pe.get(f2):
                    pico[f2] = pe[f2]
            sp = next((s.get("pico") for s in e.get("sections", []) if s.get("pico")), {}) or {}
            for f2 in ("population", "intervention", "comparison", "outcome"):
                if not pico.get(f2) and sp.get(f2) and f2 != "outcome":
                    pico[f2] = sp[f2]

        # verdict
        cbl = S.get("clinical_bottom_line") or {}
        qr = S.get("quick_recall") or {}
        result = result_from(k.get("result_category") if k else (e or {}).get("result_category"))
        summ = esbicm_section(e, "To Summarize") if e else ""
        verdict = {
            "result": result, "label": RESULT_LABEL[result],
            "one_liner": k.get("one_liner") or (e or {}).get("one_liner", ""),
            "bottom_line": cbl.get("verdict") or (esbicm_labelled(summ, "Impact on Current Practice") if summ else ""),
            "applies_to": cbl.get("applies_to") or (esbicm_labelled(summ, "Patient Selection") if summ else ""),
            "does_not_mean": [cbl["does_not_mean"]] if isinstance(cbl.get("does_not_mean"), str) and cbl.get("does_not_mean")
                             else list(cbl.get("does_not_mean") or []) or ([x for x in [esbicm_labelled(summ, "What This Trial Does NOT Mean")] if x] if summ else []),
            "caveats": list(cbl.get("implementation_caveats") or []) or ([x for x in [esbicm_labelled(summ, "Implementation Caveats")] if x] if summ else []),
            "takeaway": qr.get("one_line_takeaway", ""),
            "authors_conclusion": S.get("authors_conclusion") or (re.sub(r"^- ", "", clean_pdf_text(esbicm_section(e, "Conclusion of the Authors"))) if e else ""),
        }
        if k and e and result_from(e.get("result_category")) != result and e.get("result_category") not in ("Negative/Neutral",):
            conflicts.append({"field": "verdict.result", "condensed": k.get("result_category"), "esbicm": e.get("result_category")})

        outcomes = outcomes_from_condensed(k) if k else []
        if e and not outcomes:
            p = ((e.get("key_stats") or {}).get("p_value") or "")
            outcomes = [{"name": pico.get("outcome") or "Primary outcome", "role": "primary", "a": {"text": ""}, "b": {"text": ""},
                         "effect": {"measure": "", "value": None, "ci": None, "p": str(p), "text": ""}, "note": "", "_auto": True}]

        appraisal = {}
        ca = S.get("critical_appraisal") or {}
        if k:
            appraisal = {"rating": ca.get("rating", ""), "summary": ca.get("summary", ""),
                         "internal_validity": (S.get("internal_validity") or {}).get("verdict", ""),
                         "external_validity": (S.get("external_validity") or {}).get("verdict", ""),
                         "strengths": S.get("strengths") or [], "limitations": S.get("limitations") or []}
        elif e:
            appraisal = {"rating": "", "summary": "", "internal_validity": "", "external_validity": "",
                         "strengths": [x[2:] for x in clean_pdf_text(esbicm_section(e, "Strengths")).split("\n") if x.startswith("- ")],
                         "limitations": [x[2:] for x in clean_pdf_text(esbicm_section(e, "Limitations")).split("\n") if x.startswith("- ")]}

        related = [{"name": r.get("trial", ""), "relation": r.get("relation", "")} for r in (S.get("context_related_trials") or []) if isinstance(r, dict)]
        rec = {
            "schema": SCHEMA, "id": tid, "acronym": acronym, "title": title, "year": year,
            "citation": {"text": k.get("citation") or (e or {}).get("citation", ""), "journal": k.get("journal") or (e or {}).get("journal", ""),
                         "first_author": (e or {}).get("primary_author", ""), "doi": doi, "registration": reg, "funding": (e or {}).get("funding", "")},
            "taxonomy": {"area": area, "system": system_for(area, subtopic), "subtopic": subtopic,
                         "tags": list(dict.fromkeys([x for x in (k.get("keywords") or (e or {}).get("keywords") or []) if x])),
                         "source_labels": {"esbicm": [x for x in ((e or {}).get("specialty"), (e or {}).get("subtopic")) if x],
                                           "condensed": sorted(set(g["systems"])) if g else []}},
            "legacy": {"esbicm_slug": slug or "", "esbicm_aliases": [], "condensed": g["refs"] if g else []},
            "design": {"type": dtype, "label": ttype_c or (e or {}).get("trial_type", ""), "features": features, "n": n,
                       "evidence_level": k.get("evidence_level") or "",
                       "setting": (S.get("methods") or {}).get("setting", ""), "follow_up": (S.get("methods") or {}).get("follow_up", "")},
            "pico": pico, "pico_question": pico_q,
            "arms": [{"id": "a", "label": "Intervention", "detail": pico.get("intervention", ""), "n": None},
                     {"id": "b", "label": "Control", "detail": pico.get("comparison", ""), "n": None}],
            "verdict": verdict, "outcomes": outcomes, "appraisal": appraisal,
            "context": {"related": related, "unresolved": list(S.get("unresolved_questions") or [])},
            "recall": {"numbers": list(qr.get("numbers_to_remember") or []), "takeaway": qr.get("one_line_takeaway", "")},
            "sections": sections_from_condensed(k) if k else sections_from_esbicm(e),
            "provenance": {"sources": [s for s, x in (("condensed", k), ("esbicm", e)) if x], "conflicts": conflicts, "curated": False,
                           "check": "source", "pmid": "", "note": ""},
        }
        if n_c and n_e and abs(n_c - n_e) > max(5, 0.05 * n_c):
            conflicts.append({"field": "design.n", "condensed": n_c, "esbicm": n_e})
        patch = cur["patch"].get(tid)
        if patch:
            rec = apply_patch(rec, patch)
        finish(rec)
        records.append(rec)

    by_slug = {r["legacy"]["esbicm_slug"]: r for r in records if r["legacy"]["esbicm_slug"]}
    by_id = {r["id"]: r for r in records}
    for s, target in dups.items():
        r = by_slug.get(target) or by_id.get(target)
        if r:
            r["legacy"].setdefault("esbicm_aliases", []).append(s)
    # related trial ids
    lookup = {}
    for r in records:
        for nm in {norm(r["acronym"]), norm(r["id"])}:
            lookup.setdefault(nm, r["id"])
    for r in records:
        for rel in r["context"]["related"]:
            rid = lookup.get(norm(rel["name"])) or lookup.get(norm(re.sub(r"\(.*?\)|\b(19|20)\d\d\b", "", rel["name"])))
            if rid and rid != r["id"]:
                rel["id"] = rid
    return records, notes


def apply_patch(rec, patch):
    patch = copy.deepcopy(patch)
    outs = patch.pop("outcomes", None)
    # shorthands that edit the two arms in place (a deep merge would replace the whole list)
    for key, field in (("arm_labels", "label"), ("arm_n", "n"), ("arm_detail", "detail")):
        for arm, val in zip(rec["arms"], patch.pop(key, None) or []):
            if val is not None:
                arm[field] = val
    drop = set(patch.pop("drop_sections", None) or [])
    if drop:
        rec["sections"] = [s for s in rec["sections"] if s["key"] not in drop]
    area_changed = "area" in (patch.get("taxonomy") or {}) and "system" not in patch["taxonomy"]
    rec = deep_merge(rec, patch)
    if area_changed:
        rec["taxonomy"]["system"] = system_for(rec["taxonomy"]["area"], rec["taxonomy"]["subtopic"])
    if outs is not None:
        if isinstance(outs, dict):  # {"<index>": partial} edits existing rows
            for i, part in outs.items():
                i = int(i)
                if i < len(rec["outcomes"]):
                    rec["outcomes"][i] = deep_merge(rec["outcomes"][i], part)
                else:
                    rec["outcomes"].append(part)
        else:
            rec["outcomes"] = outs
    rec["provenance"]["curated"] = True
    return rec


def finish(rec):
    """Normalise outcome shape and derive the plotted effect (pip) per outcome."""
    rec["verdict"]["label"] = RESULT_LABEL.get(rec["verdict"]["result"], "Neutral")
    rec["status"] = STATUS_OF_CHECK.get(rec["provenance"].get("check", "source"), "draft")
    for o in rec["outcomes"]:
        o.pop("_auto", None)
        o.setdefault("a", {})
        o.setdefault("b", {})
        o.setdefault("effect", {})
        for arm in ("a", "b"):
            ev = events(o[arm].get("text")) if not o[arm].get("total") else None
            if ev:
                o[arm].update(ev)
            if o[arm].get("total") and o[arm].get("events") is not None:
                o[arm]["pct"] = round(100 * o[arm]["events"] / o[arm]["total"], 1)
        eff = o["effect"]
        eff.setdefault("measure", "")
        eff.setdefault("value", None)
        eff.setdefault("ci", None)
        eff.setdefault("p", "")
        plot = None
        reported_ok = is_ratio(eff.get("measure")) and eff.get("value") and eff.get("ci") and eff["ci"][0] > 0
        if o.get("prefer_reported") and reported_ok:
            # curated opt-in: an adjusted / time-to-event ratio is plotted instead of the crude RR
            plot = {"measure": eff["measure"], "value": eff["value"], "ci": eff["ci"], "source": "reported"}
        if not plot and o["a"].get("total") and o["b"].get("total"):
            c = computed_rr(o["a"], o["b"])
            if c:
                plot = {"measure": "RR", "value": c["value"], "ci": c["ci"], "source": "computed"}
        if not plot and is_ratio(eff.get("measure")) and eff.get("value") and eff.get("ci") and eff["ci"][0] > 0:
            plot = {"measure": eff["measure"], "value": eff["value"], "ci": eff["ci"], "source": "reported"}
        o["plot"] = plot
    for arm in rec["arms"]:
        if not arm.get("n"):
            prim = next((o for o in rec["outcomes"] if o["role"] == "primary"), None)
            if prim and prim.get(arm["id"], {}).get("total"):
                arm["n"] = prim[arm["id"]]["total"]
    return rec


def primary_of(rec):
    prim = [o for o in rec["outcomes"] if o.get("role") == "primary"]
    return next((o for o in prim if not o.get("adjusted")), prim[0] if prim else None)


def index_row(rec):
    p = primary_of(rec)
    pip = None
    if p and p.get("plot"):
        pip = {"m": p["plot"]["measure"], "v": p["plot"]["value"], "lo": p["plot"]["ci"][0], "hi": p["plot"]["ci"][1], "src": p["plot"]["source"]}
    return {
        "id": rec["id"], "acronym": rec["acronym"], "title": rec["title"], "year": rec["year"] or 0,
        "area": rec["taxonomy"]["area"], "system": rec["taxonomy"]["system"], "subtopic": rec["taxonomy"]["subtopic"],
        "result": rec["verdict"]["result"], "n": rec["design"]["n"], "type": rec["design"]["type"],
        "one_liner": rec["verdict"]["one_liner"], "kw": " ".join(rec["taxonomy"]["tags"]),
        "arms": [a["label"] for a in rec["arms"]], "pip": pip,
        "path": f"{slugify(rec['taxonomy']['area'])}/{rec['id']}.json",
        "esbicm": [x for x in [rec["legacy"]["esbicm_slug"]] + rec["legacy"].get("esbicm_aliases", []) if x], "cond": rec["legacy"]["condensed"],
        "src": rec["provenance"]["sources"], "check": rec["provenance"].get("check", "source"),
        "status": rec["status"],
    }


# ---------------------------------------------------------------- report & digests
def coverage(records, notes):
    c = lambda f: sum(1 for r in records if f(r))
    prim = lambda r: primary_of(r)
    return {
        "trials": len(records),
        "sources": {"both": c(lambda r: len(r["provenance"]["sources"]) == 2), "condensed_only": c(lambda r: r["provenance"]["sources"] == ["condensed"]),
                    "esbicm_only": c(lambda r: r["provenance"]["sources"] == ["esbicm"])},
        "curated": c(lambda r: r["provenance"]["curated"]),
        "with_n": c(lambda r: r["design"]["n"]),
        "pico_complete": c(lambda r: all(r["pico"].get(f) for f in ("population", "intervention", "comparison", "outcome"))),
        "arms_labelled": c(lambda r: r["arms"][0]["label"] != "Intervention"),
        "primary_with_events": c(lambda r: prim(r) and prim(r)["a"].get("total") and prim(r)["b"].get("total")),
        "primary_plottable": c(lambda r: prim(r) and prim(r).get("plot")),
        "applies_to": c(lambda r: r["verdict"]["applies_to"]),
        "does_not_mean": c(lambda r: r["verdict"]["does_not_mean"]),
        "results": {k: c(lambda r, k=k: r["verdict"]["result"] == k) for k in RESULT_LABEL},
        "areas": {a: c(lambda r, a=a: r["taxonomy"]["area"] == a) for a in AREAS},
        "with_conflicts": c(lambda r: r["provenance"]["conflicts"]),
        "match_notes": len(notes),
    }


def digest(records, notes, kind):
    if kind == "conflicts":
        print(json.dumps(notes, indent=1, ensure_ascii=False))
        for r in records:
            if r["provenance"]["conflicts"]:
                print(r["id"], json.dumps(r["provenance"]["conflicts"], ensure_ascii=False))
        return
    for r in records:
        if kind == "arms" and r["provenance"]["sources"] != ["esbicm"]:
            if r["provenance"]["curated"] and r["arms"][0]["label"] != "Intervention":
                continue
            p = primary_of(r) or {}
            print(f"## {r['id']} | {r['acronym']} {r['year']} | {r['verdict']['result']}")
            print("I:", r["pico"].get("intervention", "")[:220])
            print("C:", r["pico"].get("comparison", "")[:220])
            print("P:", p.get("name", ""), "| a:", p.get("a", {}).get("text", ""), "| b:", p.get("b", {}).get("text", ""), "|", p.get("effect", {}).get("text", ""))
        elif kind == "esbicm" and r["provenance"]["sources"] == ["esbicm"]:
            if r["provenance"]["curated"]:
                continue
            e_res = next((s["md"] for s in r["sections"] if s["key"] == "results"), "")
            e_meth = next((s["md"] for s in r["sections"] if s["key"] == "methods"), "")
            meth = "\n".join(l for l in e_meth.split("\n") if re.match(r"^- \*\*(Design|Intervention|Control|Comparison|Population)", l) or l.startswith("  - **Inclusion"))
            print(f"## {r['id']} | {r['acronym']} {r['year']} | n={r['design']['n']} | {r['verdict']['result']} | p={primary_of(r)['effect']['p'] if primary_of(r) else ''}")
            print("Q:", r["pico_question"][:400])
            print(meth[:900])
            print("R:", e_res[:1100])
            print("1L:", r["verdict"]["one_liner"])


# ---------------------------------------------------------------- main
def validate_store():
    """Check the committed unified store (output_files/trials) without rebuilding it.
    Returns (errors, warnings, n_records). Errors fail the run (exit 1); warnings are advisory."""
    errs, warns = [], []
    idx_path = UNIFIED_TRIALS_INDEX_FILE
    if not os.path.exists(idx_path):
        return [f"index missing: {idx_path}"], warns, 0
    with open(idx_path, encoding="utf-8") as fh:
        rows = json.load(fh)
    if not isinstance(rows, list) or not rows:
        return ["index is not a non-empty list"], warns, 0
    roles_ok = {"primary", "secondary", "safety"}
    checks_ok = {"pubmed", "reviewed", "source"}
    ids, alias_owner, files = {}, {}, set()
    for row in rows:
        rid = row.get("id")
        if not rid or not isinstance(rid, str):
            errs.append(f"index row without id: {row.get('acronym')}")
            continue
        if rid in ids:
            errs.append(f"duplicate id in index: {rid}")
        ids[rid] = row
    for rid, row in ids.items():
        for kind in ("esbicm", "cond"):
            for a in row.get(kind) or []:
                if a in ids and a != rid:
                    errs.append(f"{rid}: {kind} alias '{a}' is also the id of another record")
                if (kind, a) in alias_owner and alias_owner[(kind, a)] != rid:
                    errs.append(f"{kind} alias '{a}' claimed by both {alias_owner[(kind, a)]} and {rid}")
                alias_owner[(kind, a)] = rid
    for rid, row in ids.items():
        rel = row.get("path") or ""
        path = os.path.join(UNIFIED_TRIALS_DIR, rel)
        files.add(os.path.normpath(path))
        if not os.path.exists(path):
            errs.append(f"{rid}: file missing ({rel})")
            continue
        try:
            with open(path, encoding="utf-8") as fh:
                rec = json.load(fh)
        except Exception as e:  # noqa: BLE001
            errs.append(f"{rid}: unreadable JSON ({e})")
            continue
        if rec.get("schema") != SCHEMA:
            errs.append(f"{rid}: schema is {rec.get('schema')!r}, expected {SCHEMA!r}")
        if rec.get("id") != rid:
            errs.append(f"{rid}: record id {rec.get('id')!r} differs from the index")
        for key in ("acronym", "title", "year", "taxonomy", "design", "arms", "verdict", "outcomes", "provenance", "citation"):
            if rec.get(key) in (None, "", [], {}):
                errs.append(f"{rid}: required field '{key}' is empty")
        if not isinstance(rec.get("year"), int):
            errs.append(f"{rid}: year is not an integer")
        if not (rec.get("taxonomy") or {}).get("area"):
            errs.append(f"{rid}: taxonomy.area is empty")
        v = rec.get("verdict") or {}
        if v.get("result") not in RESULT_LABEL:
            errs.append(f"{rid}: verdict.result {v.get('result')!r} is not one of {sorted(RESULT_LABEL)}")
        elif v.get("label") != RESULT_LABEL[v["result"]]:
            errs.append(f"{rid}: verdict.label {v.get('label')!r} does not match result {v['result']!r}")
        if not v.get("one_liner"):
            warns.append(f"{rid}: no verdict.one_liner")
        if len(rec.get("arms") or []) < 2 or any(not a.get("label") for a in rec.get("arms") or []):
            errs.append(f"{rid}: needs at least two labelled arms")
        prov = rec.get("provenance") or {}
        if prov.get("check") not in checks_ok:
            errs.append(f"{rid}: provenance.check {prov.get('check')!r} is not one of {sorted(checks_ok)}")
        if prov.get("check") == "pubmed" and not re.fullmatch(r"\d{5,9}", str(prov.get("pmid") or "")):
            errs.append(f"{rid}: provenance.check is pubmed but pmid {prov.get('pmid')!r} is not numeric")
        if prov.get("check") == "pubmed" and not (rec.get("citation") or {}).get("doi"):
            warns.append(f"{rid}: pubmed-checked record without a DOI")
        if rec.get("status") != STATUS_OF_CHECK.get(prov.get("check")):
            errs.append(f"{rid}: status {rec.get('status')!r} does not match provenance.check {prov.get('check')!r} (expected {STATUS_OF_CHECK.get(prov.get('check'))!r})")
        if row.get("result") != v.get("result") or row.get("check") != prov.get("check") or row.get("status") != rec.get("status"):
            errs.append(f"{rid}: index row (result/check/status) is out of date with the record")
        outs = rec.get("outcomes") or []
        if not any(o.get("role") == "primary" for o in outs):
            warns.append(f"{rid}: no primary outcome row")
        for n, o in enumerate(outs):
            tag = f"{rid} outcome {n} ({str(o.get('name', ''))[:30]})"
            if not o.get("name"):
                errs.append(f"{tag}: no name")
            if o.get("role") not in roles_ok:
                errs.append(f"{tag}: role {o.get('role')!r} is not one of {sorted(roles_ok)}")
            for arm in ("a", "b"):
                x = o.get(arm) or {}
                if x.get("events") is not None and x.get("total"):
                    if abs(100 * x["events"] / x["total"] - (x.get("pct") or 0)) > 0.11:
                        errs.append(f"{tag}: arm {arm} pct {x.get('pct')} does not match {x['events']}/{x['total']}")
            eff = o.get("effect") or {}
            plot = o.get("plot")
            if is_ratio(eff.get("measure")) and eff.get("value") and not eff.get("ci") and not plot:
                warns.append(f"{tag}: ratio {eff.get('measure')} {eff.get('value')} has no CI and no arm totals, so it cannot be plotted")
            if plot:
                lo, hi, val = plot["ci"][0], plot["ci"][1], plot["value"]
                if not (lo > 0 and lo <= val <= hi):
                    errs.append(f"{tag}: plot value {val} outside its CI [{lo}, {hi}]")
    for f in glob.glob(os.path.join(UNIFIED_TRIALS_DIR, "*", "*.json")):
        if os.path.normpath(f) not in files:
            errs.append(f"orphan file not in the index: {os.path.relpath(f, UNIFIED_TRIALS_DIR)}")
    return errs, warns, len(ids)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true", help="build and report, write nothing")
    ap.add_argument("--digest", choices=["esbicm", "arms", "conflicts"], help="print a curation worksheet and exit")
    ap.add_argument("--validate", action="store_true",
                    help="schema-check the committed store (fields, enums, ids, aliases, plots) and exit; non-zero on errors")
    args = ap.parse_args()

    if args.validate:
        errs, warns, n = validate_store()
        for w in warns:
            print("WARN ", w)
        for e in errs:
            print("ERROR", e)
        print(f"validated {n} records: {len(errs)} error(s), {len(warns)} warning(s)")
        return 1 if errs else 0

    esb, cond, cur = load_esbicm(), load_condensed(), load_curation()
    records, notes = build(esb, cond, cur)
    if args.digest:
        digest(records, notes, args.digest)
        return 0
    rep = coverage(records, notes)
    print(json.dumps(rep, indent=1))
    if args.dry_run:
        return 0

    rows = sorted((index_row(r) for r in records), key=lambda x: (-x["year"], x["acronym"].lower()))
    keep = set()
    written = 0
    for r, row in zip(records, [index_row(r) for r in records]):
        path = os.path.join(UNIFIED_TRIALS_DIR, row["path"])
        keep.add(os.path.normpath(path))
        old = None
        if os.path.exists(path):
            with open(path, encoding="utf-8") as fh:
                old = json.load(fh)
        if old != r:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            save_json_atomic(path, r)
            written += 1
    removed = 0
    for f in glob.glob(os.path.join(UNIFIED_TRIALS_DIR, "*", "*.json")):
        if os.path.normpath(f) not in keep:
            os.remove(f)
            removed += 1
    for d in glob.glob(os.path.join(UNIFIED_TRIALS_DIR, "*")):
        if os.path.isdir(d) and not os.listdir(d):
            shutil.rmtree(d)
    save_json_atomic(UNIFIED_TRIALS_INDEX_FILE, rows)
    save_json_atomic(os.path.join(UNIFIED_TRIALS_DIR, "_report.json"), {"coverage": rep, "match_notes": notes})
    print(f"wrote {written} trial files, removed {removed}, index rows {len(rows)} -> {UNIFIED_TRIALS_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
