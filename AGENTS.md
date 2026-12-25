# hack.CCM — AI Microlearning Platform (Complete Reference)

## Overview
AI-powered clinical microlearning platform. Ingests medical PDFs, extracts structured summaries and clinical pearls via LLMs, and serves them through a FastAPI web dashboard.

## Project Structure

### Root Entry Points
| File | Purpose |
|------|---------|
| `revamped_webapp.py` | Portal backend app shell (130 lines): builds the FastAPI `app` from the `portal/` package, holds `LANDING_HTML` (replaced by `webapp_google` at import) and the sign-in `/` route, and re-exports every `portal.*` name so `revamped_webapp.X` / `legacy.X` keep working. The study UI lives in `redefined_ui.py`. |
| `redefined_ui.py` | **Theory-first portal (live UI)** — imports `revamped_webapp` read-only, reuses all its routes, serves the new SPA at `/`. Study: Today, Topics (Theory | Practical | Guidelines switch under the top bar, `?v=topics&kind=practical` / `&kind=guidelines`; Practical = instrument tiles, Guidelines = specialty tiles naming their guidelines, Theory = specialty hubs), Flashcards (SM-2), MCQs (tutor/exam), Pearls; Reference: Saved, Trials. Papers were removed on 2026-12-25. Adds `/api/redefined/*` (bootstrap, note, related, guideline, pearls, mcqs, progress, history). **Activity trace:** Today's monitor scrolls back through all stored days; tapping a day opens what was done (`GET /api/redefined/history?day=YYYY-MM-DD`, KV `user:{email}:history`, written by `history_add` events on `PATCH /api/redefined/progress`; `activity_date` is the client's local date). Every `bump(n, ev)` call site passes an event (`k` note/cards/mcq/pearls/read). Days before 2026-12-07 have counts only. **Colours:** specialty dots come from `_DISTINCT_COLORS` in `redefined_ui.py` (one hue each, overrides the legacy maps in the bootstrap `colors`). **Cold start:** `PAGE_HTML` ships a skeleton in `#view`/`#nav` that `render()`/`renderNav()` replace; bootstrap failure shows a retry card. `GET /api/redefined/pearls` also takes `ids=a,b,c` (max 50, exact lookup, rows include `file_name`) for the Saved pearl reader. Pearls are cached in the browser: bootstrap carries `pearl_ver` (hash of the pearl rows); `GET /api/redefined/pearls/all` returns every pearl once (feature-gated) and the client keeps it in IndexedDB (`hc2` db, key `pearls`, cleared on sign-out), then filters, searches, shuffles and looks up ids locally. It falls back to the paged endpoint if IndexedDB is unavailable. Views: Today shows a Daily digest card (`?v=digest`: paper/trial/guideline picked client-side by date hash, 5 flashcards and 5 MCQs per user, ids and done flags in `localStorage` `hc2-digest-YYYY-MM-DD`); `?v=pending` lists cards due and MCQs answered wrong; the account button opens a menu (digest, Saved, Pending, theme). Saved rows carry an unsave button; bookmark titles cap at 600 chars (`portal/auth.py`). Admins get a **Users** page (`?v=users`, avatar menu): accounts, access defaults, per-user profile/admin/feature switches, delete, and a per-user progress panel (view, edit activity days, clear single MCQ/topic/deck entries, reset sections). Admin-only endpoints: `GET /api/redefined/admin/defaults` (defaults with "theory" on unless stored explicitly; the legacy `/api/admin/users/defaults` shows it off), `GET /api/redefined/admin/user?email=` (summary + progress), `POST /api/redefined/admin/user/progress` (`reset`, `remove`, `activity`); writes are logged to KV `admin:audit` (last 200). `portal/auth.py` rejects an admin deleting or demoting their own account. **Specialty-first landings:** Topics and Cards open on specialty tiles (`.sys`/`.sysgrid`); the specialty is URL-driven (`?v=topics&spec=X`, `?v=cards&spec=X`, read from `location` each render so Back/Forward work), Topics shows that specialty's topics in List/Outline/Tiles, Cards shows its subtopic decks; search on the Topics landing is global. **Serendipity** (Pearls toolbar, Cards banner): dialog (count 1-50, specialty with unread counts, Reset seen) picks random unseen items; pearls play in quick-fire (seen = moved past), cards play in browse mode with no SM-2 writes (seen = moved past). Seen ids live only in the browser, `localStorage` `hc2-sg-p-<hash(email)>` / `hc2-sg-c-<hash(email)>`. Pearls Recall mode was removed. `theory` is on by default for non-admins here unless an admin explicitly turns it off. |
| `portal_static/redefined.js` history rules (P-33) | Back button: open layers with `layerOn(key, close)` / `layerOff(key)`, reader items with `openReader(top, body, kind, id)`, sets with `openSet` / `openRun` / `endSet`. Never call `history.pushState` or `history.back` elsewhere. The last bootstrap and progress are kept in IndexedDB (`boot`, `prog`) per account and script version. |
| `portal_static/calculators.js` | **Calculators registry + engine (P-29).** Plain script, no build, no network: `GROUPS` (pathology groups), `CALCS` (id, title, `groups[]`, inputs `num`/`sel`/`chk` with units and bounds, `compute`, formula, `refs`, `reviewed`), `run(calc, raw, units)` (conversion, conditional inputs via `when`, required/range checks, then `compute`, which may return `{error}`). 54 calculators in 19 groups. Exposed as `window.HC_CALCS` and `module.exports`; served by `redefined_ui` at `/assets/calculators.js?v=<hash>`. The overlay UI (`calcOpen`, `calcMain`, ...) is in `redefined.js`; opened by the top-bar button, `c`, rail/drawer entry or the palette. To add a calculator: add one entry (with a PubMed-checked reference and worked-example tests in `scripts/test_calculators.js`), leave `reviewed:false`. |
| `portal_static/abx.js`, `abx.css` | **Antibiotics page (P-31)**: roulette, Drug spin, Fill the board and coverage grid, `window.ABX.mount/unmount/show`, drawn in a shadow root; styles in `abx.css`, verdict colours in `redefined.css` `.abx-host`. Admin preview. |
| `portal/abx.py`, `antibiotic_cards/` | Builds the `GET /api/redefined/abx` payload (admins get every card, anyone with Topics access the signed ones; decks in `_DECKS`), merges per-user progress (`abx_progress`) and validates wrong-verdict reports (`abxreport:*`); routes `…/abx/progress` (GET, PATCH), `…/abx/report` (POST), `…/abx/reports` and `…/abx/reports/status` (admin) are in `redefined_ui.py` from `bugs/cells/drugs/sources.json` (generator output, do not hand-edit). `ABX_CARDS_DIR` in `acumen_core/config.py`. Rebuild with `python scripts/abx_cards/build.py` (pilot cards plus `BATCH_BUGS`/`BATCH_DRUGS`; `--check` only reports differences), check with `python scripts/test_abx.py`. |
| `portal_static/ecmo.html` | **ECMO console trainer (P-32)**: one self-contained page (model, content, styles) served at `GET /ecmo` to signed-in users, read once at import. Scores in `localStorage` keys `ecmo*`. Copied from the owner's artifact on 2026-12-25; edit this file from now on. |
| `scripts/abx_cards/` | Card generator and its output, including unreleased drafts (not deployed: `scripts/` is in `.vercelignore`). Two CLSI-derived files are gitignored and required to build; see its README. |
| `portal_static/practical-art.js` | Line drawings for the 17 Practical tiles (`window.PRACTICAL_ART`, keyed by tile title, `_` = fallback). Colours come from `.art` in `redefined.css`. Served at `/assets/practical-art.js`, content-hashed, loaded before `redefined.js`. |
| `scripts/test_calculators.js` | Node tests for the registry (`node scripts/test_calculators.js [-k name]`): worked examples, band edges, unit round trips, registry lint, `reviewed` must be false until the owner flips it. |
| `webapp_redefined.py` | **Vercel entrypoint** (see `vercel.json`) — imports `webapp_google` first (Google OAuth routes + landing), then `redefined_ui`; `app = redefined_ui.app` |
| `webapp_google.py` | Wraps `revamped_webapp` and adds the Google OAuth landing page + `/api/auth/google*` routes (imported by `webapp_redefined.py`) |
| `flashcard_engine.py` | **Flashcard engine** for one note (independent of MCQs/pearls): authored Q/A pairs kept as written; whole-note LLM generation in two tiers (`recall` one-sentence fact, `concept` Mechanism/Key numbers/Action/Pitfall; `data.tier`); validator rejects bare fronts, one-word/thin answers, repeated question, tables, near-duplicates, <25% concept; thin authored decks get extra concept cards; `--force --llm --gemini --dry-run --audit` (audit lists broken and thin notes). Used by `ingest_watcher.py` and the console Theory Generate button |
| `ingest_watcher.py` | **Drop-folder pipeline** (also accepts interactive `.html` topics: validated, converted to a `.md` sidecar, both stored together): watches `DROP_FOLDER` (.env) for `.md` theory notes → place+classify → flashcards → pearls → MCQs → linker → one batched git push (see section below) |
| `theory_pearls.py` | Pearls from classified theory notes into `pearls.json` (type `Theory`, `file_name` = note rel path; replaces on content change) |
| `mcq_generator.py` | Builds single-best-answer MCQs from theory notes + guidelines into `output_files/mcqs/` (validated, options shuffled, sha256 ledger) |
| `dashboard_app.py` | Admin console at `/console` (port 8878) — wraps `dashboard/` |
| `generator.py` | PDF ingestion pipeline (Pass 1: summaries, Pass 2: pearls) |
| `maintainer.py` | Health checks, schema validation, repairs, error reports |
| `syncer.py` | Git sync, email dispatch, subscriber sync |
| `flashcards.py` | Single script for ALL flashcard work: generate (md decks + raw files), watch, theory notes, tag, fronts, status |
| `esbicm_parser.py` | Parses ESBICM trial PDF (~400 trials) into structured JSON |
| `condense_trials.py` | Condenses scraped trial JSON into hack.CCM schema |
| `backfill_markdown.py` | Backfill markdown for existing summaries |
| `build_trials_organsystem.py` | Build trials by organ system index |
| `generate_preview.py` | Preview generation helper |
| `scrape_foundational_trials.py` | Web-scrapes trial data |
| `scripts/unify_trials.py` | **In repo.** Deterministic converter (no LLM): ESBICM + condensed trial JSON + `trials_curation/*.json` → unified `hackccm.trial/v1` store in `output_files/trials/` (served by the portal Trials view) |
| `acumen_core/note_bundle/` | **Phase 5: read by the portal only when `NOTE_BUNDLES=1` (default 0) via `read.py` + `portal/bundles.py`; ingester and console do not use it yet.** Env: `NOTE_BUNDLES` (0/1), `NOTE_BUNDLES_DIR`. Stdlib-only note-bundle package: `spec.py` (constants + error codes), `svg.py` (figure sanitiser for `::: figure`), `parse.py`, `render.py` (topic.md + items cards -> the interactive page, strict), `plain.py` (topic -> plain markdown), `validate.py` (`validate_bundle(topic, items, mode)`), `store.py` (one folder per note, atomic writes, history), `template/` (CSS v1/v2 + 3 scripts). Contract: `docs/NOTE_BUNDLE_SPEC.md`. Store dir: `config.NOTE_BUNDLES_DIR` (`NOTE_BUNDLES_DIR` env) |
| `acumen_core/note_bundle/{project,ingest}.py` | Phase 6 (pipeline side, not imported by the portal): `project.py` projects a bundle's cards/MCQs/pearls into the three stores (claim by id, console-edit hold, idempotent); `ingest.py` pairs/validates/decides/writes one dropped pair. `ingest_watcher.py` drives them (`INGEST_MODE=legacy|bundle|both`, `INGEST_PAIR_WAIT`, `INGEST_LINK`, `--allow-churn`); bundle-only runs need no API key; `ingest.ingest_texts` is the file-free core the console calls |
| `portal/bundles.py` | Phase 5, inert unless `NOTE_BUNDLES=1`: `merge_notes` (bundle rows into the theory notes), `alias_map`, `page_html`, `remap_progress`, `remap_bookmarks` (retired note ids resolve to the survivor at read time). Reachable as `revamped_webapp.bundles` |
| `portal/practical.py` | Practical topics read path (2026-12-17): `tiles()` (bootstrap `practical.tiles`), `find(id)`, `page_html(row)` over `PRACTICAL_BUNDLES_DIR` (default `practical_bundles/`); independent of `NOTE_BUNDLES`; gated by the `theory` flag in `redefined_ui.py` |
| `practical_bundles/` | The 86 Practical pages (`<uid>/{topic.md,items.json,meta.json,history.jsonl}`, frontmatter `kind: practical` + `order`), edited in the console Bundles view or by the `hackccm-practical-bundle` skill; `practical/source/` keeps the 5 original viva HTML files (not deployed) |
| `portal/guidelines.py` | Interactive guideline pages read path (2026-12-24): `merge(articles)` (bootstrap rows, `page: true`), `find(file_name)`, `page_html(row)`, `print_html(row)` over `GUIDELINE_BUNDLES_DIR` (default `guideline_bundles/`); independent of `NOTE_BUNDLES`; gated by the `guidelines` flag |
| `guideline_bundles/` | Interactive guideline pages (`<uid>/{topic.md,items.json,meta.json,history.jsonl}`, frontmatter `kind: guideline` + `source_file` + `year`); one shared template (`acumen_core/note_bundle/template/topic.g1.css`, `g1.js`) gives all of them the same look. New ones come from the `hackccm-guideline-bundle` skill through `DROP_FOLDER` |
| `.claude/skills/hackccm-guideline-bundle/guideline_tool.py` | `draft <saved.json> <slug> <system> <subtopic> <source file> <out dir>` and `compare <topic.md> <saved.json or pdf text.txt>` (exit 1 on any lost or reworded recommendation) |
| `docs/PRACTICAL_REVIEW.md` | Per-tile list of Practical-page points awaiting the owner's clinical review (changed, disputed in the literature, abstract-only, unverified). Add to it when a practical page is rewritten. |
| `docs/GUIDELINE_REVIEW.md` | Guideline pages: PDFs needed, wrong old pearls, open points per guideline. Remove a line once settled |
| `scripts/practical_noloss.py` | Dev-only: list numbers and bold terms of a practical page that are missing compared with a git ref (`[slug ...] [--ref bbe9742]`, exit 1 if any) |
| `scripts/migrate/viva_to_hcm.py`, `viva_parity.py` | Dev-only (bs4): convert DrNB-viva table-station HTML into practical bundles (`--src`, `--out`, `--ingest`, `--update`, `--report`) and check word/table/SVG parity against the source |
| `scripts/test_note_bundle.py` | Plain-assert test suite for the package (good fixture + one negative fixture per error code + store atomicity + spec-doc drift + skill drift + skill examples); `python scripts/test_note_bundle.py [-k name]` |
| `.claude/skills/hackccm-note-bundle/` | Claude-chat skill that authors a note bundle (`SKILL.md`, generated `dialect.md`, generated single-file `validate_bundle.py`, `examples/`). Enforces `E-CARD-MEGA` / `E-META` (no mega-cards, no "source note" wording). Not wired into the pipeline; the owner uploads `dist/hackccm-note-bundle.zip` to claude.ai |
| `archived_stuff/` | 2026-12-12 archive of the migrated notes (`note_bundles/`, legacy theory notes, projected decks/MCQs, `DROP/*.html`, four legacy ledgers, `pearls_bundle_owned.json`). Not deployed (`.vercelignore`), not read by any code; restore with `git mv` or by reverting commit `df97916`. |
| `scripts/archive_content.py` | One-time archive script (dry run by default; `--apply` needs a clean tree and no `archived_stuff/`); already applied. |
| `scripts/figure_import.py` | Converts the `<svg>` diagrams of an HTML/SVG file into sanitised `::: figure` blocks (`python scripts/figure_import.py file.html [--out blocks.md]`) |
| `scripts/build_skill_validator.py` | Regenerates the skill's `validate_bundle.py` (embeds the 6 `note_bundle` modules) and `dialect.md`; `--check` fails if stale, `--zip` writes git-ignored `dist/hackccm-note-bundle.zip`, `--plugin-zip` writes git-ignored `dist/hackccm-notes-bundle-plugin.zip` (plugin layout, upload to Claude chat to update the plugin). Re-run after any change to those modules |
| `scripts/migrate/` | **Dev-only (bs4/Playwright), never imported by production:** `html_to_hcm.py` (HTML topic -> topic.md + page cards), `dom_compare.py`, `roundtrip_corpus.py` (html -> topic.md -> html DOM + idempotency over every topic), `pixel_corpus.js` (6 screenshots x 2 renders per topic, byte-compared), `parity_check.py` (new item rules vs `flashcard_engine.problem` / `mcq_quality`); Phase 3: `md_to_hcm.py` (legacy plain-md note -> topic.md), `build_seeds.py` (seed bundles for all 78 notes into git-ignored `migration_work/seeds`, `--verify` = Gate G3, `--report` = relink/duplicate-pair reports), `seed_gate.py`; Phase 3 decisions in `migration_decisions.json` (6 same-topic old notes retired and aliased to their survivor, their items carried over as `carryover` candidates; the 352 dangling items are dropped at cutover), so the seed set is 72 bundles, not 78; Phase 4: `enrich.py` (no LLM: `prepare`/`apply`/`check`/`approve`/`status`/`table` around the edits Claude Code makes, output in git-ignored `migration_work/enriched/<slug>/`); Phase 6: `project_check.py` (invariance on copies of the stores), `ingest_sandbox.py` (library scenarios), `ingest_e2e.py` (real watcher in a separate git worktree); Phase 5: `bundle_golden_diff.py` (compares a flag-0 and a flag-1 golden snapshot: DOM-identical pages, identical MCQ/pearl payloads, retired notes listed) |
| `scripts/golden_snapshot.py` | **Dev-only, read-only.** Freezes every read-path response the SPA depends on (bootstrap, all notes incl. html, MCQs, pearls pack, related, print route, store hashes) to git-ignored `migration_work/golden/<label>/` using `TestClient` + `KV_LOCAL=1`; `--compare A B` byte-diffs two snapshots. Safety net for the note-bundle migration |
| `scripts/inventory_items.py` | **Dev-only, read-only.** Maps every card / MCQ / Theory pearl to the theory note it belongs to today (join keys `source_file`, `source.ref`, `file_name` = note `rel`) and lists dangling items → git-ignored `migration_work/inventory.json` |
| `backfill_markdown.py` | Backfill markdown rendering for old summaries |

### Portal backend: `portal/` (re-exported by `revamped_webapp.py`)
| File | Purpose |
|------|---------|
| `settings.py` | Form links, disclaimer / trial-disclaimer texts (credits removed 2026-12-08), colour maps, data paths (imported from `acumen_core/config.py`) |
| `auth.py` | Password hashing, sessions, local-dev auto-login, `FEATURE_FLAGS` + feature checks, per-user KV data; routes `/api/signup`, `/api/login`, `/api/logout`, `/api/me`, `/api/debug`, `/api/admin/users*` |
| `loaders.py` | `load_approved_ledger`, `load_pearls`, `load_unified_trial_index`, `find_unified_trial`, `unified_trial_visible`, `load_unified_trial`, `load_flashcard_decks`, `load_theory_notes`, `load_related_links` + `_cached_loader` |
| `bookmarks.py` | `/api/bookmarks*` (items + folders, KV `user:{email}:bookmarks`) |
| `content.py` | `/export/print`, `/api/search`, `/api/pearls`, `/api/trial/{slug}` (unified record by id or legacy ESBICM slug/alias; visible if the user has `trials` and the record `status` is `verified`/`reviewed`, or the user is admin (`draft`); the legacy `/api/trials*` and `/api/condensed-trial*` routes were removed in Phase 3), `/favicon.ico` |
| `render.py` | `format_new_schema_as_markdown`, `render_printable`, `extract_search_text`, `extract_metadata` |

Routers are attached by appending `router.routes` to `app.router.routes` (not `include_router`), because `redefined_ui` copies routes one by one and filters on `route.path`. Module dependency order: `settings` → `auth`, `loaders`, `render` → `bookmarks`, `content`; never import `revamped_webapp` from inside `portal/`.

### Core Library: `acumen_core/`
| File | Purpose |
|------|---------|
| `config.py` | Central config: paths, API keys, model names, extraction params, `SYSTEM_TO_SPECIALTY` mapping, `CONDENSATION_MODELS` |
| `schema.py` | `EXTRACTION_SYSTEM_PROMPT`, ARTICLE/GUIDELINE JSON schemas, field validation sets (`ARTICLE_REQUIRED_FIELDS`, `VALID_SPECIALTY_VALUES`, etc.) |
| `llm_profiles.py` | **Provider profiles**: `PIPELINE_LLM=openrouter|gemini` + one model per task (`summary, pearls, flashcards, fronts, mcqs, classify, linking, subtopic`). `model_for(task)`, `profile()`, `llm_call(task, …)` (OpenRouter chat API, or Gemini's OpenAI-compatible endpoint with primary→backup key failover), `preflight()` (key check + one tiny live call), `is_auth_or_quota_error()` |
| `llm.py` | LLM client abstraction — OpenRouter + Gemini. Functions: `call_chat_api`, `call_gemini_api`, `call_openrouter_api`, `execute_with_fallback`, `execute_with_gemini`, `execute_pearl_extraction`, `classify_subtopic`, `chunk_text`, `merge_chunks_programmatically` |
| `ocr.py` | OCR for scanned PDFs via PyMuPDF + pytesseract + Gemini Vision |
| `markdown.py` | `apply_markdown_emphasis` — bolds clinical numbers/units/keywords |
| `tracking.py` | Atomic JSON save/load, Excel tracker, sent_summaries CRUD, pearl tracker, subtopic mapping registry |
| `errors.py` | Monthly error log `master_error_list_YYYY-MM.txt` (JSONL), error classification, priority levels (CRITICAL→LOW) |
| `vocabulary.py` | Normalizes specialties & article types to controlled vocabulary (reads `specialties.txt`, `article_types.txt`) |
| `html_to_md.py` | **HTML topic → markdown sidecar** (BeautifulSoup, local, deterministic, no LLM). `python -m acumen_core.html_to_md --file X.html [--out X.md] | --all`. Drops script/style/nav/buttons/chips; headings, tables (GFM), nested lists, bold/italic, `<details>` → `**Q:**/**A:**`, `span.tag` → `**[Tag]**`. Output starts with a `<!-- generated from X.html -->` marker |
| `html_topic_check.py` | Contract validator for interactive HTML topics (no external resources, `<title>`, `<h2>`s, `[data-theme="dark"]` scheme, size ≤400 KB). `check(html)` → (errors, warnings); CLI `scripts/validate_topic_html.py`. The watcher runs it before accepting an `.html` drop |
| `flashcards.py` | Shared flashcard pipeline helpers — source parsing (md/txt/pdf/docx/html), authored-md deck import (`parse_markdown_deck`, `cards_from_markdown_deck` with position-matched UUID reuse), LLM convert + tag prompts, subtopic normalization (`normalize_subtopic` with acronym matching), `flashcards_ledger.json` sha256 skip logic, unified store CRUD (`upsert_card`, `remove_card`, `move_card`, `rebuild_flashcards_index`) |
| `subtopics_config.py` | Loads `subtopics.json`, provides `get_subtopics_for_system()`, `is_valid_subtopic()`, `format_subtopics_for_prompt()` |
| `subtopics.json` | Full subtopic vocabulary per specialty — the SINGLE master vocab (also supplies the specialty list via its keys) |

### Dashboard: `dashboard/`
| File | Purpose |
|------|---------|
| `app.py` | FastAPI router for `/console/api/*` — CRUD for summaries/pearls/flashcards/theory, cascade, backup, push, audit |
| `storage.py` | Atomic JSON writer, git push worker (`PushWorker`), edit locks (`EditLockManager`), audit log |
| `cascade.py` | `cascade_preview()` + `cascade_apply()` — when summary system/subtopic changes, update all matching pearls |
| `backup.py` | `create_backup()` (tree.tar.gz + git bundle + manifest), `restore_backup()`, `list_backups()`, `verify_backup()` |
| `static/index.html` + `css/` + `js/` | Mobile-first admin console SPA (vanilla ES modules, no build step) |
| `modules/__init__.py` | Bootstrap — scans `*.json` files and registers CRUD specs per kind |
| `modules/summaries.py` | Summary CRUD |
| `modules/pearls.py` | Pearl CRUD (content edit / delete of a bundle-owned pearl is refused) |
| `modules/bundles.py` | Note bundles (`note_bundles/<uid>/`): list, get (topic, items, history, projection dry run), update (needs `rev`; validates + writes + projects via `ingest.ingest_texts`), preview, export pair, project; owned-item guards (`refuse_if_owned`). Routes `POST /api/bundles/{uid}/preview`, `GET .../export`, `POST .../project` are fixed routes in `app.py`; delete is refused |
| `modules/flashcards.py` | Flashcard CRUD + card regeneration. Reads the unified store `output_files/flashcards/{System}/{Subtopic}.json` (deck id `System/Subtopic`). Specialty change = reclassify: moves every card's (system, subtopic) file. Card LLM-edit writes back to the authored md in `flashcards_input/` when the card is md-sourced. Delete removes the subtopic file (authored md kept). |
| `modules/theory.py` | (rows replaced by a bundle carry `bundle_uid`; edit / delete / Generate are refused for them) Theory notes = markdown files in `output_files/Theory MDs/` (id = relative path; same taxonomy as the portal; BOOKS/ skipped; `THEORY_MDS_DIR` overrides). Edit markdown/title, move (system/subtopic), delete; per-note counts of flashcards (cards with `source_file` = note path) and MCQs (`source.ref` = note path); `POST /console/api/theory/generate` runs `flashcards.py theory --root … --file …` / `mcq_generator.py --source theory --file …` as a background job (`GET …/generate/{job}`) |

### Data Directories
```
input_pdfs/
├── articles/        → Place medical PDF articles here
├── guidelines/      → Place clinical guidelines here
└── other/           → Other PDFs

flashcards_input/
  {Specialty}/topic.md         — Hand-written flashcard deck (authored; imported as-is)
  {Specialty}/topic.pdf|txt|docx|html   — Raw study material (LLM-converted straight to store)

output_files/
  {Specialty}/{Type}/{filename}.json        — Structured summaries
  trials/                                   — Canonical unified trial store (hackccm.trial/v1): trials_index.json, {area-slug}/{id}.json, _report.json (not deployed); built by scripts/unify_trials.py
  flashcards/{System}/{Subtopic}.json       — Unified flashcard store (system/subtopic files, UUID cards, explicit front/back)
  flashcards_index.json                     — Derived flashcard index (v2) powering portal/global-search/console
  mcqs/{System}/{Subtopic}.json             — MCQ store (from mcq_generator.py; questions with options/answer/explanation/source, status published|rejected (auto-published; legacy draft/approved still shown); override dir with MCQ_DIR)
  Theory MDs/                               — Theory Topics notes (any extension; markdown, first `# ` line = title)

backups/                                    — Full repo snapshots
quarantine/{date}/{category|errors}/        — Processed/failed PDFs
```

### Tracker / Ledger Files
| File | Purpose |
|------|---------|
| `sent_summaries.json` | Approved summaries ledger — canonical list of processed guidelines (papers were removed on 2026-12-25) |
| `sent_summaries_removed.json` | Deleted entries log |
| `sent_summaries.xlsx` | Excel version of sent_summaries (dual-tracked) |
| `pearls.json` | All extracted clinical pearls (~2000+) |
| `pearls_processed.xlsx` | Pearl extraction tracker (which files have pearls) |
| `subtopic_mapping.json` | Registry of completed subtopic assignments (auto-filled by generator Pass 1.5) |
| `pearl_updater_progress.json` | Batch pearl operation progress |
| `health_report.json` | Auto-generated health report |
| `health_report.md` | Markdown version of health report |
| `master_error_list_YYYY-MM.txt` | Monthly error logs (JSONL format, auto-rotated) |
| `flashcards_ledger.json` | Flashcard generator progress (sha256 per input file → deck/md paths) |
| `mcq_ledger.json` | MCQ generator progress (sha256 per source → question ids + store path) |
| `ingest_ledger.json` | Drop-folder pipeline state: sha256 + per-step status (place/classify/flashcards/pearls/mcqs) per dropped file (git-ignored, with `ingest.log`, `ingest.lock`) |
| `theory_pearls_ledger.json` | sha256 per theory note → pearls extracted (skip unchanged) |
| `generator.log` | Audit log for each generator run |
| `emails.csv` | Synced subscriber list (from Google Sheets) |
| `.console_edits.log` | Dashboard edit audit trail |

## Running

```bash
pip install -r requirements-pipeline.txt
cp .env.example .env   # fill in API keys

python generator.py                    # Watch mode (default: openrouter)
python maintainer.py                   # Health report
python dashboard_app.py                # Admin console → http://localhost:8878/console
python redefined_ui.py                # (no __main__) run: uvicorn redefined_ui:app --port 8000
# Local: uvicorn redefined_ui:app --port 8000 (old inline UI removed from revamped_webapp)
uvicorn redefined_ui:app --port 8000   # New theory-first portal
uvicorn webapp_redefined:app --port 8000  # Same as production: redefined UI + Google OAuth landing
python ingest_watcher.py               # Watch DROP_FOLDER: drop a .md -> theory, flashcards, pearls, MCQs -> git push
python mcq_generator.py                # Generate MCQs for new/changed theory notes + guidelines
# On Vercel the entrypoint is webapp_redefined.py (webapp_google + redefined_ui).
```

## Configuration (`.env` + `acumen_core/config.py`)

### API Keys
```
OPENROUTER_API_KEY      # Used by default (--llm openrouter)
PRIMARY_GEMINI_API_KEY  # Used with --llm gemini
BACKUP_GEMINI_API_KEY   # Gemini fallback
OPENROUTER_MODEL        # Default: deepseek-ai/DeepSeek-V4-Pro
SUBTOPIC_LLM_MODEL      # Pass 1.5 subtopic classifier (OpenRouter) — default openai/gpt-oss-20b
GEMINI_SUBTOPIC_MODEL   # Pass 1.5 subtopic classifier (Gemini) — default gemini-3.1-flash-lite
QUESTION_LLM_MODEL      # Flashcard front-question model (default: inherits FLASHCARD_LLM_MODEL)
QUESTION_LLM_API_KEY    # Front-question key (defaults to OPENROUTER_API_KEY)
QUESTION_LLM_BASE_URL   # Front-question endpoint (defaults to OpenRouter)
FLASHCARD_LLM_API_KEY   # Dedicated cheap model for flashcard convert/tag/regenerate (defaults to OPENROUTER_API_KEY)
FLASHCARD_LLM_MODEL     # e.g. deepseek/deepseek-chat-v3-0324 on OpenRouter
FLASHCARD_LLM_BASE_URL  # Defaults to OpenRouter
```

### Model Selection
| CLI Flag | Provider | Default Model |
|----------|----------|---------------|
| `--llm openrouter` (default) | OpenRouter | Pass 1 `OPENROUTER_SUMMARY_MODEL` (deepseek-ai/DeepSeek-V4-Pro) · Pass 1.5 `SUBTOPIC_LLM_MODEL` (openai/gpt-oss-20b) · Pass 2 `OPENROUTER_PEARLS_MODEL` (openai/gpt-oss-20b) |
| `--llm gemini` | Google Gemini | Pass 1 `GEMINI_SUMMARY_MODEL` (gemini-3.6-flash) · Pass 1.5 `GEMINI_SUBTOPIC_MODEL` (gemini-3.1-flash-lite) · Pass 2 `GEMINI_PEARLS_MODEL` (gemini-3.6-flash) |

### Drop-folder ingest
```
DROP_FOLDER             # folder watched by ingest_watcher.py (.md only)
INGEST_QUIET_SECONDS    # quiet window before the batched git push (default 60)
INGEST_AUTO_PUSH        # 1 (default) | 0 = process but never push
INGEST_DELETE_SOURCE     # 1 (default) | 0 = keep dropped files after publishing
INGEST_HEARTBEAT_SECONDS # 30 (default): progress line every N s while a step runs
```

### Pipeline provider profiles (`acumen_core/llm_profiles.py`)
`PIPELINE_LLM=openrouter|gemini` in `.env` selects ONE provider for the whole drop-folder pipeline (every script defaults its `--llm` to it; `ingest_watcher.py --llm X` overrides it for the run and exports it to every step). Each task has its own model per provider:

| Task | OpenRouter (needs `OPENROUTER_API_KEY`) | Gemini (needs `PRIMARY_GEMINI_API_KEY`, optional `BACKUP_GEMINI_API_KEY`) |
|------|------|------|
| summary (guideline PDFs, pass 1) | `OPENROUTER_SUMMARY_MODEL` | `GEMINI_SUMMARY_MODEL` |
| pearls | `OPENROUTER_PEARLS_MODEL` (+ `_FALLBACK`) | `GEMINI_PEARLS_MODEL` |
| flashcards (convert + tag) | `FLASHCARD_LLM_MODEL` | `GEMINI_FLASHCARD_MODEL` (default = summary model) |
| fronts (card questions) | `QUESTION_LLM_MODEL` | `GEMINI_FRONTS_MODEL` (default = subtopic flash-lite) |
| mcqs | `OPENROUTER_MCQ_MODEL` (default = `FLASHCARD_LLM_MODEL`) | `GEMINI_MCQ_MODEL` (default = summary model) |
| classify (theory placement) | `OPENROUTER_CLASSIFY_MODEL` (default `openai/gpt-oss-120b`) | `GEMINI_CLASSIFY_MODEL` (default = summary model) |
| linking / subtopic | `LINKING_LLM_MODEL` / `SUBTOPIC_LLM_MODEL` | `GEMINI_LINKING_MODEL` / `GEMINI_SUBTOPIC_MODEL` |

Gemini-profile calls for flashcards/fronts/mcqs/classify go through Gemini's OpenAI-compatible endpoint (`GEMINI_OPENAI_BASE_URL`), so a Gemini-only `.env` never touches OpenRouter. Explicit `--api-key/--model/--base-url` flags still override. `classify_theory.py` takes `--provider` (provider) and `--llm` (model override).

### Pearl Extraction (Pass 2)
- OpenRouter: `openai/gpt-oss-20b` → fallback `openai/gpt-oss-120b`; Gemini: `gemini-3.6-flash`
- Config: `TEMPERATURE_PEARLS=0.2`, `MAX_TOKENS_PEARLS=8192`, `PEARLS_MAX_PER_FILE=25`

### Subtopic Classification (Pass 1.5)
- Auto-assigned at generation time after Pass 1, before Pass 2 (see `classify_subtopic()` in `acumen_core/llm.py`)
- OpenRouter: `SUBTOPIC_LLM_MODEL` (openai/gpt-oss-20b) · Gemini: `GEMINI_SUBTOPIC_MODEL` (gemini-3.1-flash-lite)
- Config: `SUBTOPIC_TEMPERATURE=0.1`, `SUBTOPIC_MAX_TOKENS=256`; non-fatal (falls back to system name)

## Pipeline Scripts — Complete CLI Reference

### `generator.py` — PDF Ingestion Pipeline
```
--mode watch           Watch input folder for new PDFs, run both passes (default)
--mode summary         Only Pass 1 (summaries). Skip pearls entirely
--mode pearls          Only Pass 2 on files with summary but no pearls yet
--mode summary_pearls  Run Pass 1 on pending PDFs, then Pass 2 on all files missing pearls
--ocr                  Enable OCR fallback for scanned PDFs + figure transcription
--max N                Process at most N files (0 = unlimited)
--once                 Process current queue once then exit (no loop)
--dry-run              Preview only, no API calls
--verbose              Detailed per-file logging
--status               Quick dashboard: pending PDFs, missing pearls, errors
--reprocess FILE.pdf   Force re-process a single specific PDF file
--extract-pearls X.json  Run Pass 2 only on one specific existing JSON
--llm {openrouter,gemini}  LLM provider for all passes (default: openrouter)
--api-key KEY          API key (direct OpenAI-compatible call)
--model NAME           Model name override
--no-link              Skip the automatic incremental cross-linking step
```

**Two-and-a-half Pass Design:**
- **Pass 1**: PDF text extraction → chunking → LLM extraction (per `EXTRACTION_SYSTEM_PROMPT`) → save to `output_files/{System}/{Type}/{file}.json`
- **Pass 1.5**: Auto subtopic classification (see `classify_subtopic()` in `acumen_core/llm.py`) — openrouter→`SUBTOPIC_LLM_MODEL` (openai/gpt-oss-20b), gemini→`GEMINI_SUBTOPIC_MODEL` (gemini-3.1-flash-lite). Writes back into summary JSON + sent_summaries.json + subtopic_mapping.json.
- **Pass 2**: Load JSON → build markdown → LLM pearl extraction → append to `pearls.json`

**Key Config in generator.py:**
- `DEFAULT_MODE = "watch"`
- `RUN_PASS_2_IMMEDIATELY = True`
- `OCR_ENABLED_DEFAULT = False`
- `QUARANTINE_AFTER_PROCESS = True`
- `PEARLS_ENABLED = True`

### `maintainer.py` — Health & Repairs
```
--reconcile             Sync disk ↔ sent_summaries.json
--validate              Schema-check all JSONs
--repair                Auto-fix safe issues
--reclassify            Fix pearl systems from summaries
--reprocess-pearls      Re-run Pass 2 for failed/missing pearls
--error-priority        Show prioritized error list
--auto-fix              Run reconcile + validate + repair + reprocess-pearls + health report
--full-scan             Include all monthly error logs
--dry-run               Preview only, no writes
--verbose               Detailed per-file logging
--report-only           Health report only, no fixes
--reset-pearls FILE     Remove & re-extract pearls for a specific JSON file
--subtopics             Sync subtopic_mapping.json → sent_summaries.json & pearls.json
--since YYYY-MM-DD      Filter errors/reports since a date
```

**Key Config:**
- `USE_DIRECTORY_AS_GROUND_TRUTH = True` — system/type from folder path overrides JSON
- `AUTO_NORMALIZE_SPECIALTIES = True`
- `REPEATED_FAILURE_THRESHOLD = 3`
- `REPROCESS_PEARL_MAX = 50`

### `syncer.py` — Git & Email
```
--mode all              Git add -A, commit, push (default)
--mode data             Git all except web app files
--mode web              Git web app files only (`WEB_APP_FILES` in acumen_core/config.py: portal code, portal/, portal_static/, vercel.json, .vercelignore, requirements.txt)
--mode pearls           Git pearls.json + sent_summaries.json
--mode email            Dispatch pending emails
--mode subscribers      Sync Google Sheets → emails.csv
--mode full             subscribers → email → all (sequential)
--verify                Pre-flight health check before sync
--dry-run               Preview only, no changes
--verbose               Detailed logging
```

**Email:**
- SMTP: Gmail (hardcoded user/pass in `syncer.py`)
- Subscribers from `emails.csv` (synced from Google Sheets)
- Reads `sent_summaries.xlsx` column `email_pushed` to find pending articles
- Supports interactive selection or `--send-all`

### `flashcards.py` — Single Flashcard Script (generate, watch, theory, tag, fronts, status)
```
python flashcards.py                # generate: process every new/changed file (default command)
python flashcards.py watch          # keep watching flashcards_input/ for new/changed files
python flashcards.py theory         # generate from theory notes (THEORY/processed, env THEORY_PROCESSED_DIR)
python flashcards.py theory --root "output_files/Theory MDs" --file "Pulmonology/ARDS/x.md"   # legacy generic-prompt path; theory-note flashcards now come from flashcard_engine.py (ingest_watcher + console)
python flashcards.py tag            # LLM re-tag store cards missing subtopic tags
python flashcards.py fronts         # generate missing front questions (QUESTION_LLM_* model)
python flashcards.py status         # pending input + store summary
python flashcards.py --as-is --file CVS/deck.md   # verbatim '==='-separated markdown transport

--spec CVS      Only process one specialty folder
--file "CVS/x.md"  Only process one file
--as-is         Verbatim '==='-separated markdown import (requires --file)
--force         Re-run even if unchanged in the ledger
--max N         Cap at N files (0 = unlimited)
--no-tag        Skip LLM subtopic tagging
--no-fronts     Skip front-question generation (raw sources)
--llm NAME      Provider for convert/tag: openrouter|together|gemini (default: openrouter)
--openrouter | --together | --gemini   Explicit provider flags (same as --llm)
--api-key KEY   Override API key -> direct OpenAI-compatible call (convert + tag + fronts)
--model NAME    Override model name (with --api-key, uses --base-url endpoint)
--base-url URL  Override endpoint (default: https://openrouter.ai/api/v1)
--dry-run       Preview only, no API calls
--verbose       Detailed logging
```
**One input folder, one output folder.** Input: `flashcards_input/{Specialty}/` — `.md` files are **authored decks** (imported as-is; `# Title` optional, each `## Card` → one card, optional `---` divider → front/back faces), everything else (pdf/txt/docx/html) is **raw material** (parsed via `acumen_core.flashcards.parse_source_file`, chunked at 30K chars `CHUNK_FLASHCARD`, LLM-refined straight into store cards — no intermediate markdown). Output: unified store `output_files/flashcards/{System}/{Subtopic}.json` + derived `flashcards_index.json`; progress in `flashcards_ledger.json` (sha256 → skip unchanged).

- Raw sources: LLM convert (`llm_convert_to_markdown`, markdown `## ` cards) → store cards `source="engine"` → LLM-tag against the subtopics vocab (`THEORY_SPEC_TO_CANONICAL` system mapping, `normalize_subtopic` fuzzy+acronym match, 1-3 tags/card) → auto front questions (`ensure_fronts`, QUESTION_LLM_* model).
- Authored md decks: imported via `acumen_core.flashcards.cards_from_markdown_deck` — re-imports match existing store cards by position and update in place (stable UUIDs, preserved tags/status/edit_history); md sections removed since last import get their store cards deleted.
- **Position matching caveat:** `load_import_meta` matches by the order cards appear in the store traversal (index `card_locations`), not md order, and re-imports reuse each matched card's tags. Keep an md deck's sections in the same order as its cards sit in the store (grouped by deck file) and set tags in the store before importing; otherwise UUIDs/tags swap. Deck = `tags[0]`; with no LLM key import with `--no-tag` (`flashcards.py` still demands a key, so call `process_file` directly).
- `source: "manual"` cards (no `source_file`) are hand-written store cards added without an input md (Cardiology expansion 2026-12: PH, chronic HF, cardiogenic shock, aortic, cardiac arrest decks; `data.needs_clinical_review` = true until a clinician signs off). Edit them in the store/console, not via md. `flashcards-data.md` holds PPCM (Acute HF), shock vasopressor dosing (Cardiogenic Shock) and VTE (Venous Thromboembolism deck); the old ACS md deck was removed because its cards duplicated the engine ones.
- `--as-is` transport: one `.md`/`.txt` file whose cards are separated by standalone `===` lines (3+ equals) → each block = one store card (`source="md"`), content kept **verbatim** (only `---` inside a block still splits front/back). Block heading (`#`/`##`/`###`) becomes the subtopic hint, else first non-empty line. A `===` directly under a heading/text line (no blank line) is a setext underline, not a separator. After transport, the normal LLM enrichment applies (subtopic tags + front questions, unless `--no-tag`/`--no-fronts`). Implemented by `parse_separator_deck` + shared `cards_from_parsed_deck` (same position-matched UUID reuse as authored decks).
- `theory` mode walks `THEORY_PROCESSED_DIR` (default `C:/RONAK/AI Projects/ACUMEN/THEORY/processed`; override in `.env`) and skips notes already in the store by `source_file` unless `--force`.
- When `--api-key` or `--model` is set, convert/tag/fronts calls go directly to an OpenAI-compatible endpoint (`execute_openai_compat` in `acumen_core/llm.py`, base_url defaulting to OpenRouter) instead of the configured provider chain.

**Portal Theory section** (loaders in `revamped_webapp.py`, UI in `redefined_ui.py`; run via `uvicorn redefined_ui:app`): hero with two mode cards — **Theory Topics** (rendered markdown notes from `output_files/Theory MDs/`, any file extension; title from first `# ` line; loaded by `load_theory_notes()`) and **Flashcards** (unified store). Flashcards loads decks via `load_flashcard_decks()` from `output_files/flashcards/` subtopic files (deck id `System/Subtopic`; cards carry explicit `front`/`back`/`tags`, UUID ids, no `---` divider). Features: specialty chips, deck search (incl. front/back/tags), subtopic chips when exactly one specialty active (filter decks + restrict card navigation; non-matching dots dimmed/disabled), deck list, card reader with Next/Prev + keyboard arrows, Single-face/Flip view toggle, per-card save via bookmarks API (kind `flashcard`, ref `flashcard:{uuid}`; locator stores `{deck, card: uuid, cardIdx}`), "Saved only" filter, jump dots. Flip mode shows `front` on the front face and `back` on the back; browsers without `backface-visibility` support get a `.no-3d` display-swap fallback (faces never stack). Single-face mode shows the back only. Global search adds "Flashcards" and "Theory Topics" result groups with deep links (`data-theory-card` uuid / `data-theory-note`); URL deep links supported: `?theory=flashcards[&system=…&subtopic=…&card=<uuid>]` and `?theory=notes[&note=<id>]`. Console reader likewise shows the question as a small label above the answer.

### `mcq_generator.py` — MCQ Generation
```
python mcq_generator.py                 # generate for every new/changed source (default)
python mcq_generator.py status          # store + pending summary
--source theory|guidelines|all   Which sources (default all)
--spec Pulmonology               Only one system
--file "Pulmonology/ARDS/x.md"   Only one source (theory rel path or guideline file name)
--per-source N                   Questions per source (default 8)
--max N  --force  --dry-run  --verbose
--llm openrouter|gemini | --gemini   Provider (default openrouter via FLASHCARD_LLM_* model)
--api-key K --model M [--base-url U] Direct OpenAI-compatible call
```
Theory sources come from `revamped_webapp.load_theory_notes()` (same taxonomy as the portal, BOOKS/ skipped); guidelines from `sent_summaries.json` → `recommendation_blocks` + `key_pearls`. Each question is validated (4–5 unique options, answer in range, no "all/none of the above", **every wrong option within ±10 characters of the correct option's length** (`acumen_core/mcq_quality.py`; one LLM retry that rewrites only the options, then the question is dropped), explanation ≥30 chars, deduped stem) and saved as `status: "published"` (auto-publish: live on the portal at next push). Re-running replaces a changed source's previous questions (matched by the ledger's ids), but never hand-seeded ones: questions with `origin: "seed"` are kept.

**Hand-seeded MCQs (Dec 2026 jump-start):** 201 questions (3 per theory note, 67 notes, statistics notes and BOOKS excluded) were written directly into `output_files/mcqs/{System}/{Subtopic}.json` without the LLM pipeline. They carry `origin: "seed"`, deterministic uuid5 ids, exactly 4 options with the answer spread evenly over A–D, a 50–100 word `explanation`, and a 1–2 line `pearl` (optional field on any question; shown under the explanation in the portal's tutor/review views and the console MCQ card/editor, `pearl` is console-editable). Each `source.ref` equals the portal's note `rel`, so the topic hub counts them and the "Read: note" button works. They are not in `mcq_ledger.json`; the generator will add its own questions alongside them.

### `ingest_watcher.py` — Drop-folder Pipeline (watch → production)
```
python ingest_watcher.py                # watch DROP_FOLDER (default command; watchdog events + polling fallback)
python ingest_watcher.py once           # process pending drops, push, exit  (--file NAME for one file)
python ingest_watcher.py status         # pending drops, incomplete/failed files, recent runs

--dry-run     Print the plan, run nothing (no log writes)
--no-push     Process but do not git push (also INGEST_AUTO_PUSH=0)
--force       Re-run every step even if unchanged
--llm openrouter|gemini   Provider profile for EVERY step incl. classification (default PIPELINE_LLM)
--no-preflight  Skip the startup key check
--verbose
```
Commands: `watch` (default) · `once` · `retry` (clear blocked flags after fixing a key, then process) · `status` (provider + model per task, pending, failures, BLOCKED files). **Startup preflight** prints the model per task and verifies every key needed by the chosen provider with one tiny live call each; a missing/invalid key aborts before anything is processed. **No retry loops / no hangs:** a hard error (bad/missing key, no credit, unknown model) blocks that file immediately; any other failure (incl. rate limits, timeouts) blocks it after 3 attempts per content hash; blocked files are skipped until the note is edited, or `retry`/`--force`. Preflight only *fails* on missing keys, a missing `google-genai` SDK (Gemini) or hard live errors — timeouts/429/empty replies are warnings, so a flaky network at boot doesn't stop the watcher. Step success = process exit code (never log text, since recovered key failovers print `[X]`); each step has a timeout (`INGEST_STEP_TIMEOUT`, default 1800 s) and each LLM request `LLM_REQUEST_TIMEOUT` (default 240 s). `flashcard_engine.py`, `theory_pearls.py` and `mcq_generator.py` exit 1 when output is missing or broken.
Per file, strictly one at a time (single-writer `ingest.lock`): **place** (copy to `output_files/Theory MDs/`, overwriting an already-classified copy) → **classify** (`classify_theory.py --file`, → `{System}/{Subtopic}/`; on failure the flat copy is removed so unclassified notes never reach the portal) → three independent engines run **concurrently** (own script, model and output validation; a failure retries only that engine): **flashcards** (`flashcard_engine.py --file <rel>`: authored `**Q:**/**A:**` pairs become cards with no LLM; fewer than 15 pairs → LLM writes atomic cards; cards with empty fronts, oversized backs, pasted tables or duplicates are dropped; <5 valid → nothing written, exit 1; `--force` replaces the note's old engine cards; `--audit` lists broken notes), **pearls** (`theory_pearls.py --file <rel>`), **mcqs** (`mcq_generator.py --source theory --file <rel> --per-source MCQ_PER_NOTE`, auto-published) → incremental **linker**. After all pending files and `INGEST_QUIET_SECONDS` of quiet it publishes ONCE: `git add -A` of an **explicit allowlist only** (Theory MDs, flashcards store + index, mcqs, related_links, pearls.json, the ingest/MCQ/flashcards/links ledgers — never code or `.env`; local code edits stay unpushed) → commit → `git pull --rebase --autostash origin main` (conflict ⇒ `rebase --abort`, logged, nothing pushed) → `git push origin HEAD:main`, treated as done only when `git rev-list origin/main..HEAD` is 0 (retried next quiet window otherwise) → Vercel redeploy. Notes are keyed by file name; a duplicate name in another drop subfolder is ignored with a warning. Files are detected only after size+mtime are stable (`FILE_STABILITY_WAIT`); `~$*`, dotfiles, `.tmp`, `.crdownload` ignored. Idempotent: same content = no-op; edited content (same file name) regenerates derived content in place. A failed step is logged (`master_error_list_*`, `ingest.log`), the source is copied to `quarantine/{date}/errors/`, other files continue, and only failed steps retry (10-min back-off in watch mode). Removing a file from the drop folder never deletes published content. **Progress/cleanup:** every step prints `[..]` start, a heartbeat every `INGEST_HEARTBEAT_SECONDS` (elapsed + the script's last line) and `[OK]/[X] (Ns)`; the linker prints `LINKING...`. After a push that leaves nothing unpushed, `delete_published_sources` removes each dropped `.md`/`.html` only if all steps are ok, the dropped file is unchanged, the placed copy (html + md for an HTML topic) is byte-identical, git-tracked and committed; otherwise it stays and the log says why. An identical re-drop of an already published file is removed on the next scan (ledger `published` = sha256). `INGEST_DELETE_SOURCE=0` disables. Caveats: the console's push worker and the watcher can both touch git (the watcher retries on `index.lock` contention); editing a note regenerates its flashcards/MCQs with new ids (per-user SM-2 progress, MCQ history and open reports for the old ids are orphaned, and a console-rejected question returns as published).

### Interactive HTML topics (Topics section)

One topic may be a single self-contained `.html` file instead of markdown. Stored in the same tree: `output_files/Theory MDs/{System}/{Subtopic}/Name.html` **plus a generated `Name.md` sidecar** (`acumen_core/html_to_md.py`, marker comment `<!-- generated from Name.html -->`). The sidecar is what every pipeline step already reads (classify, flashcards, pearls, MCQs, linker, search, word counts, print), so ids, decks, pearls and MCQs behave exactly as for markdown topics. Never edit the `.md`; change the HTML and re-ingest.
- **Authoring:** the project skill `.claude/skills/hackccm-html-topic/` (`SKILL.md`, `contract.md`, `template.html`) generates HTML with built-in light/dark colour schemes (CSS variables, `[data-theme="dark"]`, `prefers-color-scheme`, `hcTheme` message listener, standalone toggle hidden when `html[data-embedded]`). Validate with `python scripts/validate_topic_html.py file.html`.
- **Gates:** a contract error or a sidecar under 150 words / without `##` sections blocks the file (ledger `blocked`, quarantined) until the HTML is edited; a changed hash resets it.
- **Ingest:** drop `Name.html` in `DROP_FOLDER`. `place` validates (contract errors fail the step), writes the sidecar and (after `classify_theory.py` moves the sidecar into `{System}/{Subtopic}/`) copies the HTML beside it. The ledger key is the HTML file name and its sha256; a drop folder holding `X.md` and `X.html` uses the HTML (duplicate key warning). Manual placement: copy the HTML into the tree, run `python -m acumen_core.html_to_md --all`, add a `theory_notes_meta.json` entry.
- **Portal:** `portal/loaders.py load_theory_notes` pairs `X.md` with `X.html` (one note, `fmt: "html"`, `html_rel`); an orphan `.html` without a sidecar still lists (stdlib text fallback, no bs4 needed at runtime). `GET /api/redefined/note` adds an `html` field only for `fmt:"html"` notes; `_note_index` carries `fmt`. `portal_static/redefined.js` (`mountHtmlTopic`, `hcBridge`) renders it in `<iframe sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox">` **without `allow-same-origin`** (the HTML cannot reach portal cookies, storage or API), injects a bridge into `srcdoc`, and talks to it by `postMessage` (messages carry a per-mount token, accepted only from that frame): content height (frame auto-grows, the portal page scrolls, reading progress/Mark as read use `#noteBody`), `h2/h3` list (portal "On this page" rail, active section, click scrolls the portal), in-page `#` links, and `{hcTheme}` on load and on every portal theme toggle. A−/A+ is hidden for HTML topics; Print uses the sidecar. **Table viewer:** the bridge adds an Expand button under tables with 4+ columns or horizontal overflow (`data-noexpand` opts out) and posts `{t:'tbl', i}`; `openTableView(i)` re-parses the topic HTML (`HF.html`, DOMParser, no scripts), takes the page `<style>` blocks and the i-th table, and shows it in `#tblView` (`<iframe sandbox="">`, a translucent close button floating over the top-right corner so the content gets the full width, Esc, Android back via a pushed history entry). On coarse-pointer portrait screens it requests fullscreen on `<html>` + `screen.orientation.lock('landscape')`; if refused the overlay is rotated 90° with CSS (`.tblv.rot`). No change to the HTML files.
- **Console:** `dashboard/modules/theory.py` lists an HTML topic once (row `fmt:"html"`), refuses markdown edits to its sidecar, and moves/deletes the HTML with it. `classify_theory.py scan_notes` and `acumen_core/linking.py entity_catalog` skip `.html` files.
- `bs4` is needed only on the pipeline machine (`requirements-pipeline.txt`); the Vercel portal never imports it.

### `theory_pearls.py` — Pearls from Theory Notes
```
python theory_pearls.py [--file "Pulmonology/ARDS/x.md"] [--spec Pulmonology] [--max N] [--force] [--dry-run] [--llm openrouter|gemini]
```
Reads classified notes (`output_files/Theory MDs/{System}/{Subtopic}/*.md`, `BOOKS/` skipped), chunks to ≤4×7.5K chars, runs `execute_pearl_extraction`, replaces that note's earlier pearls (same `file_name`) and appends via `generator.append_pearls_to_json`.

### `esbicm_parser.py` — ESBICM Trial Parsing
```
--pdf-path PATH    Override PDF location
--debug            Debug logging
--max-trials N     Cap at N trials
```
Parses the ESBICM "Recent and Landmark Trials" PDF using PyMuPDF, outputs to `esbicm_trials/` (raw set, archived at `archive/trials_raw/esbicm_trials/` since 2026-12-08; `ESBICM_TRIALS_DIR`).

### `condense_trials.py` — Trial Condensation
```
--model deepseek|tencent   LLM model (default: tencent via OpenRouter)
--single Path              Process one trial file
--max N                    Cap at N trials
```
Reads raw scraped trials from `trials_database/`, condenses via LLM, saves to `trials_database_condensed/` (raw set, archived at `archive/trials_raw/trials_database_condensed/` since 2026-12-08; `CONDENSED_TRIALS_DIR`).

### `scripts/unify_trials.py` — Unified Trial Store (X-13)
```
python scripts/unify_trials.py                       # build/refresh output_files/trials/ (idempotent; rerun writes 0 files)
--dry-run                                            # report only, write nothing
--digest esbicm|arms|conflicts                       # print review digests used when writing curation
--validate                                           # schema-check the committed store (required fields, result enum, unique ids, alias collisions, plot sanity); exit 1 on errors
```
Inputs: `ESBICM_TRIALS_DIR`, `CONDENSED_TRIALS_DIR` (both under `TRIALS_RAW_DIR` = `archive/trials_raw/`), `TRIALS_CURATION_DIR` (`trials_curation/`, applied in file-name order: `merge`, `group_alias`, `exclude`, `duplicate`, `id`, `doi`, `patch`). Output: `UNIFIED_TRIALS_DIR` / `UNIFIED_TRIALS_INDEX_FILE`. Each record carries `provenance.check` (`pubmed` | `reviewed` | `source`). To change content: edit `trials_curation/`, rerun, commit `output_files/trials/`. Changing a record id re-keys `trial:` bookmarks unless the old ESBICM slug stays in `esbicm`.

### `acumen_core/linker.py` — Cross-Linking (papers ↔ guidelines ↔ theory ↔ decks)
```
python acumen_core/linker.py                 # interactive: inline [G]emini / [O]penRouter choice
--llm gemini|openrouter                      # pick provider explicitly (no prompt)
--no-prompt                                  # skip the G/O prompt (default: openrouter)
--tag-only                                   # tags only, skip LLM edge pass
--edges-only                                 # edge pass only for already-tagged entities
--force                                      # recompute everything (ignore ledger)
--max N                                      # cap at N entities (0 = unlimited)
--dry-run                                    # preview only, no writes
--api-key K --model M [--base-url U]         # direct OpenAI-compatible call
--verbose                                    # detailed logging
```
Incremental cross-linker. For each entity (paper/guideline from `sent_summaries.json`, theory note from `output_files/Theory MDs/`, flashcard deck from the unified store) it: (1) LLM-assigns topic tags (hashtag backbone, matched to `subtopics.json` vocab), (2) builds a bounded candidate shortlist (same system / same subtopic / shared tags), (3) runs a cheap LLM edge pass picking top relations with a fixed reason label (`same topic | guideline recommendation | complementary | background theory | practice deck | shared concept`). Edges persist in `output_files/related_links.json`; progress in `links_ledger.json` (content sha256 → skip unchanged). Re-runs only touch NEW/CHANGED entities (matched against the full catalog: new files link to new + old), prune deleted ones, and checkpoint-save every 50 tags / 25 edges. Interactive starts ask for the provider inline — `G` = Gemini (`GEMINI_LINKING_MODEL`, default `gemini-3.1-flash-lite`), `O` = OpenRouter (`LINKING_LLM_MODEL`, default `openai/gpt-oss-20b`); Enter defaults to O, and non-interactive runs (pipes, `--no-prompt`, `--dry-run`, explicit `--llm`) never prompt. `linker.lock` is a single-writer lock so concurrent generator/linker runs can't corrupt `related_links.json`. Portal (`revamped_webapp.py`) embeds the merged forward+reverse index as `RELATED_INDEX`/`RELATED_CATALOG` and shows a **Related** button (paper/guideline reader, pearl reader, theory note header, deck header) opening a grouped modal — Papers & Guidelines / Theory Notes / Flashcard Decks / nested Pearls — with a reason-label filter (no timestamps shown). Core logic in `acumen_core/linking.py` (`entity_catalog`, `assign_tags`, `candidate_shortlist`, `llm_pick_edges`, `related_index`).

**Auto-linking in generator.py**: every `generator.py` run (any mode; in watch-mode also on Ctrl-C exit) triggers an incremental cross-linking pass when it finishes, so new/updated content is automatically linked to the whole catalog — `--no-link` skips it, `--dry-run` never runs it, and the generator forwards its own `--llm gemini` choice to the linker (no prompt, never blocks). Since the ledger is content-hashed, a fully-linked catalog makes that pass a no-op.

## Data Flow Summary

```
.md dropped in DROP_FOLDER  (ingest_watcher.py)
    ├─ place → classify_theory.py → output_files/Theory MDs/{System}/{Subtopic}/x.md
    ├─ flashcard_engine.py → output_files/flashcards/
    ├─ theory_pearls.py → pearls.json
    ├─ mcq_generator.py → output_files/mcqs/   (auto-published; users can report → console MCQs)
    ├─ acumen_core/linker.py → output_files/related_links.json
    └─ quiet window → commit allowlisted outputs only → rebase → push origin HEAD:main → Vercel redeploy
```

```
PDF in input_pdfs/
    │
    ▼ Pass 1 (generator.py)
    ├─ Read PDF text (pypdf)
    ├─ OCR fallback if enabled & text < 150 chars
    ├─ Optional figure extraction (Gemini Vision)
    ├─ Chunk if > 400K chars
    ├─ LLM extraction (EXTRACTION_SYSTEM_PROMPT schema)
    ├─ Merge chunks if needed
    ├─ Enrich with markdown emphasis
    ├─ Normalize specialty & type to controlled vocab
    ├─ Save to output_files/{System}/{Type}/{file}.json
    ├─ Log to sent_summaries.json + sent_summaries.xlsx
    └─ Move PDF to quarantine/
        │
        ▼ Pass 1.5 (generator.py) — AUTO SUBTOPIC CLASSIFICATION
        ├─ classify_subtopic() on the subtopics.json vocab
        ├─ openrouter → SUBTOPIC_LLM_MODEL (openai/gpt-oss-20b)
        │  gemini   → GEMINI_SUBTOPIC_MODEL (gemini-3.1-flash-lite)
        ├─ Write subtopic into summary JSON + sent_summaries.json
        └─ Append to subtopic_mapping.json (cumulative registry)
            │
            ▼ Pass 2 (generator.py or maintainer.py)
            ├─ Build markdown from JSON
            ├─ LLM pearl extraction (openai/gpt-oss-20b)
            └─ Append to pearls.json
                │
                ▼ Portal (revamped_webapp.py → webapp_google.py → redefined_ui.py → webapp_redefined.py → Vercel)
                ├─ Reads sent_summaries.json for articles
                ├─ Reads pearls.json for pearls
                └─ Reads output_files/trials/trials_index.json for trials
```

## Key Conventions
- **All paths** use `acumen_core.config` constants — never hardcoded strings
- **JSON writes** use `tracking.save_json_atomic()` or `storage.write_json_atomic()` (atomic tmp + replace)
- **Error logging**: monthly rotation to `master_error_list_YYYY-MM.txt` (JSONL)
- **Specialties** (23): Cardiology, Pulmonology, Infectious Diseases, Neurology, Nephrology, Gastroenterology, Hematology, Hepatology, Immunology, Sepsis, Trauma, Endocrinology, General, Multisystem, Nutrition, Obstetrics And Gynecology, Rheumatology, Toxicology, Oncology, Surgery, Cardiothoracic, Vascular, Other
- **Type values**: Review, RCT, Meta-analysis, Guideline, Observational, Case Series, Trial, Other
- `SPEC_COLORS` in `revamped_webapp.py` is a leftover palette dict (24 entries); the old dashboard that used it was removed
- **Sent summaries tracking**: dual-tracked in both JSON + Excel
- **Subtopics**: auto-assigned via LLM during generation (generator Pass 1.5 — see `classify_subtopic()` in `acumen_core/llm.py`); stored in `subtopics.json` (master vocabulary, its keys = the specialty list) + `subtopic_mapping.json` (auto-filled registry). Retired manual tools (`subtopic_mapper.py`, `bulk_subtopic_classifier.py`, `specialties.txt`/`subtopics.txt`, `pending_subtopics.json`) are quarantined under `quarantine/{date}/subtopic-mapping/`.
- **LLM provider fallback**: OpenRouter pass chains try their primary then fallback model; Gemini chains primary key then backup key (no Together/DeepSeek remnants)
- **File naming**: output file = `{basename}.json` (same stem as PDF). pearl `file_name` = `{basename}.json`
- **Audit trail**: `generator.log`, `.console_edits.log`, `master_error_list_*.txt`

## Dependencies (requirements-pipeline.txt = full; requirements.txt = slim Vercel portal: fastapi, requests, python-dotenv, openpyxl)
```
pypdf, together, openai, python-dotenv, openpyxl, google-genai,
PyMuPDF, pdf2image, pytesseract, fastapi, uvicorn, requests, beautifulsoup4
```

## Vercel Deployment
- Entrypoint: `webapp_redefined.py` (see `vercel.json`) — imports `webapp_google` (Google OAuth landing + routes on `revamped_webapp.app`), then `redefined_ui` (copies those routes, serves the theory-first UI at `/`). Import order matters: `redefined_ui` copies routes at import time.
- Loader cache: `portal.loaders._cached_loader` (re-exported as `revamped_webapp._cached_loader`) keeps `load_approved_ledger`, `load_pearls`, `load_flashcard_decks`, `load_theory_notes`, `load_related_links` (and `redefined_ui._load_mcq_store`) in memory. On Vercel (`VERCEL` set, read-only FS) results live for the instance; locally they reload when any read file's mtime/size changes. Returned objects are shared — never mutate them; `fn.uncached()` bypasses the cache.
- HTTP caching: `redefined_ui._RevalidateMiddleware` adds a weak `ETag` + `Cache-Control: private, no-cache` + `Vary: Cookie` to every 200 GET response (304 on matching `If-None-Match`). It skips responses that set cookies or already set `Cache-Control`. Never send `public`/`s-maxage` on authenticated responses — Vercel's edge would share them across users.
- Page assets: the SPA's CSS/JS live in `portal_static/redefined.css` and `portal_static/redefined.js` (`PORTAL_STATIC_DIR` in `acumen_core/config.py`), loaded into memory at import and served by `redefined_ui` at `GET /assets/{name}?v=<sha256[:12]>`. With the matching `v` they are sent `public, max-age=31536000, s-maxage=31536000, immutable`; `PAGE_HTML` is the 11 KB shell with the hashes substituted. Edit the JS/CSS in those files, not in `redefined_ui.py`. The tiny theme script stays inline in `<head>` to avoid a flash of the wrong theme.
- Rollback to the old UI: point `vercel.json` back at `webapp_google.py`
- URL: `hack-ccm-acumen-microlearning.vercel.app`
- Serves the public knowledge portal with guidelines, pearls, and trials views

## Console Dashboard
- `dashboard_app.py` → `http://localhost:8878/console`
- Mobile-first vanilla ES-module SPA (no build step): `dashboard/static/index.html` + `css/{tokens,app}.css` + `js/{app,api,ui,store,list}.js` + `js/views/{overview,content,mcqs,system}.js`. Design tokens match the learner portal (`redefined_ui.py`), light/dark. Desktop = left rail, mobile (<860px) = bottom tab bar + bottom-sheet editors. Installable PWA (`manifest.webmanifest`, `sw.js`).
- **MCQ Review** (`dashboard/modules/mcqs.py`, explicit `/console/api/mcqs*` routes): questions are auto-published; the new console's MCQ view is a triage queue (learner-reported first, then browse-all) with edit / reject / restore / dismiss-reports, keyboard shortcuts (R reject, K keep, E edit, arrows). Edits are saved locally and pushed with the ⬆ button.
- **Tailscale/mobile hosting**: `python dashboard_app.py --host <tailscale-ip> --no-reload` (or `tailscale serve`). Set `CONSOLE_TOKEN` in `.env` to require a shared secret (`/console?token=…` sets a cookie; API also accepts `X-Console-Token`); unset = open (as before).
- **Theory tab**: lists the notes in `output_files/Theory MDs/`, edit/preview/save/move/delete, coverage filter (No flashcards / No MCQs), and bulk or per-note **Generate…** for flashcards and/or MCQs.
- CRUD for summaries, pearls, flashcards, theory
- Cascade reclassification when summary system/subtopic changes
- Git push from UI via async `PushWorker`
- Backup/restore system
- Audit log viewer
## MCQ reports
Portal users can report an MCQ (`POST /api/redefined/mcqs/report`, reasons: wrong_answer|unclear|outdated|typo|other). Reports are stored in the shared KV as `mcqreport:{qid}:{user-hash}` (one per user per question), so the console sees reports made on production. Console → **MCQs** section (`dashboard/modules/mcqs.py`, `/console/api/mcqs*`) lists reported questions first (⚑ count), and lets an admin Reject (hide, `status: "rejected"`), Restore, or Dismiss reports. Reject/Restore edits the store file and must be pushed (console push) to take effect on prod.
