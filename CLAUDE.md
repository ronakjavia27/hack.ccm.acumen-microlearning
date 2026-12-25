# CLAUDE.md — hack.CCM

Full project reference lives in **AGENTS.md** (structure, CLI reference, data flow, config). Read it first; keep it updated when you add or change files, CLI flags, env vars, ledgers or endpoints. `FILE_INDEX.txt` and `HOW_TO_RUN.txt` are the secondary indexes — update them too.

Architecture docs (verified against code; may drift, so confirm in code): `docs/ARCHITECTURE.md` · `docs/FEATURES.md` (feature IDs) · `docs/DEPENDENCY_MAP.md` (upstream/downstream, data contracts, impact matrix) · `docs/CHANGELOG.md` · `PROJECT_STATUS.md` (open risks, pending work).

## Run
```bash
pip install -r requirements-pipeline.txt && cp .env.example .env     # fill keys
python ingest_watcher.py          # drop-folder pipeline (DROP_FOLDER in .env): .md -> theory, flashcards, pearls, MCQs -> git push
python dashboard_app.py           # admin console http://localhost:8878/console
uvicorn webapp_redefined:app --port 8000   # portal as in production (redefined UI + Google OAuth)
python generator.py               # PDF pipeline (summaries + pearls)
python mcq_generator.py           # MCQs for new/changed theory notes + guidelines
```

## Conventions
- Paths come from `acumen_core/config.py` constants, never hardcoded strings.
- JSON writes are atomic (`acumen_core.tracking.save_json_atomic` / `dashboard.storage.write_json_atomic`).
- Errors → `acumen_core.errors.write_error` (monthly `master_error_list_YYYY-MM.txt`).
- LLM provider/model per task comes from `acumen_core/llm_profiles.py` (`PIPELINE_LLM`); never hardcode model names or pick a provider inside a script.
- Pipeline scripts are idempotent via sha256 ledgers (`*_ledger.json`); re-runs skip unchanged inputs.
- Three independent engines per note, run concurrently by the watcher: `flashcard_engine.py` (authored `**Q:**/**A:**` pairs kept as written; LLM writes two tiers, recall + concept, validated against bare/thin cards; also used by the console Generate button), `mcq_generator.py`, `theory_pearls.py`. Each validates its own output and exits non-zero on broken output; never report success on empty/oversized cards. `python flashcard_engine.py --audit` lists broken notes.
- Portal and console share the KV store (`acumen_core/kv.py`); production-only data (accounts, bookmarks, MCQ reports) lives there, not in git.
- Vercel entrypoint is `webapp_redefined.py` (import order matters: `webapp_google` then `redefined_ui`). A push to `main` redeploys production.
- MCQs auto-publish; reported ones are flagged in the console MCQs section, where reject/restore edits the store file and needs a push.
- Interactive topics: the portal serves `Name.html`; the generated `Name.md` sidecar (html_to_md, never hand-edited) feeds classify/flashcards/pearls/MCQs/linker. Drop `.html` in `DROP_FOLDER`; contract errors or a thin sidecar block the file until it is edited. Pipeline PC needs `requirements-pipeline.txt` (bs4).
- Interactive guidelines: `guideline_bundles/` (`kind: guideline`), one shared template (`template/topic.g1.css` + `g1.js`), so change the look there and never in a page; write pages with the `hackccm-guideline-bundle` skill; `source_file` is the permanent key.
- Only push to the branch you were assigned; never commit `.env`, `local_kv.json` or other secrets.

## Mandatory workflow for meaningful changes
A change is **meaningful** unless it is a typo, comment, or pure style tweak with no behaviour, data or contract effect.
1. **Use the `feature-change` skill** for any add/modify/fix/remove of a feature, endpoint, data format, pipeline step or UI behaviour. It runs: understand → investigate → dependency analysis → impact assessment → plan → approval (significant changes) → implement → test → docs → completion report.
2. **Dependency analysis is required before editing.** Check `docs/DEPENDENCY_MAP.md`, then verify with grep/code. Never invent dependencies; mark unconfirmed ones "unverified".
3. **Regression test the changed feature and every dependent feature** (no suite exists: import `webapp_redefined`, hit affected endpoints with `KV_LOCAL=1` + `TestClient`, `node --check portal_static/redefined.js`, `--dry-run` for pipelines). Say plainly what could not be tested.
4. **Update docs in the same change:** `docs/CHANGELOG.md` always; `docs/FEATURES.md`, `docs/DEPENDENCY_MAP.md`, `docs/ARCHITECTURE.md`, `PROJECT_STATUS.md`, `AGENTS.md`/`FILE_INDEX.txt`/`HOW_TO_RUN.txt`, `.env.example` as applicable.
5. **Get approval first** for significant changes (data/KV/API contract, auth or feature flags, >3 files, content/id regeneration, anything that deploys on push).
6. **Docs shortcut:** `/doc-feature <one sentence>` syncs CHANGELOG/FEATURES/DEPENDENCY_MAP/etc. from the actual diff after any feature change.
7. Run the **`architecture-audit` skill** periodically and before large refactors; fix drift through `feature-change`.

## Couplings that bite (details in DEPENDENCY_MAP)
- Portal import order: `webapp_google` → `redefined_ui`; `portal/*` never imports `revamped_webapp`, which re-exports every `portal` name (renames break `legacy.X` callers).
- Feature-flag logic lives in 3 places (`portal/auth.py`, `redefined_ui._has_feature`, `dashboard/modules/accounts.py`) — change all together.
- Progress, bookmarks, MCQ reports are keyed by note `id`/card uuid/MCQ id; changing ids orphans user data in KV.
- `ingest_watcher.py` and console `theory.py` call `flashcards.py`/`mcq_generator.py`/`theory_pearls.py`/`classify_theory.py` by CLI flag — keep flags stable.
- SM-2, scoring, streak and digest logic live only in `portal_static/redefined.js`.

## Safety
- Never print, copy or commit secrets (the mail login lives in `.env`; an old one is in git history, do not copy it out). Never contact production KV from local runs (`KV_LOCAL=1`).
- Do not push, open PRs, or run LLM-calling pipelines without explicit user approval.
- Do not delete existing documentation without stating why.
