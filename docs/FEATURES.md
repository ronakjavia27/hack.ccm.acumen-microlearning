# hack.CCM — Feature Inventory

> Verified against code 2026-12-07. Feature IDs (`P-*` portal, `C-*` console, `G-*` pipeline, `X-*` cross-cutting) are referenced by [DEPENDENCY_MAP.md](DEPENDENCY_MAP.md) and the `feature-change` skill. Add a row here when you add a feature; never reuse an ID.
> "Gate" = the feature flag in `portal.auth.FEATURE_FLAGS` that controls it.

## A. Learner portal (`redefined_ui.py` + `portal_static/redefined.{js,css}` + `portal/`)

SPA views are in `redefined.js` (`VIEWS` map, URL `?v=<view>`).

| ID | Feature | View / route | Gate | Data read | User data written | Key code |
|---|---|---|---|---|---|---|
| P-01 | Sign-in / sign-up (password) | landing HTML, `POST /api/signup`, `/api/login`, `/api/logout`, `GET /api/me` | – | KV `auth:users` | KV `auth:users`, `auth:session` | `portal/auth.py` |
| P-02 | Google sign-in | `/api/auth/google` (GET+POST), `/api/auth/google/callback` | – | Google tokeninfo / token endpoint | KV users, sessions, oauth state | `webapp_google.py` |
| P-03 | Local-dev auto-login (admin) | any request when `VERCEL != "1"` | – | – | KV `auth:users:admin@gmail.com` | `portal.auth._get_session_user` |
| P-04 | Bootstrap catalog | `GET /api/redefined/bootstrap` | all flags | ledger, pearls, trials, decks, notes, MCQ index | – | `redefined_ui.redefined_bootstrap` |
| P-05 | Today dashboard (suggested note, activity monitor, due counts, pearl of the day; the streak is shown as the first row of the profile menu since 2026-12-14). Since 2026-12-22 the strip is full width under the heading. | `?v=today` | – | bootstrap, progress | – | `redefined.js` `weekTraceHTML`, `suggestNote`, `streak` |
| P-06 | Daily digest (1 paper, 1 trial, 1 guideline, 5 cards, 5 MCQs) | `?v=digest` | by item type | bootstrap + progress | `localStorage hc2-digest-YYYY-MM-DD`; activity bump | `digestState`, `pickDay`, `seededShuffle` |
| P-07 | Topics: Theory \| Practical switch under the top bar (`&kind=practical`: Practical = 17 system tiles from `practical_bundles/` -> `&spec=<tile>` sub-tile list with read rings -> one rendered page per instrument; Theory default), then Theory specialty tiles landing (`?v=topics`, then `&spec=X` shows every topic of that specialty in List / Outline / Tiles; landing search is global), reader, TOC, reading progress, mark-read, font size. Since 2026-12-22: Theory tiles name their notes with progress rings; Practical tiles carry a drawing (`practical-art.js`, neutral fallback for unknown titles); reader = section list + note, study links in the header, Pearls and Related after the note. | `?v=topics[&spec=]`, `?v=topic`; `GET /api/redefined/note` | `theory` | notes, decks, MCQ index | progress.notes | `tlist`, `sysTile`, `kindSwitch`, `saveReading`, `ACT.markRead` |
| P-08 | Flashcards (SM-2, decks, flip/single face, saved-only); lands on specialty tiles, `&spec=X` shows that specialty's decks, Review-due scoped to it | `?v=cards[&spec=]` | `theory` | decks | progress.cards, bookmarks (`flashcard:`) | `sm2`, `startCards`, `cardStudy`, `cardsSpec`, `specDeckStats` |
| P-09 | MCQs (tutor/exam, timer, flag, review, report) | `?v=mcq`; `GET /api/redefined/mcqs`; `POST …/mcqs/report` | `theory` | MCQ store | progress.mcq, KV `mcqreport:*` | `startMcq`, `record`, `finishMcq` |
| P-10 | Pearls (search, filters, shuffle, quick-fire, Browse, IndexedDB cache, Serendipity button; Recall mode and the quick-fire key-hint line were removed 2026-12-07) | `?v=pearls`; `/api/redefined/pearls`, `/pearls/all` | `pearls` | `pearls.json` | bookmarks (`pearl:`) | `pearlsReady`, `_pearl_pack` |
| P-11 | Guidelines list + reader | `?v=guidelines`; `GET /api/redefined/guideline` | `guidelines` | `sent_summaries.json`, summary JSON | bookmarks (`guideline:`) | `gList`, `openGuideline` |
| P-12 | Papers library + reader | `?v=papers`; `GET /api/summary` | `papers` | ledger, summary JSON | bookmarks (`paper:`) | `lList`, `openArticle`, `portal/content.py` |
| P-13 | Trials: one list (layout A: arms, result tag, primary-outcome pip) + reader (B visual abstract, C outcome forest plot, G applies-to / does-not-mean, sections, source note) over the unified store | `?v=trials`; `/api/trial/{slug}` (unified id or legacy ESBICM slug/alias; unified-only since Phase 3; `/api/trials*` removed) | `trials` (verified and reviewed records for everyone, draft records admin-only); `trials_detail` unused | `output_files/trials/trials_index.json` + `<area>/<id>.json` (`hackccm.trial/v1`) | bookmarks (`trial:<id>`; old `trial:<slug>` resolve) | `trList`, `trRow`, `pip`, `openTrial`, `renderTrial`, `visualAbstract`, `forest`, `appliesBlock` (legacy views removed in Phase 3) |
| P-14 | Condensed trials (content served through P-13; legacy routes removed in Phase 3) | none (`/api/condensed-trial*` removed) | none (flag `condensed_trials` retired in Phase 4; visibility is the per-record `status` under `trials`) | `archive/trials_raw/trials_database_condensed/` (converter input only) | bookmarks (`condensed:` → opens the unified record holding that ref, else "Not available" toast) | `openRef` |
| P-15 | Related-links modal | `GET /api/redefined/related?ref=` | – (auth only) | `related_links.json` | – | `load_related_links`, `openRef` |
| P-16 | Saved (bookmarks + folders, tags) | `?v=saved`; `/api/bookmarks*` | `bookmarks` | KV bookmarks | KV bookmarks | `portal/bookmarks.py`, `savedRow` |
| P-17 | Pending repetition (due cards + wrongly answered MCQs) | `?v=pending` | `theory` | progress | – | `pendingCount`, `wrongMcqIds` |
| P-18 | Global search palette (Ctrl/Cmd-K) | client-side over bootstrap; legacy `GET /api/search` | `search` | bootstrap | – | `palSearch`, `score` |
| P-19 | Print/export of a summary | `GET /export/print` | `papers`/`guidelines` | summary JSON | – | `portal/content.py`, `portal/render.py` |
| P-20 | Progress sync (PATCH also takes `activity_date` = client local date for `activity_inc`, and `history_add` events) | `GET/PATCH /api/redefined/progress` | auth | KV progress | KV progress, KV history | `redefined_progress_patch`, `_history_merge`, `flush`, `hist`, `bump` |
| P-21 | Admin: Users page (accounts, defaults, per-user progress view/edit/reset) | `?v=users`; `/api/admin/users*`, `/api/redefined/admin/*` | admin | KV | KV users, progress, bookmarks, `admin:audit` | `redefined.js` `renderUser`; `redefined_ui` admin block |
| P-22 | Theme, font size, accessibility, keyboard flows | client | – | – | `localStorage hc2-theme`, `hc2-fs` | `toggleTheme` |
| P-23 | HTTP caching (ETag, immutable assets) | middleware + `GET /assets/{name}` | – | – | – | `_RevalidateMiddleware` |
| P-24 | Interactive HTML topics: `Name.html` shown in a sandboxed iframe (`allow-scripts allow-popups`, no `allow-same-origin`) with a portal-injected bridge (auto height, TOC, in-page anchors, theme sync); notes carry `fmt:"html"`. Pages drawn with the shared template (marker `/*hcm-page:3*/`) get `data-portal`: own header hidden, subtitle and chips moved to the portal header (`noteHero`), chip row only below 1241 px (`hcNav`). | `?v=topic&id=Name.md`; `GET /api/redefined/note` returns `html` | `theory` | `Name.html` + generated `Name.md` sidecar | progress.notes (same as P-07) | `mountHtmlTopic`, `hcBridge`, `HF`, `postFrameTheme`, `buildFrameToc`, `portal/loaders.load_theory_notes` |
| P-25 | Table Expand viewer: bridge adds an Expand button under tables with 4+ columns or overflow (`data-noexpand` opts out); opens the table full screen in a portal overlay, landscape on phones (orientation lock, else CSS rotate 90 degrees), x / Esc / Back to close | HTML topic view | `theory` | topic HTML (re-parsed with DOMParser) | – | `openTableView`, `closeTableView`, `tvLayout`, `TV` |
| P-27 | Activity trace v2: Today's monitor fills the hero row and scrolls back through every stored day (as many days as fit, minimum the box width; drag/swipe, arrows, Today chip, keyboard roving focus); each day is a button that opens a sheet of what was done (topics read, cards by deck, MCQs by system with correct of total, pearls by specialty, digest reads). Since 2026-12-22: pink ECG paper (light) / monitor (dark), `--strip*` tokens. | `?v=today`; `GET /api/redefined/history?day=` | – | KV `user:{email}:history` (from 2026-12-07; older days keep only the count) | KV history via `history_add` | `weekTraceHTML`, `traceInit`, `ACT.traceDay`, `daySheet`, `hist`, `_history_merge` |
| P-28 | Cold-start skeleton: shimmer placeholders in `#view` and `#nav` until bootstrap returns, "Waking the server" note after 6 s, retry card if bootstrap fails | page shell | – | – | – | `PAGE_HTML` `#skel`, `bootFail`, `.skel*` CSS |
| P-26 | Serendipity: pick N (1-50) pearls or cards from one specialty or all, unread first; seen set kept per user on this device, with Reset seen (scope = chosen specialty or all). Pearls play in quick-fire, cards in browse mode (no SM-2 writes) | pearls and cards views | `pearls` / `theory` | pearls (IndexedDB cache), card decks | `localStorage hc2-sg-p-<hash(email)>`, `hc2-sg-c-<hash(email)>` | `openSerendipity`, `sgSeen`, `sgAdd`, `sgReset`, `sgPool`, `sgStartPearls`, `sgStartCards` |
| P-29 | Calculators overlay: top-bar button (also rail/drawer entry, `c` key, palette group) opens a full-screen sheet on phones / two-pane dialog on desktop; calculators grouped by pathology (a calculator may sit in several groups); live results with unit toggles, bounds, Reset, Copy result, formula + PubMed references; every calculator carries `reviewed` (false = "Awaiting clinician review" tag); values in memory only; Back, Esc and backdrop close it | overlay `#calc` (no route) | – (every signed-in user) | none (static `calculators.js`) | `localStorage` `hc2-calc-recent` (calculator ids only) | `portal_static/calculators.js` (`CALCS`, `GROUPS`, `run`), `redefined.js` `calcOpen`/`calcClose`/`calcMain`/`calcUpdate`, `scripts/test_calculators.js` |
| P-30 | Figures in note pages: static SVG diagrams from `::: figure` blocks (palette colours, light/dark), each with a "Full screen" button / tap that opens the table-style full-screen viewer (portrait for tall figures, landscape rotate for wide ones) | note page inside the P-24 frame (no route) | bundles (`NOTE_BUNDLES=1`) | `topic.md` inline SVG | – | `acumen_core/note_bundle/svg.py`, `render.py` (`figure_parts`), `template/topic.css` (`.fig`), `redefined.js` (`hcBridge.wireFigs`, `openFigView`, `tvShow`), `scripts/figure_import.py` |
| P-31 | Antibiotics (admin preview): tile under Daily digest; opens on a deck rack (bug of the day, one tile per deck with mastery dots); roulette wheel per deck over 40 bacteria and 44 drugs (pilot plus batches 1 to 4; four bugs are library and Compare only), bet on eight antibiotics, verdicts as a ladder from First choice to No cover with reasons and sources, one mechanism question, coverage grid of 1-4 drugs by site with a summary of gaps, partner needs and test-first bugs, filtered by deck with folding bug groups; drug picker with class shelves and search; bug library with a page per bug, 3 or 10 spin rounds, mastery board; arrow keys and swipe move between sections of a round. Sign-off is recorded in `scripts/abx_cards/signoff.json` (39 of 40 signed, B. cepacia held). Two more modes sit under "More ways to play" on the home screen: **Drug spin** (a drug comes up, mark which of eight bugs it covers, each judged at its own site) and **Fill the board** (one bug, eight drugs, give each its verdict; a point each, First choice and Works count as close enough for each other), both out of 8 with 6 or more counted as done. Decks are listed in `portal/abx.py`; decks under four bugs are joined as "Mixed ICU bugs" (a lone one joins the smallest other deck); a combination listed on a card counts in the grid only when all its drugs are picked, as its own "neither drug alone is cover" line; a bug reaches a wheel only with eight drugs graded at its site, else it is in the library alone | `?v=abx`; `GET /api/redefined/abx` (admin only) | `is_admin` (no feature flag) | `antibiotic_cards/*.json` | `localStorage` `abx-pilot-1` (day results, best score per bug, per drug for Drug spin and per bug for Fill the board) | `portal_static/abx.js` (`window.ABX`), `abx.css`, `portal/abx.py` `payload`, `redefined.js` `abxCardHTML`/`VIEWS.abx`, `scripts/test_abx.py` |

## B. Admin console (`dashboard_app.py`, `dashboard/`)

| ID | Feature | Route prefix `/console/api` | Code |
|---|---|---|---|
| C-01 | Overview / health / info | `/info`, `/health`, `/modules` | `dashboard/app.py`, `js/views/overview.js` |
| C-02 | Summaries CRUD (+ cascade preview/apply to pearls) | `/summaries*`, `/summaries/{id}/cascade-preview` | `modules/summaries.py`, `cascade.py` |
| C-03 | Pearls CRUD (+ bulk update) | `/pearls*`, `/update-pearls-bulk` | `modules/pearls.py` |
| C-04 | Flashcards CRUD, LLM regenerate card, reclassify deck | `/flashcards*` | `modules/flashcards.py`, `acumen_core/flashcards.py` |
| C-05 | Theory notes (md and html topics; md edit is refused for an html-generated sidecar, move/delete carry the `.html`): edit/preview/move/delete, coverage filters, bulk Generate (spawns `flashcards.py` / `mcq_generator.py` as background job) | `/theory*`, `/theory/generate[/{job}]` | `modules/theory.py`, `js/views/theory.js` |
| C-06 | MCQ triage (reported first, edit/reject/restore/dismiss) | `/mcqs*` | `modules/mcqs.py`, `js/views/mcqs.js` |
| C-07 | Accounts & access defaults | `/accounts*` | `modules/accounts.py` |
| C-08 | Git push (async single-flight), push-all | `/push`, `/push/{job}`, `/push-all` | `storage.PushWorker` |
| C-09 | Backup / restore / verify | `/backup*` | `backup.py` |
| C-10 | Audit log | `/audit` | `storage.audit_tail`, `.console_edits.log` |
| C-11 | Optional token gate | `CONSOLE_TOKEN` | `dashboard.app.require_token` |
| C-12 | Generic CRUD routes `/{kind}`, `/{kind}/{id:path}`, bulk-status/bulk-delete | catch-alls declared **last** | `dashboard/app.py` |
| C-13 | Bundles console: list/edit topic + items, check, server-side preview, projection dry run / re-project, history, export pair; owned-item guards in the pearls / flashcards / MCQ / theory editors | `/bundles`, `/bundles/{uid}`, `/bundles/{uid}/{preview,export,project}` | `dashboard/modules/bundles.py`, `js/views/bundles.js` |

## C. Content pipelines (CLI)

| ID | Pipeline | Command | Inputs → outputs | Idempotency |
|---|---|---|---|---|
| G-01 | Drop-folder ingest | `python ingest_watcher.py [once\|status]` | `DROP_FOLDER/*.md` and `*.html` (html: contract check + sidecar conversion first; contract error blocks the file) → theory + flashcards + pearls + MCQs + links → one git push | `ingest_ledger.json` (git-ignored) |
| G-02 | Theory classification | `classify_theory.py --file` (skips `.html`; classifies the sidecar) | flat note → `{System}/{Subtopic}/` + `theory_notes_meta.json` | meta file |
| G-03 | PDF summaries (Pass 1/1.5/2) | `python generator.py` | `input_pdfs/` → `output_files/{System}/{Type}/*.json`, `sent_summaries.json(.xlsx)`, `pearls.json`, `subtopic_mapping.json`; then auto-links | `sent_summaries.json`, quarantine |
| G-04 | Flashcards (theory notes -> `flashcard_engine.py`: two tiers recall/concept, validated; `flashcards.py` for `flashcards_input/` decks) | `python flashcards.py [watch\|theory\|tag\|fronts\|status]` | `flashcards_input/` or theory notes → `output_files/flashcards/` + index | `flashcards_ledger.json` |
| G-05 | Theory pearls | `python theory_pearls.py` | theory notes → `pearls.json` | `theory_pearls_ledger.json` |
| G-06 | MCQ generator | `python mcq_generator.py [status]` | theory notes + guideline summaries → `output_files/mcqs/` | `mcq_ledger.json`; keeps `origin:"seed"` |
| G-07 | Cross-linker | `python acumen_core/linker.py` | all entities → `related_links.json` | `links_ledger.json`, `linker.lock` |
| G-08 | Maintainer | `python maintainer.py` | reconcile / validate / repair / reclassify / health report | – |
| G-09 | Syncer | `python syncer.py --mode …` | git add/commit/push; email dispatch; subscriber sync | `sent_summaries.xlsx` `email_pushed` |
| G-10 | Markdown backfill | `python backfill_markdown.py` | summaries → add `clinical_summary_markdown` | – |

## D. Cross-cutting capabilities

| ID | Capability | Where |
|---|---|---|
| X-01 | Central config/paths | `acumen_core/config.py` |
| X-02 | LLM abstraction + fallback chains | `acumen_core/llm.py` |
| X-03 | KV abstraction | `acumen_core/kv.py` |
| X-04 | Atomic JSON + trackers | `acumen_core/tracking.py`, `dashboard/storage.py` |
| X-05 | Error log (monthly JSONL) | `acumen_core/errors.py` |
| X-06 | Subtopic vocabulary | `acumen_core/subtopics.json`, `subtopics_config.py`, `vocabulary.py` |
| X-07 | Loader cache | `portal/loaders._cached_loader` |
| X-08 | MCQ option-length gate | `acumen_core/mcq_quality.py` |
| X-09 | Taxonomy (System → Subtopic) shared by notes, decks, MCQs, pearls | folder names + `subtopics.json` + `SYSTEM_TO_SPECIALTY` / `THEORY_SPEC_TO_CANONICAL` |
| X-10 | HTML to Markdown sidecar converter (deterministic, bs4; CLI `--file/--out/--all`) | `acumen_core/html_to_md.py` |
| X-11 | HTML topic contract validator (max 400 KB, no external resources/iframes/forms/fetch, needs `<title>`, `<h2>`, `[data-theme="dark"]`) | `acumen_core/html_topic_check.py`, `scripts/validate_topic_html.py` |
| X-12 | Skill to author HTML topics | `.claude/skills/hackccm-html-topic/` (`SKILL.md`, `contract.md`, `template.html`) |
| X-13 | Unified trial converter: ESBICM + condensed + curation → `hackccm.trial/v1` store (`--dry-run`, `--validate`, `--digest esbicm|arms|conflicts`; raw inputs live in `archive/trials_raw/`; idempotent, deterministic, no LLM) | `scripts/unify_trials.py`, `trials_curation/*.json` (`merge`, `group_alias`, `exclude`, `duplicate`, `id`, `doi`, `patch`) |
| X-14 | Note bundles in the portal (flag `NOTE_BUNDLES`, default 0): bundle rows join the theory notes, pages rendered at request time, retired note ids/progress/bookmarks aliased to the survivor | `acumen_core/note_bundle/read.py`, `portal/bundles.py`, `portal/loaders.load_theory_notes` |
| X-15 | Note-bundle projection and ingest: a dropped `<slug>.topic.md` + `<slug>.items.json` pair is validated, stored in `note_bundles/<uid>/` and its cards/MCQs/pearls projected into the flashcard, MCQ and pearl stores (`INGEST_MODE`, default both; console-edit protection, idempotent) | `acumen_core/note_bundle/{project,ingest}.py`, `ingest_watcher.py` |
| X-16 | Console edits of a note bundle go through `ingest.ingest_texts` (same validation + projection as the watcher; stale-rev check; migrated bundles validate in migrate mode) | `acumen_core/note_bundle/ingest.py` (`ingest_texts`, `validation_mode`), `dashboard/modules/bundles.py` |
| X-17 | Figure sanitiser: author SVG is parsed, allow-listed and re-serialised (palette colours only, per-figure ids, size caps), codes `E-FIG*`/`W-FIG-*`; the chat skill packaged as a Claude-chat plugin zip (`build_skill_validator.py --plugin-zip`) | `acumen_core/note_bundle/svg.py`, `validate._check_figures`, `scripts/build_skill_validator.py` |
| X-18 | Practical bundles: a note bundle with `kind: "practical"` + `order` (template `p1` = `topic.css` + `topic.p1.css`) lives in its own store root `practical_bundles/` (`PRACTICAL_BUNDLES_DIR`), is routed there by `ingest_watcher` / `ingest.store_for_ent`, read by the portal through `portal/practical.py` independent of `NOTE_BUNDLES`, gated by `theory`; tile = `system`, sub-tile order = `order`; thin-page and item-minimum waivers; codes `E-KIND`, `E-ORDER`; edited in the console Bundles view (Kind column/filter); skill `hackccm-practical-bundle`; converter `scripts/migrate/viva_to_hcm.py` | `?v=topics&kind=practical[&spec=<tile>]`, `?v=topic&id=<uid>`; bootstrap `practical.tiles`; `GET /api/redefined/note` | `theory` | `practical_bundles/<uid>/` | progress.notes / bookmarks `note:<uid>` | `portal/practical.py`, `acumen_core/note_bundle/*`, `pTiles`, `pLanding`, `pTilePage` |

## E. Documented but **not present** in the repo

`AGENTS.md`/`FILE_INDEX.txt` still describe these; the files do not exist (verified with `ls`). The two source trial sets therefore have no in-repo producer; since 2026-12-08 `scripts/unify_trials.py` (X-13) derives the portal's unified trial store from them.

`esbicm_parser.py`, `condense_trials.py`, `build_trials_organsystem.py`, `generate_preview.py`, `scrape_foundational_trials.py`, `master_app.py` (referenced by `Dockerfile`), `trial_condensation_prompt.md` (referenced by `config.py`), `specialties.txt`, plus the legacy files listed in `FILE_INDEX.txt` (`main_app.py`, `web_app.py`, …).
