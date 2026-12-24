#!/usr/bin/env python3
"""Draft and compare guideline bundles (stdlib only, no network).

    python guideline_tool.py draft saved.json <slug> "<System>" "<Subtopic>" "<source file.pdf>" <out dir>
        saved guideline summary (output_files/**/Guideline/*.json) -> <slug>.topic.md draft + empty <slug>.items.json.
        The draft copies the saved wording. It leaves the bottom line, key numbers and short titles for you to write.

    python guideline_tool.py compare <slug>.topic.md source.json|source.txt
        Proves nothing was lost or reworded. JSON (saved summary): every recommendation present once, same wording, strength and
        certainty. TXT (text of the PDF): every recommendation statement found word for word. Both: numbers on the page that the
        source does not contain are listed. Exit 0 = clean, 1 = differences to fix or explain.
"""
import json
import os
import re
import sys
import unicodedata

# "against" only when the advice itself is negative: "Avoid X", "should not", "suggest against"; not "use Y and avoid X"
AGAINST = re.compile(r"^\W*(?:(?:strongly |routinely )?(?:avoid|discourage)|do not|don't|never)\b|\bdo(?:es)? not (?:recommend|suggest|advise)\b|\b(?:recommend|suggest|advise)(?:s|ed|ing)?(?: \w+)? (?:against|not)\b"
                     r"|\bshould (?:\w+ )?not\b|\bnot (?:routinely |generally |probably )?(?:be (?:\w+ )?(?:used|performed|given|administered)|recommended|advised|advisable|indicated|suggested)\b|^against\b|\bis against\b", re.I)
# double negatives advise FOR something: "should not be denied / delayed / withheld", "should not differ"
POSITIVE = re.compile(r"\bshould not (?:be (?:denied|delayed|withheld)|delay|differ)\b", re.I)
NOT_BARE = re.compile(r"certainty|quality|level|evidence|statement|advice|opinion|consensus|agree|grade|class|\bLOE\b|report|recommendation|definition", re.I)
STRENGTH = {"strong": "Strong", "conditional": "Conditional", "weak": "Weak", "moderate": "Moderate", "expert opinion": "Best practice advice"}
CLS = {"Strong": "benefit", "Conditional": "mixed", "Weak": "mixed", "Moderate": "mixed"}
BG = {"Strong": "green", "Conditional": "amber", "Weak": "amber", "Moderate": "amber", "Best practice advice": "blue", "Ungraded": "grey-l"}
SPACES = {ord(c): " " for c in "\u202f\u00a0\u2009\u200a\u2002\u2003"}
DROP = {ord(c): None for c in "\u200b\u00ad\u2060\ufeff"}
# single words the saved summaries put in bold for emphasis: plain again, so bold is left for doses, thresholds and drugs
NOISE = re.compile(r"\*\*(critical(?:ly)?|absolute|significant(?:ly)?|(?:strongly )?recommend(?:ed|s)?|suggest(?:ed|s)?|emphasizes|essential|mortality|prognosis)\*\*", re.I)
NUM_TAIL = re.compile(r"((?:[<>≥≤] ?)?(?:\d[\d.]*[–—-])?)\*\*(\d[^*\n]*)\*\*((?:/[A-Za-z]+)*)")


def flat(s):
    """One line of dialect-safe text; list lines are joined with "; "."""
    if s is None:
        return ""
    if isinstance(s, dict):
        s = "; ".join("%s: %s" % (k.replace("_", " "), flat(v)) for k, v in s.items() if v)
    if isinstance(s, list):
        s = "; ".join(flat(x) for x in s)
    s = str(s).translate(SPACES).translate(DROP).replace("|", "/")
    out = ""
    for p in (re.sub(r"^\s*(?:[-*•]|#+)\s+", "", ln).strip() for ln in s.splitlines()):
        if p:
            out += (("" if not out else " " if re.search(r"[.:;!?]$", out) else "; ") + p)
    if out.count("**") % 2:                                        # a line that opens bold and never closes it
        out = out.replace("**", "")
    out = re.sub(r"(?<![*\\])\*(?!\*)", "\0", out.replace("**", "\1"))       # single stars: italics or a multiplication sign
    out = re.sub("\0([^\0\1]*?[A-Za-z][^\0\1]*?)\0", r"\1", out).replace("\0", "\\*").replace("\1", "**")
    s = NUM_TAIL.sub(r"**\1\2\3**", NOISE.sub(r"\1", re.sub(r"\s+", " ", out)))
    return s.replace("<", "\\<") if re.search(r"<[a-zA-Z/]", s) else s


def bullets(s):
    return "\n".join("- " + flat(x) for x in (s if isinstance(s, list) else str(s or "").splitlines()) if flat(x))


def grade(rec):
    lab = STRENGTH.get(str(rec.get("strength") or "").lower().replace("_", " ").strip(), "Ungraded")
    against = bool(AGAINST.search(POSITIVE.sub("", (rec.get("statement") or "").replace("*", "").split(";")[0])))
    cls = CLS.get(lab, "neutral")
    return ("harm" if against and lab == "Strong" else cls), lab + (", against" if against and lab in CLS else ""), lab


def certainty(g):
    """Second tag of a recommendation: 'certainty' is added only to a bare rating such as Moderate or 1A."""
    g = g.replace("_", " ").strip()
    return g[0].upper() + g[1:] + ("" if NOT_BARE.search(g) else " certainty")


def numbers_for(recs):
    """`meta:` label per recommendation: the guideline's own number when every one has a usable, unique one, else Item 1..n."""
    out = []
    for r in recs:
        i = str(r.get("rec_id") or "").strip()
        m = re.match(r"^(BPA|GPS|CQ|Statement)[ _-]?(\d[\w.-]*)$", i, re.I) or re.match(r"^()(?:R|REC)?[ _.-]?(\d[\w.-]*)$", i, re.I)
        if m:
            lab = {"statement": "Statement"}.get(m.group(1).lower(), m.group(1).upper()) or "Rec"
            out.append("%s %s" % (lab, m.group(2).replace("_", "-")))
        else:
            i = re.sub(r"[ _]+", "-", i)
            out.append("Rec " + i if re.match(r"^[0-9A-Z][0-9A-Za-z.-]{0,11}$", i) else "")
    ids = [re.sub(r"[^a-z0-9]+", "-", x.lower()) for x in out]
    if "" in out or len(set(ids)) != len(ids) or any(len(x.split(" ", 1)[1]) > 12 for x in out):
        return ["Item %d" % n for n in range(1, len(recs) + 1)], False
    return out, True


def sec_id(n, topic):
    w = re.sub(r"[^a-z0-9 ]", " ", unicodedata.normalize("NFKD", topic).lower()).split()
    return ("r%d-" % n + "-".join(w[:4]))[:40].rstrip("-")


def draft(path, slug, system, subtopic, source_file, outdir):
    d = json.load(open(path, encoding="utf-8"))
    blocks = [b for b in d.get("recommendation_blocks") or [] if b.get("recommendations")]
    recs = [r for b in blocks for r in b["recommendations"]]
    if not recs:
        raise SystemExit("no recommendations in %s" % path)
    labels, own = numbers_for(recs)
    bodies = ", ".join(flat(x) for x in d.get("issuing_bodies") or [])
    year, title = int(re.sub(r"\D", "", str(d.get("year") or ""))[:4] or 0), flat(d.get("title"))
    doi = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", str(d.get("doi") or "").strip(), flags=re.I)
    fm = [("title", title), ("h1", title), ("subtitle", " · ".join(x for x in (bodies, str(year), "%d recommendations" % len(recs)) if x)),
          ("system", system), ("subtopic", subtopic), ("chips", ([bodies] if bodies else []) + [str(year), "Guideline"]),
          ("footer", "Source: %s (%s)%s · Educational summary, confirm with local protocol." % (title, ", ".join(x for x in (bodies, str(year)) if x), ", doi " + doi if doi else "")),
          ("kind", "guideline"), ("source_file", source_file), ("year", year)] + ([("doi", doi)] if doi else [])
    L = ["<!-- hcm-bundle: %s | uid: - | rev: 0 | dialect: 1 -->" % slug, "---"] + ["%s: %s" % (k, json.dumps(v, ensure_ascii=False)) for k, v in fm]
    about = flat(d.get("one_line_summary"))
    L += ["---", "", '## Bottom line {#bottom toc="Bottom line"}', "", "> [!pearl] **Bottom line:** %s[^1]" % about, "", "::: kv"]
    L += ["- **%s:** %s" % (k, v) for k, v in (("About", about), ("Issued by", bodies), ("Year", year), ("Recommendations", "%d in %d sections" % (len(recs), len(blocks))),
                                                ("Method", flat(d.get("consensus_method")))) if v]
    L += [":::", "", "### Strength of the recommendations", "", "::: dist"]
    labs = [grade(r)[2] for r in recs]
    L += ["- %s | %d | %d {b bg=%s}" % (k, round(100 * labs.count(k) / len(recs)), labs.count(k), BG[k]) for k in BG if k in labs]
    L += [":::", ""]
    kp = [flat(p) for p in d.get("key_pearls") or [] if flat(p)]
    if kp:
        L += ["### Key points", ""] + ["- " + p for p in kp] + [""]
    n = 0
    for i, b in enumerate(blocks, 1):
        t = flat(b.get("topic")) or "Section %d" % i
        t = re.sub(r"[{}\"]", "", t)
        L += ['## %s {#%s toc="%s"}' % (t, sec_id(i, t), t[:22].strip()), "", "::: tabs t%d" % i, '::: tab recs on "Recommendations (%d)"' % len(b["recommendations"]), ""]
        for r in b["recommendations"]:
            cls, lab, _ = grade(r)
            L += ["::: trial", "tag %s: %s" % (cls, lab)]
            if flat(r.get("evidence_grade")):
                L.append("tag neutral: " + certainty(flat(r["evidence_grade"])))
            L += ["t: " + flat(r.get("statement")), "meta: " + labels[n], ":::", ""]
            n += 1
        L += [":::", ""]
        if bullets(b.get("narrative")):
            L += ['::: tab why "Why"', "", bullets(b["narrative"]), "", ":::", ""]
        L += [":::", ""]
    bp = [s for s in d.get("bedside_protocol") or [] if isinstance(s, dict)] if isinstance(d.get("bedside_protocol"), list) else []
    if bp:
        L += ['## Bedside protocol {#protocol toc="Protocol"}', "", "::: steps"]
        L += ["- **%d · %s** %s" % (k, flat(s.get("title")).replace("**", ""), flat(s.get("action"))) for k, s in enumerate(bp, 1)] + [":::", ""]
    dd = [x for x in d.get("drugs_doses") or [] if isinstance(x, dict)]
    if dd:
        L += ['## Drugs and doses {#drugs toc="Drugs"}', "", "| Drug | Dose | Use | Cautions |", "| --- | --- | --- | --- |"]
        L += ["| ! %s | %s | %s | %s |" % tuple(flat(x.get(k)) or "-" for k in ("drug", "dose", "indication", "adverse_effects")) for x in dd] + [""]
    sl = d.get("strengths_limitations")
    sl = sl.replace("**", "") if isinstance(sl, str) else sl
    m = re.search(r"Strengths?:\s*(.*?)\s*[-•]?\s*Limitations?:\s*(.*)", sl, re.S | re.I) if isinstance(sl, str) else None
    if m and flat(m.group(1)) and flat(m.group(2)):
        cap = lambda x: x[:1].upper() + x[1:]
        L += ['## Strengths and limitations {#strengths toc="Strengths"}', "", "::: grid g2", "::: card green", "#### Strengths", "", cap(flat(m.group(1))), ":::",
              "::: card orange", "#### Limitations", "", cap(flat(m.group(2))), ":::", ":::", ""]
    elif flat(sl):
        L += ['## Strengths and limitations {#strengths toc="Strengths"}', "", flat(sl), ""]
    L += ['## References {#refs toc="Refs"}', "", "::: refs", "1. %s%s%s." % (bodies + ". " if bodies else "", title, "" if str(year) in title else " %d" % year)
          + (" doi: [%s](https://doi.org/%s)" % (doi, doi) if doi else ""), ":::", "",
          '## Flashcards {#cards toc="Cards"}', "", "::: flashcards from=items", ":::", ""]
    os.makedirs(outdir, exist_ok=True)
    tp, ip = (os.path.join(outdir, slug + x) for x in (".topic.md", ".items.json"))
    for p in (tp, ip):
        if os.path.exists(p):
            raise SystemExit("%s exists: draft into an empty folder" % p)
    with open(tp, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))
    with open(ip, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"_bundle": slug, "uid": None, "rev": 0, "dialect": 1, "cards": [], "mcqs": [], "pearls": []}, f, indent=1)
    print("%s: %d recommendations in %d sections%s" % (tp, len(recs), len(blocks), "" if own else "\nNOTE: the saved data has missing or repeated numbers, so cards read Item 1..%d. With the PDF, replace them with the printed numbers." % len(recs)))
    return 0


# ----------------------------------------------------------------------------- compare


def plain(s):
    s = unicodedata.normalize("NFKC", str(s)).translate(DROP)
    s = re.sub(r"\[\^\d+\]", "", s).replace("**", "").replace("*", "").replace("\\", "").replace("`", "")
    for a, b in (("‘", "'"), ("’", "'"), ("“", '"'), ("”", '"'), ("–", "-"), ("—", "-"), ("−", "-"), ("|", "/")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def page_recs(topic):
    out = []
    for body in re.findall(r"(?ms)^::: trial\n(.*?)^:::$", topic):
        rows = [ln.partition(": ") for ln in body.splitlines() if ln.strip()]
        out.append({"tags": [v.strip() for k, _, v in rows if k.startswith("tag ")], "t": next((v for k, _, v in rows if k == "t"), ""),
                    "meta": next((v for k, _, v in rows if k == "meta"), "")})
    return out


def nums(s):
    return set(x.rstrip(".") for x in re.findall(r"\d+(?:\.\d+)?", re.sub(r"(?<=\d),(?=\d{3})", "", plain(s))))


def compare(topic_path, src_path):
    topic = open(topic_path, encoding="utf-8").read().replace("\r\n", "\n")
    raw = open(src_path, encoding="utf-8").read()
    recs, bad = page_recs(topic), []
    if src_path.lower().endswith(".json"):
        d = json.loads(raw)
        src = [r for b in d.get("recommendation_blocks") or [] for r in b.get("recommendations") or []]
        left = list(recs)
        for r in src:
            want = plain(flat(r.get("statement")))
            hit = next((x for x in left if plain(x["t"]) == want), None)
            if hit is None:
                bad.append("missing or reworded: %s %s" % (r.get("rec_id") or "", want[:160]))
                continue
            left.remove(hit)
            if hit["tags"][:1] != [grade(r)[1]]:
                bad.append("%s: strength is %r on the page, %r in the saved data" % (hit["meta"], (hit["tags"] or [""])[0], grade(r)[1]))
            ev = re.sub(" certainty$", "", plain(flat(r.get("evidence_grade")).replace("_", " ")).lower())
            if ev and ev not in plain(" ".join(hit["tags"][1:])).lower():
                bad.append("%s: certainty is %r on the page, %r in the saved data" % (hit["meta"], hit["tags"][1:], ev))
        bad += ["not in the saved data: %s %s" % (x["meta"], plain(x["t"])[:160]) for x in left]
        raw = json.dumps(d, ensure_ascii=False)
        print("%d recommendations on the page, %d in the saved data" % (len(recs), len(src)))
    else:                                              # PDF text: line-end hyphens and columns make spacing unreliable, so compare letters only
        squash = lambda s: re.sub(r"[\W_]+", "", plain(s).lower())
        hay = squash(raw)
        for x in recs:
            if squash(x["t"]) not in hay:
                bad.append("not word for word in the PDF text: %s %s" % (x["meta"], plain(x["t"])[:160]))
        print("%d recommendations on the page checked against the PDF text" % len(recs))
    body = topic.split("\n---\n", 2)[-1]
    body = re.sub(r"(?ms)^::: (?:dist|refs)\n.*?^:::$", "", body)
    body = re.sub(r"(?m)^(?:meta: .*|## .*|::: tab.*)$|\[\^\d+\]|\*\*\d+ · |^- \*\*Recommendations:\*\*.*$| \| (?:Rec|BPA|GPS|CQ|Statement|Item) [\w.-]+$", "", body)
    extra = sorted(nums(body) - nums(raw), key=lambda v: float(v))
    if extra:
        bad.append("numbers on the page that the source does not contain: " + ", ".join(extra))
    for b in bad:
        print("  - " + b)
    print("COMPARE: " + ("OK" if not bad else "%d difference(s): fix each, or tell the user why it is right" % len(bad)))
    return 1 if bad else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 7 and a[0] == "draft":
        sys.exit(draft(*a[1:]))
    if len(a) == 3 and a[0] == "compare":
        sys.exit(compare(*a[1:]))
    print(__doc__)
    sys.exit(2)
