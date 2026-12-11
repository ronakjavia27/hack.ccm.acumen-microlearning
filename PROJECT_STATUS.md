# PROJECT_STATUS

_Last updated: 2026-12-07 · docs synced after HTML topics, table viewer, Serendipity and specialty-first landings (on `main`)_

## Snapshot

| Item | State |
|---|---|
| Production | Vercel, deploys from `main`; entrypoint `webapp_redefined.py` |
| Content (counted on disk and via the local bootstrap smoke test) | 284 summaries/guidelines · 3,242 pearls · 72 theory notes served by the portal loader (bootstrap) · 10 flashcard decks · 130 flashcards · 201 MCQs (all hand-seeded, `origin:"seed"`) |
| Latest content/UI work | Interactive HTML topics + table viewer, Serendipity (pearls, cards), specialty-first Cards/Topics (2026-12-07); MCQ seeding + option-length gate, pearl browser cache, skeuomorphic flashcards + activity monitor (see `git log`) |
| Theory notes (measured 2026-12-07 via `load_theory_notes`) | 20 served by the loader, 12 of them interactive HTML (`fmt:"html"`); the earlier "72" figure in this file was not reproduced by this run; difference not investigated (see uncertainty 3) |
| Automated tests / CI | **none** |
| Docs | `AGENTS.md` (reference), `docs/*` (architecture, features, dependency map, changelog), `.claude/skills/*` (workflows) |

## Documentation baseline (this change)

Created: `docs/ARCHITECTURE.md`, `docs/FEATURES.md`, `docs/DEPENDENCY_MAP.md`, `docs/CHANGELOG.md`, `PROJECT_STATUS.md`, `.claude/skills/feature-change/SKILL.md`, `.claude/skills/architecture-audit/SKILL.md`. Updated: `CLAUDE.md`. No application code was touched.

## Pending work (needs the owner's decision — nothing here has been started)

| # | Item | Why | Suggested first step |
|---|---|---|---|
| 1 | Rotate the Gmail app password in `syncer.py` and move it to `.env` | Secret is committed in git history (R1) | Rotate at Google first; code change second |
| 2 | Validate Google ID token audience; whitelist OAuth `redirect` (R3) | Auth bypass / session leak risk | Small, isolated change in `webapp_google.py` — run `feature-change` |
| 3 | Decide the single source of feature-flag defaults (R4) | Same user sees different access in portal vs console | Pick portal-redefined behaviour as canon, centralise in `portal/auth.py` |
| 4 | Remove or regenerate stale `Dockerfile` (R2) | Cannot build | Decide if Docker is still wanted |
| 5 | Add a minimal smoke-test script (import app, hit bootstrap/progress/MCQ with a test user, `KV_LOCAL=1`) | Zero regression coverage (R11) | New `scripts/smoke_portal.py`; wire into the `feature-change` skill |
| 6 | Reconcile `AGENTS.md` / `FILE_INDEX.txt` / `HOW_TO_RUN.txt` with reality (R12) | Lists ~6 scripts that do not exist | Mark trial scripts as "external/not in repo" or restore them |
| 7 | Make theory-note id unique (use `rel`) (R7) | Progress/bookmarks collide on duplicate file names | Needs a progress-key migration plan |
| 8 | Delete `data/auth_kv.json` from git (R5) | Stale test sessions/hashes tracked | Confirm nobody uses it |
| 9 | Note-bundle migration (HTML + sidecar + generated items -> one bundle per note) | Editing an HTML orphans its cards/MCQs/pearls; double storage; static pages | **In progress, owner-approved phase by phase.** Phase 0 (golden snapshot, inventory) and Phase 1 (`acumen_core/note_bundle/`, library only, not wired) and Phase 2 (chat skill `.claude/skills/hackccm-note-bundle/`, validator, 2 worked examples) are done in code; **Gate G2 is pending the owner** (author one new topic in chat with the uploaded zip; both validators must agree). Next: Phase 3 seed bundles. Open decisions Q1-Q7 (incl. the 8 extension-less legacy notes) are in the plan. See `docs/NOTE_BUNDLE_SPEC.md` and the CHANGELOG |

## Architectural risks

Ranked by impact. Every item was verified in code on 2026-12-07 unless marked.

| ID | Severity | Risk | Evidence |
|---|---|---|---|
| R1 | **High** | A Gmail SMTP username + app password is hard-coded and committed. It is in git history even if removed now. (Value deliberately not repeated here.) | `syncer.py:76-80` |
| R2 | Med | `Dockerfile` runs `master_app.py` (does not exist), `COPY .env .` (fails without it, bakes secrets if present), installs the **slim** `requirements.txt` (no pipeline deps). Image cannot work. | `Dockerfile`; `ls master_app.py` → missing; `.gitignore` lists `master_app.py` |
| R3 | **High** | Google sign-in: `POST /api/auth/google` verifies the ID token via `tokeninfo` but **never compares `aud` to `OAUTH_CLIENT_ID`**, so a valid Google ID token minted for any other app is accepted. `redirect` from the query string is stored unvalidated and the session id is appended to it (`?hackccm_sess=<sid>`), so a crafted link can send a live session id to an arbitrary host; the landing JS then sets the session cookie non-HttpOnly. Exceptions return tracebacks to the client. | `webapp_google.py` lines ~148-153, 184-186, 311-372, 454-457 |
| R4 | Med | Feature-flag logic exists three times with different defaults: `portal/auth.py` (`theory` default **off**, flags incl. `bookmarks`), `redefined_ui._has_feature` (`theory` default **on**), `dashboard/modules/accounts.py` (default off, **no `bookmarks`** flag). The console "defaults" screen therefore shows a different truth from what learners get. | the three files |
| R5 | Med | `data/auth_kv.json` is tracked: test accounts with password hashes, session ids and OAuth state. | `git ls-files data` |
| R6 | Med | Password hashing is one round of salted SHA-256; no rate limiting on login/signup; `/api/debug` is unauthenticated (leaks KV backend + VERCEL flag); local-dev mode auto-logs in as admin whenever `VERCEL != "1"` (any non-Vercel deployment, including the Dockerfile, is open admin). | `portal/auth.py:20-60,190-260` |
| R7 | Med | Theory note `id` is the **file name only**; the same name in two folders collides in progress (`PR.notes[id]`), bookmarks and `/api/redefined/note`. Editing a note also regenerates card/MCQ ids, orphaning user progress (already documented in AGENTS.md). | `portal/loaders.py` (`"id": fn`), `redefined_ui.redefined_note` |
| R8 | Low-Med | `/api/redefined/bootstrap` ships the entire catalog **including every flashcard's text** on each session; payload grows linearly with content (ETag only saves repeat loads). `/api/redefined/mcqs` returns answers to the client by design. | `redefined_ui.py:286-338` |
| R9 | Low | `package.json` deps (tailwind, puppeteer, @vercel/analytics) are not imported anywhere in the repo. | grep of `*.js`/`*.py`/`*.html` |
| R10 | Low-Med | Legacy `GET /api/search` walks every `*.json` under `output_files/` per request (includes MCQ, flashcard and link files; `output_files/trials/` is skipped since Phase 3) and substring-matches via `extract_search_text`; slow and returns non-summary files. The SPA search is client-side and `redefined.js` never calls `/api/search` (grep-verified), so the route is dead weight for the current UI. | `portal/content.py:134-160` |
| R11 | **High (process)** | No tests, no CI. `scripts/test_auth.py` re-implements the hash inline and never imports portal code, so it cannot catch regressions. SM-2, scoring and digest logic exist only in browser JS with no tests. | repo tree |
| R12 | Med | Doc/config drift: `AGENTS.md` and `FILE_INDEX.txt` list scripts that do not exist (`esbicm_parser.py`, `condense_trials.py`, `build_trials_organsystem.py`, `generate_preview.py`, `scrape_foundational_trials.py`, …) so the raw ESBICM/condensed trial data has no producer in the repo (the portal now reads `output_files/trials/`, built in-repo by X-13 `scripts/unify_trials.py` from that raw data + `trials_curation/`); `config.py` points at missing `trial_condensation_prompt.md` / `specialties.txt`; `webapp_redefined.py` docstring promises a `/classic` route that does not exist; production domain is `hackccm.vercel.app` in code (`PRODUCTION_DOMAIN`) but `hack-ccm-acumen-microlearning.vercel.app` in AGENTS.md; `.env.example` omits `OAUTH_CLIENT_ID/SECRET`, `KV_*`, `CONSOLE_TOKEN`, `MCQ_DIR`, `THEORY_PROCESSED_DIR`, `LINKING_LLM_MODEL`. | see FEATURES.md §E |
| R13 | Med | Two independent git pushers: the console `PushWorker` runs `git push origin HEAD` (whatever branch is checked out) and `ingest_watcher` runs `git push origin HEAD:main`; no mutual lock beyond retry on `index.lock`. | `dashboard/storage.py:~272`, `ingest_watcher.py:342-380` |
| R14 | Low-Med | Hidden couplings: `mcq_generator` imports the whole portal app to read notes; `theory_pearls` imports `generator`; `ingest_watcher` and console `theory.py` call other pipelines via CLI flags (an untyped API); streak is computed in local time in JS but UTC in `redefined_admin_user`; four separate atomic-JSON writers; the theory taxonomy rule is duplicated in `portal/loaders.py` and `dashboard/modules/theory.py`. | DEPENDENCY_MAP §1-2 |
| R15 | Low-Med | HTML topics: the table viewer's full-screen landscape on phones relies on `requestFullscreen` + `screen.orientation.lock`, which was only tested in desktop Chromium emulation; the CSS-rotate fallback is the verified path. The table index sent by the frame must match document order in the stored HTML (re-parsed with DOMParser). | `portal_static/redefined.js` `openTableView`, `tvLayout`; `docs/CHANGELOG.md` 2026-12-07 |
| R16 | Low | HTML topic authoring depends on the pipeline PC having `beautifulsoup4` (`requirements-pipeline.txt`); without it the watcher cannot convert and the file fails its place step. The generated `.md` sidecar is overwritten on re-ingest, so manual sidecar edits are lost (console refuses them). Contract limits (400 KB, no external resources) are enforced only by the watcher and `scripts/validate_topic_html.py`, not by the portal. | `ingest_watcher.py`, `acumen_core/html_to_md.py`, `dashboard/modules/theory.py` |
| R17 | Low | Serendipity seen sets are per device in `localStorage` (not in KV): a new device or cleared storage starts over, and they are not visible to the admin Users page. Regenerated pearl ids / card uuids leave stale entries (harmless). Cards/Topics landings now open on specialty tiles, so saved habits and links without `spec` change behaviour; deep links with `spec` work. | `portal_static/redefined.js` (`sgKey`, `cardsSpec`, `VIEWS.topics`) |
| R18 | Low-Med | Study history (`user:{email}:history`) grows per user: at most 40 entries/day over 400 days (about 1.5 MB worst case, far less in practice) in one KV value that is read and rewritten on each PATCH carrying events. Admins see the last 14 days per user. Days before 2026-12-07 keep only counts. Count and history use the client's local date (accepted within 1 day of UTC), so a device with a wrong clock can write a neighbouring day; the trace and streak now follow the user's local day instead of UTC. | `redefined_ui.py` `_history_merge`, `HISTORY_*`; `portal_static/redefined.js` `hist`, `bump` |
| R19 | Low-Med | Unified trials (X-13): 10 of 326 records are still `check: source` (unmatched in PubMed: DIABOLO, 3MG, CHASTER, FAST, Jones 2017, Besson 1995, IST, NASCIS III, ELAD [no abstract], Keays 1991); 227 are `pubmed`-checked and 89 `reviewed`; the 10 `source` records have `status: draft` and are admin-only (everyone with `trials` sees the other 316; the `condensed_trials` flag was retired in Phase 4, stored per-user values are inert); `trials_curation/` is hand-authored JSON whose `id`/`merge`/`exclude` entries decide record ids, so editing them can re-key `trial:` bookmarks (old ESBICM slugs are kept as aliases). The raw ESBICM and condensed directories live in `archive/trials_raw/` and are read only by the converter and are excluded from the Vercel bundle (`.vercelignore`, Phase 5; preview deploy not yet checked); the legacy `/api/trials*` and `/api/condensed-trial*` routes were removed in Phase 3; `python scripts/unify_trials.py --validate` guards the store. | `scripts/unify_trials.py`, `trials_curation/`, `portal/loaders.py` unified helpers |

## Areas where mapping is still uncertain

1. **Pipeline internals not read line-by-line:** `generator.py` (1,238 lines), `maintainer.py` (1,416), `syncer.py` (653), `acumen_core/llm.py` (799), `acumen_core/flashcards.py` (1,013). Their imports, CLI and outputs are verified; internal edge cases are taken from `AGENTS.md`.
2. **Console front-end** (`dashboard/static/js/**`) was inventoried by file and API surface, not traced call-by-call.
3. **Theory note count:** the portal loader serves 72 notes (any extension, `BOOKS/` skipped); a plain `*.md` count found 58 and AGENTS.md says 67 notes carry MCQs (statistics notes excluded). The three numbers measure different things and were not reconciled.
4. **Legacy routes with no SPA caller:** grep of `redefined.js` shows it never calls `/api/search` or `/api/pearls` (it calls `/api/trial/`, `/api/summary`, `/api/bookmarks*`, `/api/admin/users*`, `/export/print`). External callers (bookmarks, scripts) were not checked, so do not delete them without confirming.
5. **Production KV contents and Vercel env vars** cannot be seen from the repo; flag defaults in production KV (`auth:access_defaults`) may differ from code defaults.
6. **Trial data lineage** (ESBICM parse → condensed trials) cannot be traced because the producing scripts are absent.
7. **Vercel behaviour at runtime** (cold-start cost of the bootstrap, loader cache sizing) was not measured.
