---
name: doc-feature
description: One-sentence documentation sync for hack.CCM. Use right after (or while) creating, changing or removing a feature, when the user gives a single sentence such as "added streak badge to Today" or "changed MCQ report reasons". Reads the actual diff, finds the affected feature IDs and dependencies, and updates CHANGELOG, FEATURES, DEPENDENCY_MAP, ARCHITECTURE, PROJECT_STATUS and AGENTS/FILE_INDEX/HOW_TO_RUN/.env.example as needed. Docs only; never edits application code, never pushes.
---

# doc-feature

**Input:** one sentence from the user describing the feature change (the *what*). Everything else you derive from the code. If the sentence is missing, infer it from the diff and say what you inferred.

**Usage examples:** `/doc-feature added a streak badge to Today` · `/doc-feature MCQ reports now allow a duplicate reason` · `/doc-feature removed the old /api/search route`

Docs only. Do not change application code. Do not push or commit unless the user asks.

## 1. Find what actually changed
Run, from repo root:
```bash
git status --short
git diff HEAD --stat            # uncommitted work
git log --oneline -8            # recent commits
git diff origin/main...HEAD --stat   # branch vs main, if on a feature branch
```
Use the narrowest of these that contains the change the sentence describes. Read the changed hunks (`git diff HEAD -- <file>`) and the surrounding code. Ignore generated content (`output_files/**`, ledgers, `pearls.json`) except to note counts changed.
Never trust the sentence over the code: if they disagree, document what the code does and tell the user.

## 2. Map to feature IDs
Open `docs/FEATURES.md`. Match each changed file/route/view to its row (`P-`, `C-`, `G-`, `X-`). New capability with no row → add one with the next unused ID (never reuse IDs). Removed capability → mark the row removed (keep the ID, add "removed YYYY-MM-DD" and why) instead of deleting it.

## 3. Find dependencies from the code (do not invent)
For every changed symbol, route, JSON field, KV key, CLI flag or env var, grep for its users:
```bash
grep -rn "<name>" --include=*.py --include=*.js --include=*.html . --exclude-dir=backups --exclude-dir=node_modules --exclude-dir=graphify-out
```
Also check `legacy.<name>` / `revamped_webapp.<name>` for portal names and the subprocess callers in `ingest_watcher.py` and `dashboard/modules/theory.py` for CLI flags. Anything you cannot confirm is written as **unverified**.

## 4. Update the docs (only the ones the change touches)
| Doc | Update when |
|---|---|
| `docs/CHANGELOG.md` | **Always.** New entry at the top using the format at the top of that file (date = today, type, feature IDs, summary, files, dependencies checked, verification, docs updated, follow-ups). |
| `docs/FEATURES.md` | Feature added/changed/removed; route, gate flag, data read/written changed. |
| `docs/DEPENDENCY_MAP.md` | New import, shared data contract, KV key, route, flag, or subprocess/CLI coupling; update §3 rows and §4 impact matrix; fix the Mermaid graph if an edge changed. |
| `docs/ARCHITECTURE.md` | Topology, stores, request lifecycle, calculation engines (§7), integrations or concurrency changed. |
| `PROJECT_STATUS.md` | Refresh snapshot counts if content changed; close/add risks and pending items (use `R` IDs; never reuse). |
| `AGENTS.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt` | Files, CLI flags, env vars, ledgers or endpoints added/changed/removed (required by CLAUDE.md). |
| `.env.example` | New or removed env var (never put real values). |
| `CLAUDE.md` | Only if a new mandatory rule or coupling ("Couplings that bite") emerges; keep it short. |

Rules: edit in place with minimal diffs; keep tables aligned; do not delete existing documentation without saying why; never write secret values into docs.

## 5. Verify the docs
- Every file/route/flag you mention exists (`ls`, `grep`).
- If you edited the Mermaid graph, keep node names consistent with the rest of the file.
- Counts you quote were measured now, not copied.

## 6. Report (short)
```
Documented: <the user's sentence, as understood from the code>
Features: <IDs added/changed/removed>
Dependencies found: <upstream/downstream, marked unverified where unsure>
Docs updated: <files>
Mismatches / follow-ups: <code vs sentence, drift spotted, risks opened>
Not done: nothing committed or pushed.
```
If the change looks significant or risky (data/KV/API contract, auth/flags, id regeneration) and was not run through `feature-change`, say so and suggest running `/feature-change` next time. If you notice drift unrelated to this change, list it under follow-ups; run `/architecture-audit` for a full sweep.
