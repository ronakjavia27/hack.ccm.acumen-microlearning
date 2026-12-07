---
name: feature-change
description: Mandatory workflow for any request to add, modify, fix or remove a feature, endpoint, data format, pipeline step or UI behaviour in hack.CCM. Runs dependency analysis, impact assessment, plan approval, implementation, regression testing, documentation updates and a completion report. Use before touching code for anything beyond a trivial typo or style tweak.
---

# feature-change

Follow the 11 steps in order. Do not skip ahead to editing. Never push to git; never push without the user's explicit approval.

Reference docs (read them, then verify against code — docs can be stale):
`docs/FEATURES.md` (feature IDs) · `docs/DEPENDENCY_MAP.md` (graph, data contracts, impact matrix) · `docs/ARCHITECTURE.md` · `PROJECT_STATUS.md` (open risks) · `AGENTS.md` (CLI/config).

## 1. Understand the request
Restate the change in 1-3 sentences: what the user sees/does differently, and what must *not* change. If a requirement is ambiguous in a way that changes the design, ask one concise question (AskUserQuestion); otherwise pick the conventional default and say so.

## 2. Investigate the existing implementation
- Locate the feature in `docs/FEATURES.md` and note its ID(s).
- Read the actual code paths (route → loader → file/KV → JS). Do not rely on file names or docs alone.
- For portal UI changes read the relevant function(s) in `portal_static/redefined.js`; for API changes read `redefined_ui.py` and `portal/*`; for content changes read the producing pipeline.
- Note the data files/KV keys touched.

## 3. Identify upstream and downstream dependencies
- Use the feature's row in `docs/DEPENDENCY_MAP.md` §3 and the file's row in §4.
- Verify with the code, not only the map:
  - `grep -rn "<symbol>" --include=*.py --include=*.js .` (exclude `backups/`, `node_modules/`, `graphify-out/`)
  - For a Python function/constant, grep both `module.name` and `legacy.name` / `revamped_webapp.name` (the portal re-exports every name).
  - For a data field, grep the field name in `redefined.js`, `redefined_ui.py`, `dashboard/`, and pipelines.
  - For a CLI flag, grep `ingest_watcher.py` and `dashboard/modules/theory.py` (they spawn pipelines via subprocess).
  - For a KV key, grep the key prefix across `portal/`, `dashboard/`, `webapp_google.py`, `redefined_ui.py`.
- Check these always-coupled areas: feature flags (3 copies: `portal/auth.py`, `redefined_ui._has_feature`, `dashboard/modules/accounts.py`), progress shape, bookmark refs, theory `rel` vs `id`, MCQ schema, deck id, taxonomy strings.
- Do not invent dependencies: list only what you saw in code, and mark anything unconfirmed as "unverified".

## 4. Identify all affected features and files
Produce two lists: **directly modified** and **indirectly affected** (needs re-test or follow-up edit). Include docs, data files, ledgers, `.vercelignore`/`WEB_APP_FILES` if files are added.

## 5. Impact assessment
Write a short table:

| Area | Impact | Risk (L/M/H) | Evidence (file:line) |
|---|---|---|---|

Cover: user-visible behaviour, API contract, stored data compatibility (KV and committed JSON — will existing users' progress/bookmarks/ids still resolve?), production redeploy implications (push to `main` deploys), performance (bootstrap payload size), security/auth, pipeline idempotency (ledgers), concurrency (console push vs watcher). Cross-check `PROJECT_STATUS.md` risks the change touches.

## 6. Implementation plan
Numbered steps naming files and functions, the test plan (step 9), and doc updates (step 10). Prefer the smallest change; do not refactor unrelated working code.

## 7. Approval gate
- **Significant** = any of: data-format or KV-key change, API contract change, auth/feature-flag change, changes to more than ~3 files or ~100 lines, anything that regenerates content or ids, anything affecting production on the next push, deleting code or data, new dependency, security-sensitive code.
- Significant → present steps 1-6 and **wait for explicit approval** before editing.
- Minor (single-file, no contract change) → state the plan and proceed.
- Never commit or push unless the user says so. If asked to commit, follow CLAUDE.md git rules.

## 8. Implement
- Follow CLAUDE.md conventions (paths from `acumen_core/config.py`, atomic JSON writes, `write_error`, ledgers, import order).
- Keep edits minimal and local. Do not edit generated content (`output_files/**`, ledgers) by hand unless that is the task.
- Preserve existing user changes: run `git status` first; never revert unrelated modifications.

## 9. Test the modified feature and dependent features
There is no test suite; verify with real execution. Use `KV_LOCAL=1` so nothing touches production KV, and run from the repo root.

1. **Syntax/import:** `python -c "import webapp_redefined"` (must import `webapp_google` before `redefined_ui`); for pipelines `python <script>.py --help`; for JS `node --check portal_static/redefined.js`.
2. **Portal API smoke** (local dev mode auto-logs in as admin):
   ```python
   KV_LOCAL=1 python - <<'EOF'
   from fastapi.testclient import TestClient
   import webapp_redefined as w
   c = TestClient(w.app)
   b = c.get("/api/redefined/bootstrap"); assert b.status_code == 200, b.text[:200]
   d = b.json(); print({k: (len(v) if hasattr(v, "__len__") else v) for k, v in d.items() if k not in ("colors","disclaimer","credits")})
   print(c.get("/api/redefined/progress").status_code, c.get("/api/me").status_code)
   EOF
   ```
   Extend with the endpoints your change touches (notes, mcqs, pearls, related, bookmarks, admin).
3. **UI behaviour:** for visible changes, run `uvicorn webapp_redefined:app --port 8000` and drive it with the pre-installed Playwright/Chromium (screenshot at deviceScaleFactor 1 unless the user will see it). Check console errors.
4. **Pipelines/console:** use `--dry-run`/`status`; never run LLM-calling pipelines or `git push` without approval.
5. **Regression set** — re-run the checks for every feature in the "indirectly affected" list from step 4 (at minimum its endpoint returns 200 and its data shape is unchanged).
6. **Data integrity:** if JSON data files changed, load them with `json.load` and spot-check ids/links (note `rel`, deck id, MCQ `source.ref`, pearl `file_name`).
7. Report honestly: what ran, what passed/failed, and what could not be tested (e.g. Google OAuth, Upstash KV, Vercel runtime).

## 10. Update documentation (mandatory)
Run the `doc-feature` skill (one-sentence summary of the change) or do the updates by hand. Update every doc the change touches, in the same change:
- `docs/CHANGELOG.md` — new entry (format at top of that file).
- `docs/FEATURES.md` — new/changed/removed features (never reuse an ID).
- `docs/DEPENDENCY_MAP.md` — new imports, data contracts, route/flag/KV changes, impact-matrix rows.
- `docs/ARCHITECTURE.md` — topology, stores, engines, integrations if they changed.
- `PROJECT_STATUS.md` — close or add risks/pending items; refresh snapshot counts if content changed.
- `AGENTS.md` (CLI flags, env vars, files, endpoints) and `FILE_INDEX.txt` / `HOW_TO_RUN.txt` when files/flags/env vars changed (CLAUDE.md requires this).
- `.env.example` when a new env var is introduced.

## 11. Completion report
Finish with:
1. **Summary** of the change (what/why).
2. **Files changed** (list).
3. **Dependencies reviewed** and any affected features.
4. **Tests run** with results; **not tested** with reasons.
5. **Docs updated** (list).
6. **Risks / follow-ups** (IDs from PROJECT_STATUS.md), migrations or manual steps (e.g. "needs push to deploy", "requires restart for `portal_static` hash").
7. State clearly that nothing was pushed (or what was pushed, with approval).
