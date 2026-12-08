"""
flashcard_engine.py - flashcards for ONE theory note, independent of MCQs and pearls.

    python flashcard_engine.py --file "Trauma/Pelvic Ring Injury/X.md" [--force] [--llm openrouter|gemini] [--dry-run]
    python flashcard_engine.py --audit          # list notes whose engine cards are broken or thin

Path A (no LLM): authored `**Q:** ... **A:** ...` pairs in the note (what html_to_md emits
for an HTML topic's flashcard section) become cards as written.
Path B (LLM): when the note has fewer than MIN_AUTHORED pairs, the WHOLE note is sent in
sections (every section, not just the start) and the flashcard model writes two tiers:
  recall  - one atomic fact, full-sentence answer that carries its own context and units
  concept - why / how / when / what-next: mechanism, key numbers, action, pitfall (short
            structured answer), so a deck is not only one-line look-ups.
Cards are validated before anything is written (real question front, no bare or one-word
answers, no question repeated in the answer, no pasted tables, no duplicate or near-duplicate
fronts). Fewer than MIN_VALID valid cards -> nothing is written, the old cards stay,
exit code 1. Exit 0 only when valid cards are stored (or already present).
Each stored card carries data.tier ("recall" | "concept" | "authored").
"""
from __future__ import annotations

import argparse
import math
import os
import re
import sys

from acumen_core import flashcards as fc
from acumen_core import llm_profiles as lp
from acumen_core.config import THEORY_MDS_DIR
from acumen_core.llm import chunk_text

MIN_AUTHORED = 15
MAX_CARDS = 60                 # hard cap per note (target scales with note length, see target_cards)
MIN_VALID = 5
MAX_FRONT = 200
MIN_FRONT_WORDS = 4            # "APP target?" is a prompt, not a question
MIN_FRONT_WORDS_IMPERATIVE = 3 # "Define IAH."
MAX_BACK_AUTHORED = 900
MIN_BACK_RECALL = 30           # chars; also >= MIN_BACK_WORDS words (rejects "Norepinephrine." / "16-20 mmHg.")
MIN_BACK_WORDS = 5
MAX_BACK_RECALL = 400
MIN_BACK_CONCEPT = 200
MAX_BACK_CONCEPT = 1200
MIN_CONCEPT_SHARE = 0.25       # generated decks should be at least this fraction concept cards
CHUNK_CHARS = 8000
MAX_CALLS = 10                 # LLM calls per note (whole note up to ~80k chars)
TAG_BATCH = 25
NEAR_DUP_JACCARD = 0.8

QA_RE = re.compile(r"\*\*Q:\*\*\s*(.+?)\s*\n\s*\*\*A:\*\*\s*(.+?)(?=\n\s*\n|\n\s*\*\*Q:\*\*|\Z)", re.S)
HEADING_RE = re.compile(r"^#{1,4}\s+(.+?)\s*$", re.M)
IMPERATIVE = ("define", "list", "name", "explain", "describe", "compare", "outline", "state", "give",
              "differentiate", "distinguish", "enumerate", "contrast", "classify", "calculate", "interpret")
QUESTION_WORDS = ("what", "which", "how", "when", "why", "who", "where", "does", "do", "is", "are", "can",
                  "should", "in", "at", "for", "if", "after", "during")

GEN_SYSTEM = (
    "You write medical flashcards from a theory note for critical-care clinicians preparing for "
    "exams and bedside practice. Return JSON: {\"cards\": [{\"tier\": \"recall\"|\"concept\", "
    "\"front\": \"...\", \"back\": \"...\"}]}.\n"
    "Write TWO kinds of cards and mix them (at least 40% concept):\n"
    "1. recall - tests ONE fact. front: a complete, self-contained question (5-20 words) that names the "
    "subject, so it makes sense on its own (never 'this', never a bare term like 'APP target?'). "
    "back: ONE complete sentence (about 8-40 words) that restates the subject, gives the exact "
    "number/dose/threshold WITH units, and the condition it applies to. Never answer with just a word, "
    "a number or a fragment.\n"
    "2. concept - tests understanding. front: a why / how / when / what-next / compare question. "
    "back: 3-6 short lines (about 40-150 words) using these bold labels where they apply: "
    "**Why/Mechanism:**, **Key numbers:**, **Action:**, **Pitfall:**. Skip a label when the note has "
    "nothing for it; never invent content.\n"
    "Rules: use only facts, numbers, doses and units that are in the note; no tables, no markdown "
    "headings, no '---' divider; do not repeat the question inside the answer; do not write two cards "
    "that ask the same thing; cover every section you are given, not just the first."
)


def parse_authored(text):
    return [{"front": re.sub(r"\s+", " ", q).strip(), "back": a.strip(), "tier": "authored"}
            for q, a in QA_RE.findall(text)]


def target_cards(text):
    """Cards wanted for a note: about one per 700 chars, clamped 15..MAX_CARDS."""
    return max(15, min(MAX_CARDS, round(len(text) / 700)))


def headings(text):
    return [h.strip(" *") for h in HEADING_RE.findall(text)][:40]


def generate(text, system, subtopic, want, llm, only_concept=False):
    """Path B: two-tier cards from the WHOLE note via the flashcard model.
    only_concept=True asks for concept cards only (used to deepen a deck of thin authored pairs)."""
    out = []
    chunks = chunk_text(text, chunk_size=CHUNK_CHARS, overlap=200)
    if len(chunks) > MAX_CALLS:   # very long note: widen chunks instead of dropping the tail
        chunks = chunk_text(text, chunk_size=math.ceil(len(text) / MAX_CALLS) + 200, overlap=200)
    per = max(6, min(14, -(-want // max(1, len(chunks)))))
    for i, ch in enumerate(chunks[:MAX_CALLS], 1):
        hs = [h for h in headings(ch)][:12]
        outline = ("SECTIONS IN THIS PART (cover each): " + "; ".join(hs) + "\n") if hs else ""
        kind = "CONCEPT cards only (why/how/when/what-next, structured answers)" if only_concept else "cards"
        user = (f"Write {per} {kind}.\nTOPIC: {system} > {subtopic}\n{outline}\n"
                f"NOTE (part {i}/{len(chunks)}):\n{ch}")
        try:
            res = lp.llm_call("flashcards", GEN_SYSTEM, user, prov=llm, json_mode=True,
                              temperature=0.2, max_tokens=6000)
        except Exception as e:
            print(f"    [!] flashcard LLM call failed (part {i}): {e}")
            continue
        items = res.get("cards") if isinstance(res, dict) else res
        for it in items or []:
            if isinstance(it, dict):
                tier = str(it.get("tier", "")).strip().lower()
                out.append({"front": str(it.get("front", "")).strip(), "back": str(it.get("back", "")).strip(),
                            "tier": tier if tier in ("recall", "concept") else "", "generated": True})
    return out


def _words(s):
    return re.findall(r"[A-Za-z0-9\u00C0-\u024F%µ.<>≥≤±/-]+", s or "")


def _norm(s):
    return re.sub(r"\W+", " ", (s or "").lower()).strip()


def front_problem(front):
    """None if the front is a real question/prompt, else the reason."""
    f = (front or "").strip()
    if not f:
        return "empty front"
    if len(f) > MAX_FRONT:
        return "front too long"
    n = len(_words(f))
    first = (_norm(f).split() or [""])[0]
    if first in IMPERATIVE:
        return None if n >= MIN_FRONT_WORDS_IMPERATIVE else "front too short"
    if n < MIN_FRONT_WORDS:
        return "front too short"
    if not (f.endswith("?") or first in QUESTION_WORDS):
        return "front is not a question"
    return None


def infer_tier(card):
    if card.get("tier") in ("recall", "concept", "authored"):
        return card["tier"]
    return "concept" if len(card.get("back", "")) > 250 else "recall"


def back_problem(card):
    """None if the answer is substantive and well-formed for its tier, else the reason."""
    f, b = card.get("front", ""), card.get("back", "").strip()
    if not b:
        return "empty back"
    if "\n---" in b or b.startswith("---"):
        return "divider in back"
    nb, nf = _norm(b), _norm(f)
    if nf and (nb.startswith(nf) or nf in nb[:len(nf) + 20]):
        return "question repeated in back"
    if b.count("|") >= 6 or "| :---" in b or "| ---" in b:
        return "pasted table"
    tier = infer_tier(card)
    if tier == "authored":
        return "back too long" if len(b) > MAX_BACK_AUTHORED else None
    if tier == "recall":
        if len(b) < MIN_BACK_RECALL or len(_words(b)) < MIN_BACK_WORDS:
            return "recall answer too thin"
        if len(b) > MAX_BACK_RECALL:
            return "recall answer too long (make it a concept card)"
        return None
    if len(b) < MIN_BACK_CONCEPT:
        return "concept answer too thin"
    if len(b) > MAX_BACK_CONCEPT:
        return "concept answer too long"
    if len([p for p in re.split(r"(?<=[.;:!?])\s+|\n+", b) if len(p.strip()) > 8]) < 2:
        return "concept answer is one fragment"
    return None


def problem(card):
    return front_problem(card.get("front")) or back_problem(card)


def valid(card):
    return problem(card) is None


def _near_dup(key, seen_sets):
    ks = set(key.split())
    if not ks:
        return True
    return any(len(ks & s) / len(ks | s) >= NEAR_DUP_JACCARD for s in seen_sets)


def select_valid(cards):
    """Validate + de-duplicate. Returns (good, rejected_reasons{reason: n})."""
    seen, seen_sets, good, why = set(), [], [], {}
    for c in cards:
        key = _norm(c["front"])
        p = "duplicate front" if (key in seen or _near_dup(key, seen_sets)) else problem(c)
        if p:
            why[p] = why.get(p, 0) + 1
            continue
        seen.add(key)
        seen_sets.append(set(key.split()))
        c["tier"] = infer_tier(c)
        good.append(c)
    return good[:MAX_CARDS], why


def broken_cards(cards):
    """Structurally broken (empty front, oversized back): auto-regenerated on a normal re-run."""
    return [c for c in cards if not (c.get("front") or "").strip() or len(c.get("back", "")) > MAX_BACK_AUTHORED]


def thin_cards(cards):
    """Valid-looking but thin (bare prompt front or one-line answer): reported by --audit only;
    regenerating changes card ids, so it needs an explicit --force."""
    return [c for c in cards if front_problem(c.get("front")) or
            (infer_tier(c) != "authored" and "too thin" in (back_problem(
                {"front": c.get("front", ""), "back": c.get("back", ""),
                 "tier": "recall" if len(c.get("back", "")) <= 250 else "concept"}) or ""))]


def existing_for(rel):
    return [(c) for _s, _sub, c in fc.store_cards_all()
            if c.get("source_file") == rel and c.get("source") == "engine"]


def run(args):
    rel = args.file.replace("\\", "/")
    path = os.path.join(THEORY_MDS_DIR, rel)
    if not os.path.isfile(path):
        print(f"[X] note not found: {path}")
        return 1
    old = existing_for(rel)
    if old and not args.force and not broken_cards(old):
        print(f"[~] {rel}: {len(old)} valid cards already stored (use --force to regenerate)")
        return 0

    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    parts = rel.split("/")
    system = (fc.canonical_systems_for(parts[0]) or [parts[0] or "General"])[0]
    folder_sub = parts[1] if len(parts) > 2 else "General"

    cards = parse_authored(text)
    print(f"    authored Q/A pairs: {len(cards)}")
    if len(cards) < MIN_AUTHORED:
        want = target_cards(text) - len(cards)
        cards += generate(text, system, folder_sub, want, args.llm)
    else:
        # authored pairs are kept exactly as written (stable ids), but a deck of one-liners also gets
        # LLM concept cards so it is not only look-ups.
        deep = sum(1 for c in cards if len(c["back"]) >= MIN_BACK_CONCEPT)
        if deep / len(cards) < MIN_CONCEPT_SHARE:
            n = max(8, round(len(cards) * 0.3))
            print(f"    authored answers are thin ({deep}/{len(cards)} substantive) - adding ~{n} concept cards")
            cards += generate(text, system, folder_sub, n, args.llm, only_concept=True)

    good, why = select_valid(cards)
    dropped = len(cards) - len(good)
    tiers = {k: sum(1 for c in good if c["tier"] == k) for k in ("recall", "concept", "authored")}
    print(f"    valid cards: {len(good)} (dropped {dropped}) tiers: {tiers}")
    if why:
        print("    rejected: " + "; ".join(f"{k} x{n}" for k, n in sorted(why.items(), key=lambda x: -x[1])))
    if len(good) < MIN_VALID:
        print(f"[X] {rel}: only {len(good)} valid cards - nothing written, previous cards kept")
        return 1
    gen_n = tiers["recall"] + tiers["concept"]
    if gen_n and tiers["concept"] / gen_n < MIN_CONCEPT_SHARE and not tiers["authored"]:
        print(f"[X] {rel}: only {tiers['concept']}/{gen_n} concept cards (need >= {int(MIN_CONCEPT_SHARE*100)}%) "
              "- nothing written, previous cards kept; re-run")
        return 1
    if getattr(args, "dry_run", False):
        for c in good[:6]:
            print(f"    [{c['tier']}] Q: {c['front']}\n        A: {c['back'][:220]}")
        print(f"[o] {rel}: dry run - {len(good)} cards would be stored, nothing written")
        return 0

    store = []
    for c in good:
        sc = fc.build_card(c["front"], c["back"], system, folder_sub, tags=[], source="engine",
                           source_file=rel, slug_hint=c["front"], data={"original_subtopic": folder_sub, "tier": c["tier"]})
        store.append(sc)
    for i in range(0, len(store), TAG_BATCH):
        batch = store[i:i + TAG_BATCH]
        for b in batch:
            b["content"] = f'{b["front"]}\n{b["back"]}'
        try:
            fc.tag_cards_with_llm(batch, [system], llm=args.llm)
        except Exception as e:
            print(f"    [!] tagging failed (cards kept untagged): {e}")
        for b in batch:
            b.pop("content", None)
    for c in store:
        c["subtopic"] = fc.canonical_subtopic(system, c["tags"][0]) if c.get("tags") else folder_sub
        fc.upsert_card(c)
    new_ids = {c["id"] for c in store}
    for _ in range(3):                      # re-scan: the store index can lag behind a removal
        stale = [c for c in existing_for(rel) if c.get("id") not in new_ids]
        if not stale:
            break
        for c in stale:
            fc.remove_card(c["id"])
    print(f"[OK] {rel}: {len(store)} cards stored")
    return 0


def audit():
    by = {}
    for _s, _sub, c in fc.store_cards_all():
        if c.get("source") == "engine":
            by.setdefault(c.get("source_file"), []).append(c)
    bad = {k: len(broken_cards(v)) for k, v in by.items() if broken_cards(v)}
    for k, n in sorted(bad.items()):
        print(f"  {n}/{len(by[k])} broken  {k}")
    print(f"{len(bad)} note(s) need: python flashcard_engine.py --file <note> --force")
    thin = {k: len(thin_cards(v)) for k, v in by.items() if thin_cards(v)}
    for k, n in sorted(thin.items(), key=lambda x: -x[1]):
        print(f"  {n}/{len(by[k])} thin    {k}")
    print(f"{len(thin)} note(s) have thin cards (bare fronts / one-line answers); enrich with --force "
          "(regenerates cards with NEW ids - saved cards and progress on the old ones are orphaned)")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--file", help="note path relative to output_files/Theory MDs")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--llm", default=None, help="provider: openrouter|gemini (default PIPELINE_LLM)")
    ap.add_argument("--gemini", action="store_true", help="shortcut for --llm gemini (console Generate button)")
    ap.add_argument("--dry-run", action="store_true", help="generate + validate, print a sample, write nothing")
    ap.add_argument("--audit", action="store_true")
    a = ap.parse_args()
    if a.gemini and not a.llm:
        a.llm = "gemini"
    if a.audit:
        return audit()
    if not a.file:
        ap.error("--file is required")
    return run(a)


if __name__ == "__main__":
    sys.exit(main())
