# hack.CCM — Architecture

> Verified against the code on 2026-12-07 (branch `ccr-ded7e660-c5d5mj`, base `93beb72`).
> Companion docs: [FEATURES.md](FEATURES.md) · [DEPENDENCY_MAP.md](DEPENDENCY_MAP.md) · [CHANGELOG.md](CHANGELOG.md) · `../AGENTS.md` (CLI/config reference).
> Statements tagged **(verified)** were read in code; **(unverified)** were taken from `AGENTS.md` only.

## 1. What the system is

A clinical-microlearning platform for critical care. Three cooperating programs share one git repo and a set of JSON files:

| Program | Entrypoint | Runs where | Role |
|---|---|---|---|
| **Learner portal** | `webapp_redefined.py` → `app` (FastAPI) | Vercel (prod), uvicorn (local) | Serves the SPA and JSON APIs. Read-only over repo content; writes only to the KV store. |
| **Admin console** | `dashboard_app.py` → `/console` (port 8878) | Author's PC (optionally Tailscale) | CRUD over content files, MCQ triage, accounts, git push, backups. |
| **Content pipelines** | `ingest_watcher.py`, `generator.py`, `mcq_generator.py`, `flashcards.py`, `theory_pearls.py`, `acumen_core/linker.py`, `maintainer.py`, `syncer.py` | Author's PC | LLM-generate content into JSON/markdown files, then `git push` to `main`. |

**Note bundles (Phase 5, flag `NOTE_BUNDLES`, default off):** with the flag on, the portal also reads `note_bundles/<uid>/` (`topic.md` + `items.json`): `portal/bundles.py` merges bundle rows into `load_theory_notes`, `/api/redefined/note` renders the page at request time (`acumen_core/note_bundle/read.py`), and a retired note id resolves to its survivor; with the flag off the portal is unchanged. Contract: `docs/NOTE_BUNDLE_SPEC.md`. **Ingest (Phase 6):** `ingest_watcher.py` also takes bundle pairs (`INGEST_MODE`, default both): validate, write `note_bundles/<uid>/`, project the items into the flashcard, MCQ and pearl stores, push `note_bundles/` with the other outputs; no LLM on this path. **Data (Phase 8, committed locally, not deployed):** the repo now holds the 72 migrated notes as `note_bundles/<uid>/` and the flashcard / MCQ / pearl items they own are stamped with `bundle_uid`; legacy theory files remain until Phase 9; the portal reads bundles only when `NOTE_BUNDLES=1`. **Console (Phase 7):** the Bundles view (`dashboard/modules/bundles.py`, `js/views/bundles.js`) lists bundles, edits topic/items (check, server-side preview, projection dry run, history, export of the pair) and saves through the same `ingest.ingest_texts` core as the watcher (stale-`rev` check, no write on a rejected edit); bundle-owned cards, MCQs and pearls are refused by the other console editors, and a file note replaced by a bundle is read-only in Theory.
**Practical topics (2026-12-17):** bundles with `kind: "practical"` live in a separate store root `practical_bundles/<uid>/` (same four files; `PRACTICAL_BUNDLES_DIR`), so no Theory scanner (`portal/bundles.py`, `linking.py`, console theory module, watcher, projection) can see them. `portal/practical.py` reads them with `read.rows` (independent of `NOTE_BUNDLES`) and feeds bootstrap `practical.tiles` (tile = `system`, topics sorted by `order`) and `/api/redefined/note` (rendered with template `p1` = `topic.css` + `topic.p1.css`, shown in the same sandboxed iframe as other HTML topics). The ingester routes a dropped pair by frontmatter `kind` (`ingest.store_for_ent`); the console Bundles module looks a uid up in both roots. Content only: items are empty, so projection is a no-op.

**Interactive guidelines (2026-12-24):** bundles with `kind: "guideline"` live in a third store root `guideline_bundles/<uid>/` (`GUIDELINE_BUNDLES_DIR`), always read by the portal. `portal/guidelines.py` marks the matching ledger rows (`page: true`) and renders the page on request with template `g1`; the SPA mounts it in a sandboxed iframe that fills the reader panel. Guidelines without a bundle still use the saved summary JSON. Cards, MCQs and pearls project into the same stores as Theory items, pointing at the guideline's `source_file`.

**Deployment model: git is the content database.** Content (theory notes, flashcards, MCQs, pearls, summaries, trials, related links) is committed JSON/markdown. A push to `main` redeploys Vercel, whose filesystem is read-only. Only user-generated data lives outside git, in the **KV store** (Upstash Redis in prod, `local_kv.json` locally).

## 2. Technology stack **(verified)**

- **Backend:** Python 3.11, FastAPI (+uvicorn locally), `requests`, `python-dotenv`, `openpyxl` (imported at module top by `acumen_core.tracking`, so required even by the portal).
- **Portal frontend:** one vanilla-JS SPA (`portal_static/redefined.js`, 847 lines, no build step) + `redefined.css`; CDN `marked`, `KaTeX`, Google Fonts; IndexedDB (`hc2`) for the pearl cache; `localStorage` for theme/digest.
- **Console frontend:** vanilla ES modules (`dashboard/static/`), installable PWA (`sw.js`).
- **LLMs:** OpenRouter (default) and Google Gemini via `acumen_core/llm.py`; OpenAI-compatible direct calls via `execute_openai_compat`.
- **Storage:** JSON files in git; Upstash REST KV (`acumen_core/kv.py`) with a local-file fallback.
- **Hosting:** Vercel `@vercel/python` (`vercel.json` routes everything to `webapp_redefined.py`). `requirements.txt` is the slim portal set; `requirements-pipeline.txt` is the full set.
- **Node:** `package.json` lists tailwind/puppeteer/@vercel/analytics; **no code in the repo imports them** (see risk R9).

## 3. Runtime topology

```mermaid
flowchart LR
  subgraph Author_PC[Author's PC]
    DROP[DROP_FOLDER .md] --> IW[ingest_watcher.py]
    PDF[input_pdfs/] --> GEN[generator.py]
    IW --> CT[classify_theory.py]
    IW --> FC[flashcard_engine.py]
    IW --> TP[theory_pearls.py]
    IW --> MG[mcq_generator.py]
    IW --> LK[acumen_core/linker.py]
    GEN --> LK
    CON[dashboard_app.py /console]
  end
  subgraph Git[GitHub main = content DB]
    FILES[(output_files/, pearls.json,<br/>sent_summaries.json, ...)]
  end
  subgraph Vercel[Vercel - read-only FS]
    PORTAL[webapp_redefined.py<br/>redefined_ui + webapp_google + portal/]
  end
  KV[(Upstash KV<br/>users, sessions, progress,<br/>bookmarks, MCQ reports)]
  LLM[[OpenRouter / Gemini]]
  GOOG[[Google OAuth]]
  CT & FC & TP & MG & LK & GEN --> LLM
  IW -- "allow-listed git push" --> FILES
  CON -- "PushWorker: git push origin HEAD" --> FILES
  FILES -- "push to main redeploys" --> PORTAL
  PORTAL <--> KV
  CON <--> KV
  PORTAL <--> GOOG
  Browser[Learner browser SPA] <--> PORTAL
```

Console and portal both talk to the same KV, so MCQ reports and accounts made in production are visible to the console **(verified: both import `acumen_core.kv`)**.

## 4. Portal application assembly (import order matters) **(verified)**

```mermaid
flowchart TD
  S[portal/settings.py] --> A[portal/auth.py]
  S --> L[portal/loaders.py]
  S --> R[portal/render.py]
  A --> B[portal/bookmarks.py]
  A & L & R & S --> C[portal/content.py]
  A & L & R & B & C & S --> RW[revamped_webapp.py<br/>builds app, re-exports every portal name,<br/>LANDING_HTML + GET /]
  RW --> WG[webapp_google.py<br/>adds /api/auth/google*, REPLACES LANDING_HTML]
  WG --> RU[redefined_ui.py<br/>copies routes from revamped_webapp.app except '/',<br/>adds /api/redefined/*, GET /, /assets/*]
  RU --> WR[webapp_redefined.py<br/>app = redefined_ui.app]
```

Hard rules that exist because of how this is wired:
1. `webapp_google` **must** be imported before `redefined_ui`; routes and `LANDING_HTML` are copied/read at import time. Routes added to `revamped_webapp.app` after `redefined_ui` is imported are invisible.
2. `portal/*` never imports `revamped_webapp`. Routers are appended via `app.router.routes.extend(router.routes)`, not `include_router`.
3. `revamped_webapp` re-exports every non-dunder name from the `portal` modules, so `legacy.X` call-sites in `redefined_ui`, `webapp_google`, `mcq_generator` and docs depend on those names existing. Renaming a function in `portal/` silently breaks those consumers.

## 5. Data stores

### 5.1 Git-tracked content (read by the portal; written by pipelines/console)

| Path | Producer | Portal reader | Notes |
|---|---|---|---|
| `output_files/Theory MDs/{System}/{Subtopic}/*.md` + `theory_notes_meta.json` | `ingest_watcher` (place) → `classify_theory.py`; console Theory tab | `portal.loaders.load_theory_notes` | Note `id` = **file name only**; `rel` = path. `BOOKS/` skipped. |
| `output_files/Theory MDs/{System}/{Subtopic}/Name.html` beside generated `Name.md` (interactive topic) | `ingest_watcher` (contract check `html_topic_check`, sidecar `html_to_md`); author skill `hackccm-html-topic` | `load_theory_notes` pairs them (`fmt:"html"`, `html_rel`); `/api/redefined/note` returns the HTML; SPA shows it in a sandboxed iframe | The `.md` sidecar is generated and never hand-edited; it feeds classify, flashcards, pearls, MCQs, linker, search and print. Table Expand viewer is portal-only (no server part). |
| `output_files/flashcards/{System}/{Subtopic}.json` + `flashcards_index.json` | `flashcards.py`, `acumen_core.flashcards`, console | `load_flashcard_decks` (via `fc.load_flashcards_index`/`load_subtopic_file`) | Deck id = `System/Subtopic`; cards have UUID ids. |
| `output_files/mcqs/{System}/{Subtopic}.json` | `mcq_generator.py`, console MCQ editor, hand-seeded | `redefined_ui._load_mcq_store` | `status: rejected` hidden; `origin: seed` preserved by generator. |
| `pearls.json` | `generator.py` (Pass 2), `theory_pearls.py`, console, `maintainer.py` | `load_pearls` | Backfills `system` from `sent_summaries.json`. |
| `sent_summaries.json` | `generator.py`, `maintainer.py`, console | `load_approved_ledger` → `_articles()` | Article `id` in the bootstrap = **array index**. |
| `output_files/{System}/{Type}/*.json` | `generator.py` Pass 1 | `/api/search`, `/api/redefined/guideline` (guidelines only; papers and `/api/summary` removed 2026-12-25) | `_find_summary_json` falls back to a full `os.walk`. |
| `archive/trials_raw/esbicm_trials/esbicm_trials_index.json` + per-trial JSON (archived raw input; index `file_path` is relative to `archive/trials_raw/`; not deployed, `.vercelignore`) | external parser (**script not in repo**) | `scripts/unify_trials.py` only | |
| `archive/trials_raw/trials_database_condensed/{System}/*.json` (archived raw input; not deployed, `.vercelignore`) | external condenser (**script not in repo**) | `scripts/unify_trials.py` only | |
| `output_files/trials/trials_index.json` + `<area>/<id>.json` (`hackccm.trial/v1`), `_report.json` | `scripts/unify_trials.py` from the two sets above + `trials_curation/*.json` (deterministic, no LLM) | `load_unified_trial_index`, `find_unified_trial`, `load_unified_trial`, bootstrap `trials`, `/api/trial/{slug}` | `_report.json` not deployed |
| `output_files/related_links.json` | `acumen_core/linker.py` | `load_related_links` (merged with `linking.entity_catalog()`) | Forward+reverse edges merged at load. |
| `*_ledger.json` | pipelines | not read by the portal | sha256 idempotency state; in `.vercelignore`. |

### 5.2 KV store (not in git) **(verified)**

Commands go to Upstash as a JSON body, never in the URL. `kv_get` returns None only when the key does not exist; a failed read or write raises `KVUnavailable`, which every app turns into 503 (`kv_unavailable_handler`). Never catch it and carry on with empty data: that is how records get overwritten.

| Key | Writer | Content |
|---|---|---|
| `auth:users:{email}` | `portal.auth`, `webapp_google`, console accounts | profile, `password_hash` (`$sha256$salt$hash`), `features`, `is_admin` |
| `auth:session:{sid}` | login/signup/Google | `{email}`, TTL 30 days |
| `auth:access_defaults` | portal + console + `redefined_ui` | feature defaults |
| `auth:oauth:state:{state}` | `webapp_google` | redirect target, TTL 600 s |
| `user:{email}:progress` | `PATCH /api/redefined/progress`, admin reset | `{cards, mcq, notes, activity, last}` |
| `user:{email}:history` | `PATCH /api/redefined/progress` (`history_add`), admin reset/edit of activity | `{date: {entryKey: {k,t,n,c?,at}}}`: what was done each day; read per day by `GET /api/redefined/history?day=`; separate from progress so `GET progress` stays small |
| `user:{email}:bookmarks` | `portal/bookmarks.py` | `{items, folders}` (≤500 items, ≤10 folders) |
| `user:{email}:abx_progress` | `PATCH /api/redefined/abx/progress` | `{best, days, spin, fill, due}`: Antibiotics scores per bug or drug (higher score wins on merge), day results, missed-bug list; ids checked against the card files |
| `mcqreport:{qid}:{userhash}` | `POST /api/redefined/mcqs/report` | one open report per user per question |
| `abxreport:{bug}:{drug}:{site}:{userhash}` | `POST /api/redefined/abx/report` | one wrong-verdict report per user per card row; admin closes it via `POST …/abx/reports/status` |
| `admin:audit` | `redefined_ui._admin_audit` | last 200 admin edits |

`data/auth_kv.json` is a stale committed dump of test accounts (see R5).

## 6. Request lifecycle (portal) **(verified)**

1. `GET /` → `redefined_ui.redefined_home`: no session → `LANDING_HTML` (Google landing); session → `PAGE_HTML` shell that loads `/assets/redefined.{css,js}?v=<sha256[:12]>` (immutable cache).
2. SPA calls `GET /api/redefined/bootstrap` once. It returns the **whole catalog**: articles, pearl topics, trials, decks **including all card text**, note index (no markdown bodies), MCQ index (no answers), colours, feature flags. Per-feature gating happens here (`_has_feature`).
3. Heavy bodies are lazy: `/api/redefined/note`, `/guideline`, `/mcqs?ids=` (returns full questions **with answers**), `/pearls/all` (cached in IndexedDB keyed by `pearl_ver`), `/api/trial/{slug}` (unified `hackccm.trial/v1` record; accepts legacy ESBICM slugs).
4. All progress is computed **client-side** and synced with a debounced `PATCH /api/redefined/progress` (1.2 s, `keepalive` on `pagehide`). The same PATCH carries `activity_date` (client local date for the day count) and `history_add` events; `flush()` returns its promise so the day sheet can flush before reading. The server stores whatever fits the size caps; it does not recompute scores.
5. Every 200 GET passes `_RevalidateMiddleware` (weak ETag, `private, no-cache`, `Vary: Cookie`; 304 on match).
6. HTML topics: the SPA fetches the note (`html` field), builds `srcdoc` with an injected bridge and renders it in `<iframe sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox">` (no `allow-same-origin`); the frame posts height, headings and anchor clicks to the portal with a per-mount token, and the portal posts the theme back. The Expand viewer (`#tblView`, `<iframe sandbox="">`) re-parses the stored HTML with `DOMParser`. Cards and Topics are URL-driven by `spec`; Serendipity seen sets live in `localStorage` only (per user, per device).
7. Loader results are cached per process by `_cached_loader`; on Vercel they never refresh until redeploy, locally they refresh on mtime/size change. Cached objects are shared — never mutate them.

## 7. Calculation / business-logic engines

| Engine | Location | Inputs → outputs | Also implemented in |
|---|---|---|---|
| **SM-2-lite spaced repetition** | `portal_static/redefined.js` `sm2()`, `previewIv()` | card state `{e,i,d,r,l}` + rating 1–4 → new state/due date | **Only here.** Server just stores `{e,i,d,r,l}`. |
| **Deck stats** (due/new/learned/mastered `i>=21`) | `redefined.js` `deckStats()` | progress + decks | Admin summary in `redefined_ui.redefined_admin_user` recomputes *due* separately |
| **MCQ scoring / accuracy** | `redefined.js` `record()`, `mcqResults()`, `mcqTotals()` | answers → `{n,c,a,t}` per question | Admin summary re-sums `n`,`c`,`a` server-side |
| **Activity streak** | `redefined.js` `streak()` (local-date) | `activity{YYYY-MM-DD:n}` (shown in the profile menu) | `redefined_admin_user` streak loop (**UTC date**) — different day boundary |
| **Clinical calculators** | `portal_static/calculators.js` `CALCS`/`run()` (client only) | typed values, alternate units converted to base units, conditional inputs skipped, bounds checked, then each calculator's `compute()` → value, band, notes (or an error for contradictory entries) | **Only here**; no server copy. Each formula is cited and `reviewed:false` until the owner signs it off |
| **Antibiotic cover verdicts** | `antibiotic_cards/cells.json` (written by `python scripts/abx_cards/build.py`; do not hand-edit) | one row per bug, drug and site: verdict, reason, sources; `portal_static/abx.js` derives cover, partner needs and scores from them, and pair cover from each bug's `pairs` and `if_unavailable` text in `bugs.json` | **Only here**. Cards are unsigned until `signoff.by` and `signoff.on` are filled; the route serves them to admins only; learners with Topics access get signed cards |
| **ECMO trainer physiology** | `portal_static/ecmo.html` `run(state)` (client only) | simplified steady-state model of flow, pressures and gases; every number on the page comes from it. Shares nothing with the portal's scoring or progress |
| **Daily digest selection** | `redefined.js` `digestState()`, `pickDay`, `seededShuffle`, `hashStr` | date hash → trial/guideline + 5 cards + 5 MCQs | Server `pearl_of_day` uses `utcnow().toordinal() % n` — separate scheme |
| **Reading progress** (`p`, `r` at ≥92 %) | `redefined.js` `saveReading()` | scroll position | — |
| **Feature gating** | `portal.auth._user_has_feature`; `redefined_ui._has_feature`; `dashboard.modules.accounts` | user.features + KV defaults | **Three copies**, defaults differ for `theory` (see R4) |
| **MCQ quality gate** | `acumen_core/mcq_quality.py` (±10-char option length) | options → issues | Used by generator and console; also described in `AGENTS.md` |
| **Related-links ranking** | `portal.loaders.load_related_links`, `acumen_core.linking.candidate_shortlist`/`llm_pick_edges` | edges+weights → merged index | `redefined_related` sorts by weight, limit ≤40 |
| **Content signature / idempotency** | sha256 ledgers in each pipeline | file text → skip/regenerate | each pipeline has its own ledger implementation |
| **Cascade reclassification** | `dashboard/cascade.py` | summary system/subtopic change → pearls with same `file_name` | `maintainer.py --reclassify` does the same job in bulk |

## 8. External integrations

| Service | Used by | Config |
|---|---|---|
| OpenRouter | `acumen_core/llm.py`, `flashcards.py`, `classify_theory.py`, `mcq_generator.py` | `OPENROUTER_API_KEY`, `*_MODEL`, `FLASHCARD_LLM_*`, `QUESTION_LLM_*`, `LINKING_LLM_MODEL` |
| Google Gemini | `acumen_core/llm.py`, `ocr.py` | `PRIMARY/BACKUP_GEMINI_API_KEY`, `GEMINI_*_MODEL` |
| Google Identity | `webapp_google.py` | `OAUTH_CLIENT_ID`, `OAUTH_CLIENT_SECRET`; hard-coded `PRODUCTION_DOMAIN = hackccm.vercel.app` |
| Upstash Redis REST | `acumen_core/kv.py` | `KV_REST_API_URL`/`KV_URL`, `KV_REST_API_TOKEN`/`KV_TOKEN`, `KV_LOCAL=1` forces file |
| Gmail SMTP + Google Sheets subscribers | `syncer.py` | credentials hard-coded in source (R1) |
| GitHub / Vercel | `ingest_watcher.py`, console `PushWorker`, `syncer.py` | git remote `origin`; Vercel auto-deploys `main` |
| Tesseract / poppler | `acumen_core/ocr.py`, `Dockerfile` | system packages |

## 9. Concurrency and locking **(verified)**

- `ingest.lock` — single-writer for the drop-folder pipeline.
- `linker.lock` — single-writer for `related_links.json`.
- Console `EditLockManager` — in-process only; `PushWorker` — single in-flight push per console process.
- **No coordination between the console push worker and the watcher** other than retry on `index.lock`. They push to different refs (`origin HEAD` vs `origin HEAD:main`).
- JSON writes: `acumen_core.tracking.save_json_atomic` (tmp+replace) and `dashboard.storage.write_json_atomic` (tempfile+fsync+replace). Two implementations; `kv._save` and `tracking._atomic_write_json` are further variants.

## 10. Build, test, deploy

- **Build:** none. Vercel installs `requirements.txt`; `.vercelignore` strips pipeline/console/data folders from the bundle.
- **Deploy:** push to `main` ⇒ Vercel redeploy. Pipelines and the console are the normal pushers.
- **Tests:** run by hand, no CI: `scripts/test_security.py` (database access, sign-in, failed reads), `test_abx.py`, `test_note_bundle.py`, `test_calculators.js`. `scripts/test_auth.py` is a manual diagnostic that re-implements hashing inline and does not import the portal's auth code. No CI (`.github/` absent). Verification today = import the app and exercise endpoints (see CLAUDE.md "Verification").
- **Container:** `Dockerfile` is stale (R2).

## 11. Architectural risks

See [PROJECT_STATUS.md](../PROJECT_STATUS.md#architectural-risks) for the ranked list (R1…R14) with evidence and suggested owners.
