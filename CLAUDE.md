# CLAUDE.md — hack.CCM

Full project reference lives in **AGENTS.md** (structure, CLI reference, data flow, config). Read it first; keep it updated when you add or change files, CLI flags, env vars, ledgers or endpoints. `FILE_INDEX.txt` and `HOW_TO_RUN.txt` are the secondary indexes — update them too.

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
- Three independent engines per note, run concurrently by the watcher: `flashcard_engine.py` (authored `**Q:**/**A:**` pairs first, LLM atomic cards only as fallback), `mcq_generator.py`, `theory_pearls.py`. Each validates its own output and exits non-zero on broken output; never report success on empty/oversized cards. `python flashcard_engine.py --audit` lists broken notes.
- Portal and console share the KV store (`acumen_core/kv.py`); production-only data (accounts, bookmarks, MCQ reports) lives there, not in git.
- Vercel entrypoint is `webapp_redefined.py` (import order matters: `webapp_google` then `redefined_ui`). A push to `main` redeploys production.
- MCQs auto-publish; reported ones are flagged in the console MCQs section, where reject/restore edits the store file and needs a push.
- Interactive topics: the portal serves `Name.html`; the generated `Name.md` sidecar (html_to_md, never hand-edited) feeds classify/flashcards/pearls/MCQs/linker. Drop `.html` in `DROP_FOLDER`; contract errors or a thin sidecar block the file until it is edited. Pipeline PC needs `requirements-pipeline.txt` (bs4).
- Only push to the branch you were assigned; never commit `.env`, `local_kv.json` or other secrets.
