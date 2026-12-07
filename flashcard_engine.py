"""
flashcard_engine.py - flashcards for ONE theory note, independent of MCQs and pearls.

    python flashcard_engine.py --file "Trauma/Pelvic Ring Injury/X.md" [--force] [--llm openrouter|gemini]
    python flashcard_engine.py --audit          # list notes whose engine cards are broken

Path A (no LLM): authored `**Q:** ... **A:** ...` pairs in the note (what html_to_md emits
for an HTML topic's flashcard section) become cards as written.
Path B (LLM): when the note has fewer than MIN_AUTHORED pairs, one call per ~8000 chars asks
the flashcard model for atomic {front, back} cards (capped at MAX_CARDS per note).

Cards are validated before anything is written (front/back present and short, no duplicate
fronts, no pasted tables). Fewer than MIN_VALID valid cards -> nothing is written, the old
cards stay, exit code 1. Exit 0 only when valid cards are stored (or already present).
"""
from __future__ import annotations

import argparse
import os
import re
import sys

from acumen_core import flashcards as fc
from acumen_core import llm_profiles as lp
from acumen_core.config import THEORY_MDS_DIR
from acumen_core.llm import chunk_text

MIN_AUTHORED = 15
MAX_CARDS = 30
MIN_VALID = 5
MAX_FRONT = 200
MAX_BACK_AUTHORED = 900
MAX_BACK_GENERATED = 600
CHUNK_CHARS = 8000
TAG_BATCH = 25

QA_RE = re.compile(r"\*\*Q:\*\*\s*(.+?)\s*\n\s*\*\*A:\*\*\s*(.+?)(?=\n\s*\n|\n\s*\*\*Q:\*\*|\Z)", re.S)

GEN_SYSTEM = (
    "You write medical flashcards from a theory note for critical-care clinicians. "
    "Return JSON: {\"cards\": [{\"front\": \"...\", \"back\": \"...\"}]}. "
    "Each card tests ONE fact: front is a short question (max 20 words), back is the answer "
    "in 1-3 short sentences (max ~60 words) with exact numbers, doses and units from the note. "
    "No tables, no lists, no markdown headings, no invented facts. Do not repeat a question."
)


def parse_authored(text):
    return [{"front": re.sub(r"\s+", " ", q).strip(), "back": a.strip()} for q, a in QA_RE.findall(text)]


def generate(text, system, subtopic, want, llm):
    """Path B: atomic cards from note text via the flashcard model."""
    out = []
    chunks = chunk_text(text, chunk_size=CHUNK_CHARS, overlap=200)
    per = max(6, -(-want // max(1, len(chunks))))
    for i, ch in enumerate(chunks[:4], 1):
        user = f"Write {per} cards.\nTOPIC: {system} > {subtopic}\n\nNOTE (part {i}/{len(chunks)}):\n{ch}"
        try:
            res = lp.llm_call("flashcards", GEN_SYSTEM, user, prov=llm, json_mode=True,
                              temperature=0.2, max_tokens=4096)
        except Exception as e:
            print(f"    [!] flashcard LLM call failed (part {i}): {e}")
            continue
        items = res.get("cards") if isinstance(res, dict) else res
        for it in items or []:
            if isinstance(it, dict):
                out.append({"front": str(it.get("front", "")).strip(), "back": str(it.get("back", "")).strip(),
                            "generated": True})
    return out


def valid(card):
    f, b = card["front"], card["back"]
    lim = MAX_BACK_GENERATED if card.get("generated") else MAX_BACK_AUTHORED
    if not f or not b or len(f) > MAX_FRONT or len(b) > lim:
        return False
    if b.count("|") >= 6 or "| :---" in b or "| ---" in b:      # pasted table
        return False
    return True


def broken_cards(cards):
    return [c for c in cards if not (c.get("front") or "").strip() or len(c.get("back", "")) > MAX_BACK_AUTHORED]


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
        cards += generate(text, system, folder_sub, MAX_CARDS - len(cards), args.llm)

    seen, good, dropped = set(), [], 0
    for c in cards:
        key = re.sub(r"\W+", " ", c["front"].lower()).strip()
        if key in seen or not valid(c):
            dropped += 1
            continue
        seen.add(key)
        good.append(c)
    good = good[:60]
    print(f"    valid cards: {len(good)} (dropped {dropped})")
    if len(good) < MIN_VALID:
        print(f"[X] {rel}: only {len(good)} valid cards - nothing written, previous cards kept")
        return 1

    store = []
    for c in good:
        sc = fc.build_card(c["front"], c["back"], system, folder_sub, tags=[], source="engine",
                           source_file=rel, slug_hint=c["front"], data={"original_subtopic": folder_sub})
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
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--file", help="note path relative to output_files/Theory MDs")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--llm", default=None, help="provider: openrouter|gemini (default PIPELINE_LLM)")
    ap.add_argument("--audit", action="store_true")
    a = ap.parse_args()
    if a.audit:
        return audit()
    if not a.file:
        ap.error("--file is required")
    return run(a)


if __name__ == "__main__":
    sys.exit(main())
