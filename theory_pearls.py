"""
theory_pearls.py - extract clinical pearls from theory notes into pearls.json.

Notes live at output_files/Theory MDs/{System}/{Subtopic}/{name}.md (placed by
classify_theory.py). Pearls are written with file_name = the note's relative
path (e.g. "Pulmonology/ARDS/x.md"), type "Theory", so re-runs can replace them.

Usage:
    python theory_pearls.py                          # every new/changed note
    python theory_pearls.py --file "Pulmonology/ARDS/x.md"
    python theory_pearls.py --spec Pulmonology --max 5
    python theory_pearls.py --force | --dry-run | --verbose
    python theory_pearls.py --llm gemini
"""

import argparse
import hashlib
import os
import sys

from acumen_core.config import (
    PEARLS_JSON, PIPELINE_LLM, THEORY_MDS_DIR, THEORY_BOOKS_FOLDER, THEORY_PEARLS_LEDGER_FILE,
)
from acumen_core.llm import chunk_text, execute_pearl_extraction
from acumen_core.tracking import load_json_safe, save_json_atomic

PEARL_CHUNK_CHARS = 7500   # execute_pearl_extraction reads the first 8000 chars of each call
MAX_CHUNKS = 4             # cap LLM calls per note (append step caps pearls per file anyway)


def note_title(text, fallback):
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip() or fallback
    return fallback


def collect(args):
    out = []
    if args.file:
        rel = args.file.replace("\\", "/")
        path = os.path.join(THEORY_MDS_DIR, rel)
        return [(rel, path)] if os.path.isfile(path) else []
    for root, dirs, files in os.walk(THEORY_MDS_DIR):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d != THEORY_BOOKS_FOLDER]
        for fn in sorted(files):
            if not fn.lower().endswith(".md"):
                continue
            path = os.path.join(root, fn)
            rel = os.path.relpath(path, THEORY_MDS_DIR).replace("\\", "/")
            if rel.count("/") < 2:      # not yet classified into {System}/{Subtopic}/
                continue
            if args.spec and not rel.lower().startswith(args.spec.lower() + "/"):
                continue
            out.append((rel, path))
    return out


def process(rel, path, args, ledger):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if not args.force and ledger.get(rel, {}).get("sha256") == digest:
        print(f"  [~] Unchanged, skipping: {rel}")
        return "skipped"
    if len(text.strip()) < 200:
        print(f"  [~] Too short, skipping: {rel}")
        return "skipped"
    parts = rel.split("/")
    system, subtopic = parts[0], parts[1]
    title = note_title(text, os.path.splitext(parts[-1])[0])
    if args.dry_run:
        print(f"  [o] Would extract pearls: {rel}")
        return "done"

    pearls = []
    for chunk in chunk_text(text, chunk_size=PEARL_CHUNK_CHARS, overlap=200)[:MAX_CHUNKS]:
        got = execute_pearl_extraction(chunk, rel, llm=args.llm)
        if got:
            pearls.extend(got)
    if not pearls:
        print(f"  [X] No pearls extracted: {rel}")
        return "failed"

    # Replace any previous pearls for this note, then append the new ones.
    import generator  # lazy: heavy module, only needed for the shared appender
    rows = load_json_safe(PEARLS_JSON, [])
    kept = [r for r in rows if r.get("file_name") != rel or r.get("bundle_uid")]   # pearls owned by a note bundle are never replaced
    removed = len(rows) - len(kept)
    if removed:
        save_json_atomic(PEARLS_JSON, kept)
    count = generator.append_pearls_to_json(
        pearls, title, {"system": system, "subtopic": subtopic, "type": "Theory"}, rel)
    ledger[rel] = {"sha256": digest, "pearls": count}
    save_json_atomic(THEORY_PEARLS_LEDGER_FILE, ledger)
    print(f"  [OK] {rel}: {count} pearls ({removed} replaced)")
    return "done"


def main():
    ap = argparse.ArgumentParser(description="Extract pearls from theory notes")
    ap.add_argument("--file", help='One note, relative to Theory MDs (e.g. "Pulmonology/ARDS/x.md")')
    ap.add_argument("--spec", help="Only this system folder")
    ap.add_argument("--max", type=int, default=0)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--llm", choices=["openrouter", "gemini"], default=PIPELINE_LLM)
    args = ap.parse_args()

    targets = collect(args)
    if args.max > 0:
        targets = targets[:args.max]
    if not targets:
        print("[~] No classified theory notes found.")
        return 0
    ledger = load_json_safe(THEORY_PEARLS_LEDGER_FILE, {})
    if not isinstance(ledger, dict):
        ledger = {}
    tally = {"done": 0, "skipped": 0, "failed": 0}
    for rel, path in targets:
        try:
            tally[process(rel, path, args, ledger)] += 1
        except Exception as e:
            print(f"  [X] {rel}: {e}")
            tally["failed"] += 1
    print(f"Done: {tally['done']} processed, {tally['skipped']} skipped, {tally['failed']} failed.")
    return 1 if tally["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
