# hack.CCM — Dependency Map

> Verified 2026-12-07 from the Python AST import graph, route tables, and reads of the JS/Python call sites. Feature IDs are defined in [FEATURES.md](FEATURES.md).
> **Direction convention:** "A → B" means *A depends on B* (B is upstream of A). Changing B can break A.
> Re-derive the module graph with the snippet in the `architecture-audit` skill rather than trusting this page blindly.

## 1. Python module graph (import dependencies)

```mermaid
flowchart TD
  subgraph core[acumen_core]
    config; kv; errors; tracking; schema; markdown; mcq_quality; subtopics_config; vocabulary; llm; ocr; flashcards_core[flashcards]; linking; linker
  end
  errors --> config
  tracking --> config
  llm --> config & subtopics_config
  vocabulary --> config & subtopics_config
  ocr --> llm
  flashcards_core --> config & llm & ocr & subtopics_config & tracking
  linking --> config & flashcards_core & llm & subtopics_config & tracking
  linker --> config

  subgraph portal_pkg[portal/]
    p_settings[settings]; p_auth[auth]; p_loaders[loaders]; p_render[render]; p_bm[bookmarks]; p_content[content]
  end
  p_settings --> config
  p_auth --> kv
  p_loaders --> p_settings & config & linking
  p_bm --> p_auth
  p_content --> p_auth & p_loaders & p_render & p_settings

  revamped[revamped_webapp] --> portal_pkg
  wgoogle[webapp_google] --> revamped
  rui[redefined_ui] --> revamped & config
  wredef[webapp_redefined] --> wgoogle & rui

  subgraph console[dashboard/]
    d_app[app]; d_storage[storage]; d_cascade[cascade]; d_backup[backup]; d_mods[modules/*]
  end
  d_app --> d_storage & d_cascade & d_backup & d_mods & kv & config
  d_mods --> d_storage & kv & flashcards_core & mcq_quality
  dapp[dashboard_app] --> d_app

  gen[generator] --> config & errors & linker & llm & markdown & ocr & schema & subtopics_config & tracking & vocabulary
  maint[maintainer] --> config & errors & llm & markdown & schema & tracking & vocabulary
  fcs[flashcards.py] --> config & llm & flashcards_core
  ctheory[classify_theory] --> config & flashcards_core
  tpearls[theory_pearls] --> config & llm & tracking
  tpearls -. lazy .-> gen
  mcqg[mcq_generator] --> llm & mcq_quality & tracking
  mcqg -. lazy: load_theory_notes .-> revamped
  iw[ingest_watcher] --> errors & linker & tracking
  iw -. subprocess .-> ctheory & fcs & tpearls & mcqg
  syncer --> config & tracking
```

**Surprising edges (verified):**
- `mcq_generator.py` imports `revamped_webapp` (the whole portal app) just to call `load_theory_notes()` (`mcq_generator.py:134`). Portal import-time side effects therefore run inside a pipeline.
- `theory_pearls.py` lazily imports `generator` (1,238 lines, pulls OCR/LLM stack) only for `append_pearls_to_json` (`theory_pearls.py:86`).
- `portal/loaders.py` imports `acumen_core.linking` → `flashcards` → `ocr` → `llm` (heavy chain) on the portal side, lazily inside `load_related_links` / `load_flashcard_decks`.
- `ingest_watcher.py` calls the other pipelines as **subprocesses**, so their CLI flags (`--file`, `--root`, `--source`, `--llm`, `--force`) are a hidden API. Changing a flag breaks ingest without any import error.
- `dashboard/modules/theory.py` also spawns `flashcard_engine.py` (since 2026-12-08; was `flashcards.py theory`) and `mcq_generator.py` as subprocesses (same hidden API).

**`acumen_core/note_bundle/` (added 2026-12-11, Phase 1 of the note-bundle migration):** stdlib-only package (`spec`, `svg`, `parse`, `render`, `plain`, `validate`, `store`, `template/`; `svg.py` is the figure sanitiser used by `render` and `validate`, and `redefined.js` opens figures in the table viewer via the `{t:'fig'}` bridge message). **Phase 5 importer:** `portal/bundles.py` (loaders, note route, print, progress/bookmark alias mapping) and `acumen_core/linking.theory_entities` import `note_bundle.read`, all inert unless `NOTE_BUNDLES=1` (`config.note_bundles_enabled()`, read per call); `revamped_webapp.bundles` re-exports `portal.bundles`; `portal.loaders.load_theory_notes` is now an undecorated wrapper over the cached `_load_theory_notes_files` (file notes), so pipeline callers (`mcq_generator`, `scripts/inventory_items.py`, `build_seeds.py`) see bundle rows when the flag is on: never set it on the pipeline PC. **Phase 6:** `ingest_watcher.py` calls `note_bundle.ingest` (pairing, validate, write) and `note_bundle.project` (items into `output_files/flashcards`, `output_files/mcqs`, `pearls.json`); the console still does not call the package. New data contract: store items claimed by a bundle carry `bundle_uid`/`key`/`bundle_sha` (cards: inside `data`, plus `data.legacy_source`, `source: "bundle"`), pearl rows and MCQs at top level; `mcq_generator.py` and `theory_pearls.py` keep items with `bundle_uid` when they regenerate a note; the watcher's `publish_paths` includes `NOTE_BUNDLES_DIR`; `.vercelignore` does not exclude `note_bundles/`. The console edits (`dashboard/modules/{flashcards,mcqs,pearls}.py`) preserve unknown keys, and a console edit of a claimed item makes the next projection HOLD it. other edits outside it: `config.NOTE_BUNDLES_DIR`/`note_bundles_enabled`. A retired note keeps working through `meta.legacy.aliases`: `/api/redefined/note`, `/export/print`, `GET /api/redefined/progress` and `GET /api/bookmarks` map its id/rel to the survivor at read time (KV unchanged). Dev-only converters and checks in `scripts/migrate/` (need bs4/Playwright) import it, never the reverse. Contract: `docs/NOTE_BUNDLE_SPEC.md`. Its card rules deliberately mirror `flashcard_engine.front_problem/back_problem` and its MCQ rule mirrors `acumen_core.mcq_quality`; `scripts/migrate/parity_check.py` proves they agree (2,204/2,204 cards, 719/719 MCQs), so changing one of those rule sets means re-running the parity check. **Phase 3 seeds:** `scripts/migrate/build_seeds.py` joins notes to items through `scripts/inventory_items.py` (same join keys as the portal: card `source_file`, MCQ `source.ref`, pearl `file_name` = note `rel`) and reads the flashcard/MCQ/pearl stores read-only; it writes only `migration_work/seeds*`. **Phase 4 enrichment:** `scripts/migrate/enrich.py` (stdlib only, no LLM) reads `migration_work/seeds/<slug>` and writes only `migration_work/enriched/<slug>`; it imports `acumen_core.note_bundle` (`parse`, `plain`, `validate`) read-only. `scripts/migrate/migration_decisions.json` is read by `build_seeds.py` and `seed_gate.py` (retire map, `drop_dangling`). Enriched items keep every seed `id` and `key`; the id-preservation check in `enrich.py check` is the gate for that. **Skill copy (Phase 2):** `.claude/skills/hackccm-note-bundle/validate_bundle.py` embeds `spec/svg/parse/render/plain/validate` and `dialect.md` embeds spec-doc sections 1-6 and 8; both are generated by `scripts/build_skill_validator.py` and the test suite fails when they are stale, so any change to those files needs a rebuild and a re-upload of the zip to claude.ai. **Phase 7 importer:** the console (`dashboard/modules/bundles.py`) imports `note_bundle.{ingest,project,parse,render,validate,store}`; its edits go through `ingest.ingest_texts` (shared with the watcher) and write `note_bundles/<uid>/` plus the store files; `dashboard/modules/{mcqs,pearls,flashcards,theory}.py` import `bundles.refuse_if_owned` / `bundle_for_rel` (items carrying `bundle_uid` are edited only in the bundle). No lock between console and watcher: the `rev` check plus `Store.write`'s atomic swap decide a race.

## 2. Data-contract dependencies (the real coupling)

Each row is a shared data shape. Change the producer and every consumer must be re-checked.

| Contract | Producers | Consumers |
|---|---|---|
| **Theory note path** `Theory MDs/{System}/{Subtopic}/{file}.md` (`rel`) | `ingest_watcher` place+`classify_theory`; console `modules/theory.py` (move) | `load_theory_notes`; `mcq_generator.theory_sources` (`source.ref = rel`); `flashcards.py theory` (`source_file`); `theory_pearls` (`file_name`); `linking.theory_entities` (`theory:<rel>`); console coverage counts; JS `mcqsFor` (`q.src===n.rel`), `noteFromSrc`; bookmarks `note:` refs |
| **HTML topic pair** `Name.html` + generated `Name.md` (marker comment `<!-- generated from Name.html; edit the HTML, not this file -->`) | `ingest_watcher` (validate with `html_topic_check`, convert with `html_to_md`, copy both beside the classified sidecar); `scripts/validate_topic_html.py` | `portal.loaders.load_theory_notes` (`fmt`, `html_rel`; orphan html gets a stdlib text fallback), `redefined_ui._note_index` + `/api/redefined/note` (`html` field), `classify_theory`/`flashcards.py`/`theory_pearls`/`mcq_generator`/`linking` (read the `.md` sidecar only; `.html` skipped), console `modules/theory.py` (`_sibling_html`, refuses md edit, moves/deletes both) |
| **Portal to HTML-frame message protocol** `{hc, tok, t:'h'\|'toc'\|'a'\|'ready'\|'tbl'}` up, `{hcTheme}` down; per-mount token | `hcBridge` injected into the frame's `srcdoc` | portal message handler in `redefined.js` (ignores messages whose token or source frame does not match), `openTableView`, `buildFrameToc`; the frame has no `allow-same-origin`, so it cannot read portal storage or API |
| **Serendipity seen sets** `localStorage hc2-sg-p-<hash(email)>` / `hc2-sg-c-<hash(email)>` (JSON array of pearl ids / card uuids) | `sgAdd` | `sgSeen`, `sgCounts`, `sgPool`; ids are pearl `id` and card uuid, so id regeneration (R7) silently resets them (stale ids are harmless) |
| **Specialty URL param** `?v=topics\|cards&spec=<Specialty>` | `go(view,{spec})`, `data-go`, `startCards` | `VIEWS.topics`, `VIEWS.cards` (`cardsSpec()` re-reads `location` each render), `ACT.reviewAll`, `ACT.endCards`, Today topic map, topic-page crumbs |
| **Topic kind URL param** `?v=topics&kind=practical` (absent = theory; with `&spec=<tile>` = a Practical tile page) | `kindSwitch` buttons (`data-pkind`), `go()` | `VIEWS.topics` reads `location` each render; `pKind()`/`pTile()`; `AFTER.topics` Practical branch wires `#tq` to `pList` | No other link passes `kind`, so Today, crumbs, rail and the mobile select land on Theory. Adding practical content later means changing `VIEWS.topics` only. |
| **Practical bundle** `practical_bundles/<uid>/` (frontmatter `kind: practical`, `order` int; tile = `system`; note id = `uid`) | watcher/console via `ingest.ingest_texts` into `Store(kind="practical")`; `scripts/migrate/viva_to_hcm.py` | `portal/practical.py` (`tiles`, `find`, `page_html`) -> bootstrap `practical.tiles`, `/api/redefined/note`; JS `D.pnotes`, `noteById`, `pTilePage`, `VIEWS.topic`; progress `PR.notes[uid]`, bookmarks `note:<uid>`. Validation: `E-KIND` (store/kind mismatch), `E-ORDER`. Not read by `portal/bundles.py`, `linking.py`, console theory module, `project.py` (empty items = no-op). Changing `uid` orphans progress; changing `order`/`system` only moves the page |
| **`::: ask <question>`** (dialect) and **`{: .fit}`** (table class, `topic.p1.css`) | authors; `parse.py`/`render.py`/`plain.py`; skill validators (regenerate with `scripts/build_skill_validator.py`) | portal reader iframe, sidecar/search text | `ask` renders `<details class="fc ask">`; the question is a text unit. `.fit` only exists for template `p1`. `scripts/practical_noloss.py` reads bundle `topic.md` against a git ref; `viva_to_hcm.py --update` skips bundles with rev > 0 |
| **Guideline bundle** `guideline_bundles/<uid>/` (frontmatter `kind: guideline`, `source_file`, `year`, `doi`, `search_hint`) | watcher/console via `ingest.ingest_texts` into `Store(kind="guideline")` | `portal/guidelines.py` (`merge`, `find`, `page_html`, `print_html`) -> bootstrap `articles[].page`, `/api/redefined/guideline` (`html`), `/export/print?kind=guideline`; `mcq_generator.guideline_sources` (skips it); `ingest_watcher.publish_paths`; console Bundles | `source_file` stem is the join key to `sent_summaries.json`, `pearls.json` `file_name`, MCQ `source.ref` (`source.kind: "guideline"`), card `source_file`: never change it. The page's `system`/`subtopic`/`title` override the ledger row's in the list |
| **Guideline page DOM** (`g1.js` reads `#bottom`, `.trial .tag/.t/.meta`, `.figs`, `[data-tabs]`, `#protocol`, `#drugs`, `#cards`, `main[data-ex]`) | `render.py` (`numbers`, `trial`, `tabs`, `steps`, `flashcards`) | `template/g1.js`, `topic.g1.css` | A change to that markup needs a check of `g1.js`. The page runs in a sandboxed iframe that scrolls itself: `hcBridge` is not used; messages are `{hcTheme}` in and `{glEsc:1}` out |
| **Note `id` = file name only** | `load_theory_notes` | `PR.notes[id]` progress, `/api/redefined/note?id=`, bookmarks, `suggestNote`. Not unique across folders (see R7) |
| **Flashcard UUID** | `acumen_core/flashcards` (uuid, position-matched reuse) | `PR.cards[uuid]` progress, bookmarks `flashcard:<uuid>`, digest `hc2-digest-*`, console edit |
| **MCQ id** (uuid / uuid5 for seeds) | `mcq_generator`, seeds, console | `PR.mcq[id]`, `mcqreport:{id}:*`, digest, `/api/redefined/mcqs?ids=` |
| **MCQ question schema** `{stem, options[{key,text}], answer, explanation, pearl?, difficulty, source{kind,ref,title}, status, origin?}` | generator, seeds, console editor (`EDITABLE`) | `_load_mcq_store`, `_mcq_index`, JS `mcqQuestion`, `mcqResults`, console MCQ view |
| **Study history** KV `user:{email}:history` = `{YYYY-MM-DD: {entryKey: {k:note\|cards\|mcq\|pearls\|read, t, n, c?, at}}}` (at most 40 entries/day, 400 days, titles 80 chars) | `redefined.js` `hist` / `bump(n,ev)` via PATCH `history_add` (events carry the client date `d`; server accepts within 1 day of UTC) → `redefined_ui._history_merge` | `GET /api/redefined/history?day=`, `daySheet`, admin `redefined_admin_user` (`history`, last 14 days); admin reset of `activity` and a day set to 0 clear it |
| **Progress shape** `cards{id:{e,i,d,r,l}} mcq{id:{n,c,a,t}} notes{id:{p,r}} activity{date:n} last` | `redefined.js` (`queue`, `bump`) via PATCH | `redefined_admin_user` (reads `d`, `n`, `c`, `a`, `r`), `admin/user/progress`, `pendingCount`, digest |
| **Bookmark `ref`** `kind:identifier` | JS `bmBtn/pearlSave/…` | `portal/bookmarks.py` (`BOOKMARK_KINDS`), `openRef`, `savedRow`, admin summary |
| **Deck id** `System/Subtopic` | `acumen_core.flashcards` store layout | `load_flashcard_decks`, `linking.deck_entities` (`deck:<id>`), console reclassify |
| **Pearl row** `{id, pearl, system, subtopic, source_paper, type, doi, file_name, …}` | `generator` Pass 2, `theory_pearls`, console | `load_pearls`, `_PEARL_KEYS`, IndexedDB cache (`pearl_ver`), `pearlArticle` (matches `file_name` stem to article), `pearlNote` (system+subtopic → note), `cascade_apply` (by `file_name`) |
| **Summary ledger entry** (`sent_summaries.json`) `{file_name, system, subtopic, type, title, …}` | `generator`, `maintainer`, console | `_articles()` (id = array index; guideline rows only), `load_pearls` system backfill, `_find_summary_json`, `linking.summaries_entities`, `mcq_generator.guideline_sources` |
| **System/Subtopic vocabulary** | `subtopics.json` | `classify_theory`, `flashcards` tag, `llm.classify_subtopic`, `vocabulary`, console subtopics API; folder names must match or notes/decks/MCQs fragment |
| **Related-link id** `theory:<rel>` / `paper:<file>` (guidelines keep this prefix) / `deck:<System/Subtopic>` | `linking.entity_catalog` | `load_related_links`, `/api/redefined/related`, JS `openRef` |
| **Specialty colour map** bootstrap `colors` = `legacy.SPEC_COLORS` + `ESBICM_SPEC_COLORS`, then overridden by `redefined_ui._DISTINCT_COLORS` | `redefined_ui.redefined_bootstrap` | JS `color(s)` (dots in Topics/Cards tiles, pills, Today topic map, pearls); an unknown specialty falls back to `hashColor`; console and legacy views keep their own maps, so colours differ between portal and console by design |
| **Feature flags list** | `portal.auth.FEATURE_FLAGS` (7, incl. `bookmarks`; `papers` retired 2026-12-25) | `redefined_bootstrap` features map, JS `D.features.*`, `dashboard/modules/accounts.FEATURE_FLAGS` (6, **no `bookmarks`**), admin Users UI |
| **KV key schema** | `portal/auth`, `bookmarks`, `redefined_ui`, `webapp_google`, `dashboard/modules/{accounts,mcqs}` | each other (see ARCHITECTURE §5.2) |
| **Unified trial id / row** `hackccm.trial/v1`; id = ESBICM slug (or `trials_curation` `id` map) else slugified condensed name; row `{id, acronym, title, year, area, system, subtopic, result, n, type, one_liner, kw, arms, pip, path, esbicm[], cond[], src[], check, status}` | `scripts/unify_trials.py` (`index_row`) | `load_unified_trial_index` / `find_unified_trial` (id, then `esbicm` aliases), `unified_trial_visible` (`status` × `trials` flag × admin), `redefined_ui.UNIFIED_ROW_KEYS`, JS `trList`/`trRow`/`pip`, `openRef` (`condensed:` via `cond`), digest `trKey`, bookmarks `trial:<id>`. Renaming an id orphans `trial:` bookmarks unless the old slug stays in `esbicm`. |
| **Static asset hash** | `redefined_ui` reads `portal_static/*` at import | `PAGE_HTML` `?v=` substitution; editing JS/CSS needs a restart/redeploy |

## 3. Feature → upstream / downstream

"Upstream" = must keep working for the feature to work. "Downstream" = features that break if this one changes.

| Feature | Upstream (depends on) | Downstream (impacted by changes) |
|---|---|---|
| **P-01/P-03 Auth** | `acumen_core.kv`, `portal/auth.py` cookie/session | *Every* portal route (`_get_session_user`), P-02, P-16, P-20, P-21, C-07 (shares `auth:users`) |
| **P-02 Google** | P-01 session helpers, `OAUTH_*` env, `PRODUCTION_DOMAIN` constant | Landing page (swaps `LANDING_HTML`), import order in `webapp_redefined` |
| **P-04 Bootstrap** | loaders (X-07), feature flags, `_has_feature`, all content files | **Whole SPA** — any key renamed here breaks `redefined.js` (`D.*`); size grows with content |
| **P-24 HTML topics / P-25 table viewer** | G-01 (validate + sidecar), X-10, X-11, `load_theory_notes` `fmt`/`html_rel`, `/api/redefined/note` `html`, P-07 reader (TOC rail, progress) | P-07 (same note ids), C-05 (sibling html), G-04/05/06/07 (read the sidecar); bridge/portal protocol changes break every html topic and the table viewer (table viewer re-parses `HF.html` with DOMParser, indexes tables in document order) |
| **Note page look (P-07/P-24)** | `template/topic.css` (marker `/*hcm-page:3*/`, `html[data-portal]`, `html[data-nonav]`), `topic.p1.css`, `mountHtmlTopic`/`noteHero`/`postFrameNav` in `redefined.js`, `header.hero p` and `.chips span` from `render_page` | Removing the marker or renaming the hero classes brings back the framed page with a second title; `:root` light token values must match `svg.py` `HEX_TOKENS`; the 1241 px switch exists in `TOCMQ` (JS) and the `.hub`/`.toc` media query (CSS): change both |
| **Practical tile drawings (P-07)** | `portal_static/practical-art.js` keyed by tile title (= bundle `system`), `.art` CSS, `_ASSET_TYPES` in `redefined_ui.py` | Renaming a tile (`system`) drops it to the neutral drawing until the key is renamed too |
| **P-27 Activity trace v2** | P-20 (`activity` counts, `history_add`), every `bump(n,ev)` site: P-07 (read), P-08 (`ACT.rate`, `ACT.cnext`), P-09 (`record`), P-10 (`qfYes/qfNo`, incl. P-26 rounds), P-06 (`markDigest`); `modal()` | P-21 admin (history view, reset/edit of activity), `streak()` (counts unchanged); a new `bump` call without an event adds to the count but not to the sheet |
| **P-26 Serendipity** | P-10 (`pearlsReady`, `PEARLS`, quick-fire), P-08 (decks, `startCards` browse mode, `ACT.cnext`), `modal()`, `hashStr`, localStorage | none in KV or progress (cards sessions write no SM-2 data); changes to pearl `id` or card uuid affect seen sets |
| **P-29 Calculators overlay** | `portal_static/calculators.js` (registry + `run` engine incl. conditional inputs `when` → `hidden` and `compute` `{error}`, both read by `calcUpdate`; also loaded by `scripts/test_calculators.js`), `redefined.js` helpers (`$`, `esc`, `ic`, `norm`, `color`, `toast`, `ACT`), `D.colors` (group dots), keyboard handler, `popstate` handler, palette (`palSearch`, `extraJumps`), `_ASSET_TYPES` in `redefined_ui.py` | none in KV, progress, bookmarks, history or any API; touches the keyboard handler (`c` is also the MCQ answer key, so it is ignored during a live MCQ run) and `popstate` (one history entry while open) | 
| **P-31 Antibiotics** | `scripts/abx_cards/build.py` (merges pilot cards with `BATCH_BUGS`/`BATCH_DRUGS`, orders drugs by `DRUG_ORDER`) → `antibiotic_cards/*.json` → `portal/abx.payload` → `GET /api/redefined/abx` (`_abx_user`: admin, or Topics flag `theory`; learners get signed cards only) → `ABX.mount(host, data, css, {admin, at, nav})` in a shadow root; uses `redefined.js` (`api`, `render` unmount, `digest` tile styles, `extraJumps`), theme tokens and `.abx-host` colours in `redefined.css`, `.topbar` height and `calc-open`/palette/modal classes (to leave keys alone), `_ASSET_TYPES`, `ABX_CARDS_DIR` | KV only for the learner: `user:{email}:abx_progress` (`GET`/`PATCH /api/redefined/abx/progress`: best per bug, day results, Drug spin and Fill the board bests, missed-bug list `due`; ids are checked against the card files, so renaming a bug or drug id drops its saved scores) and `abxreport:{bug}:{drug}:{site}:{userhash}` (`POST …/abx/report`; admin `GET …/abx/reports`, `POST …/abx/reports/status`); nothing in progress, bookmarks or history. Feature-flag logic: `_abx_user` uses `_has_feature(user, "theory")`, so it follows the Topics flag in all three flag copies. A card carries its own `label`, `tag` (bugs) and `column` (drugs); a playable bug must also be listed in `_DECKS` (`portal/abx.py`), which `test_abx.py` checks against the drafts too; its group must be a `_GROUP` key, and it reaches a wheel only with 8 drugs graded at its lead site (`_BET`); a new bug label wants a drawing in `LOOK` and a new bug group an `EASY` list (`abx.js`); a new drug id belongs in `DRUG_ORDER` (the build stops without it); a new site needs a name in `SITE` and a new drug class a shelf in `SHELVES` (`abx.js`, else "Other classes"); Drug spin and Fill the board read the same `cells.json` rows through `look()` (nothing new in the payload; a drug needs 3 covered and 3 trap or no-cover bugs among playable bugs to be spun), and keep `spin`/`fill` best scores in the same `abx-pilot-1` key, so renaming bug or drug ids orphans those too; `scripts/abx_cards/signoff.json` (by, on, signed ids, held ids) is applied by `build.py` to `bugs.json`, so dropping or renaming a listed bug id stops the build, and the draft files must stay unsigned; renaming bug ids orphans device scores; `abx.js` matches the literal partner text "second active agent" in `cells.json`, so rewording it in the generator stops those bugs ever counting as covered (a partner is either a drug id or that exact phrase; any other free text never counts as covered); a bug's `pairs` (drug ids) drive the grid's "neither drug alone is cover" line, at the bug's own site only, and that line quotes `if_unavailable` when its text names every drug of the pair, so rewording either changes what Compare says; `decks` (`portal/abx.py`) joins a lone small deck to the smallest other one; renaming `.topbar` or the palette/modal ids breaks sticky headers or key handling |
| **P-33 Back button, device copy** | every overlay must open with `layerOn(key, close)` and close with `layerOff(key)`; every reader item through `openReader(top, body, kind, id)` plus a case in `openItem`; every card/MCQ set through `openSet` / `openRun` and end through `endSet`; nothing else may call `history.pushState`/`back`. `ABX` calls `opts.nav(screen)` and offers `show(screen)`. Device copy: `<meta name="hc-user">` (hash of the account), `?v=` of `redefined.js`, bootstrap JSON text, progress | all views (`render`, `readURL`), P-06, P-08, P-09, P-10, P-11, P-13, P-15, P-16, P-26, P-29, P-31. A bootstrap field added on the server reaches a returning learner a moment after the first draw; `useCatalogue` must clear any new cache derived from `D` |
| **P-34 Motion** | `render` / `renderNav` (highlight positions before and after), `NAV` order and `S.pm` (view params as they were before drawing) for the direction, `data-ring` / `data-v` on `ringHTML`, `.donut`, `.topicbars`, `.opt`, `.explain`, `.tr.now`; `pullClose` calls the P-33 close functions | visual only. A new screen reached without `go`, `showPage`, `openSet` or `openRun` must call `enter()`; a new segmented control needs an `aria-label` for the highlight to glide |
| **P-32 ECMO console trainer** | `portal_static/ecmo.html` (self-contained; reads `hc2-theme`, Google Fonts), `legacy._get_session_user`, `redefined.css` `.digest` (card) | Today card and search entry only. No KV, progress, streak, flags or pipelines |
| **P-07 Theory** | G-01/G-02 output, `load_theory_notes`, `theory_notes_meta.json` | P-08 (deck↔note matching in `decksFor` via normalised titles), P-09 (`mcqsFor`), P-15, P-16 (`note:`), P-17, P-06, C-05, G-04/05/06/07 (all read note files) |
| **P-08 Flashcards** | G-04, `load_flashcard_decks`, `sm2`, progress (P-20), bookmarks (P-16) | P-06, P-17, P-05 (due counts), P-21 (admin due calc), C-04 |
| **P-09 MCQs** | G-06/seeds/C-06, `_load_mcq_store`, progress (P-20), report endpoint | P-06, P-17 (wrong list), P-05, P-21, C-06 (reports), console MCQ counts in C-05 |
| **P-10 Pearls** | G-03 Pass 2, G-05, `pearls.json`, IndexedDB cache | P-06 none; P-16 (`pearl:`), P-15, `pearl_of_day` in P-04/P-05, C-03, C-02 cascade |
| **P-11 Guidelines** (P-12 Papers removed 2026-12-25) | G-03, `sent_summaries.json`, summary JSON files, `guideline_bundles/` (`short` = `h1`, `brief` = `subtitle`, shown on tiles and rows); P-07 (`kindSwitch`, `tKind`) | P-06 (digest picks), P-15, P-16, P-19, G-06 (guideline MCQs), G-07 (links) |
| **P-13/P-14 Trials** | X-13 `scripts/unify_trials.py` ← archived raw ESBICM + condensed trial data (`archive/trials_raw/`, no in-repo producer) + `trials_curation/`; `UNIFIED_TRIALS_INDEX_FILE` (runtime reads only the unified store since Phase 3) | P-04 bootstrap rows (filtered by `unified_trial_visible`: `trials` flag × `status` × admin), `/api/trial/{slug}` (same rule), P-06 (digest key `id`), P-16 (bookmarks `trial:`/`condensed:`), P-18 (palette) |
| **P-15 Related** | G-07, `entity_catalog` (summaries + notes + decks) | Any entity id change (P-07/P-08/P-11/P-12) invalidates edges until re-linked |
| **P-16 Saved** | P-01, KV bookmarks, `BOOKMARK_KINDS`, ref formats | P-21 (admin counts/reset) |
| **P-20 Progress** | P-01, KV | P-05, P-06, P-07, P-08, P-09, P-17, P-21 |
| **P-21 Admin users** | P-01 admin flag, `/api/admin/users*`, `/api/redefined/admin/*`, `FEATURE_FLAGS` | All feature gating; audit log |
| **C-05 Theory console** | `modules/theory.py` (same taxonomy rule as portal), subprocess CLIs of G-04/G-06; `modules/bundles.py` (a note replaced by a bundle is read-only here) | Portal P-07 on next push; flashcard/MCQ ids regenerate (orphans progress) |
| **C-13 Bundles console** | `note_bundle.ingest.ingest_texts` (= watcher core), `project`, `store`, `render`; `NOTE_BUNDLES_DIR` | `note_bundles/<uid>/` + the three stores (on push: portal P-07/P-09/P-10 when `NOTE_BUNDLES=1`, projected items keep their ids so progress is unaffected); guards in C-03/C-04/C-06 |
| **C-06 MCQ triage** | KV `mcqreport:*`, MCQ files, `mcq_quality` | P-09 (rejected hidden after push) |
| **C-08 Push** | git state of the author's checkout | Production content; can collide with G-01 pushes |
| **G-01 Ingest** | G-02, G-04, G-05, G-06, G-07 (subprocess CLIs), git | P-07, P-08, P-09, P-10, P-15, production deploy |
| **G-03 Generator** | `llm`, `schema`, `ocr`, `vocabulary`, `tracking`, G-07 | P-10, P-11, P-12, P-15, C-02, G-06 (guideline MCQs), `maintainer` |
| **G-06 MCQ generator** | `revamped_webapp.load_theory_notes`, `llm`, `mcq_quality` | P-09, P-17, C-06 |
| **G-07 Linker** | `linking.entity_catalog` ← summaries + notes + decks | P-15 |

## 4. Change-impact quick matrix

Find the file you are changing → read which features/files you must re-check.

| If you change… | Re-check |
|---|---|
| `portal/auth.py` (flags, session, user shape) | `redefined_ui._has_feature`, `webapp_google`, `dashboard/modules/accounts.py`, `redefined.js` `D.features`, admin Users UI, `scripts/test_auth.py` |
| `portal/loaders.py` return shapes | `redefined_ui` (`_articles`, `_note_index`, `_pearl_pack`, bootstrap), `mcq_generator.theory_sources`, `linking`, JS consumers |
| `redefined_ui.py` bootstrap keys | `redefined.js` (`D.*`), console never reads them |
| `redefined.js` progress fields (`e,i,d,r,l,n,c,a,t,p,r`) | `redefined_ui._clean_progress`, `PROGRESS_LIMITS`, `redefined_admin_user`, `admin/user/progress`, digest, pending |
| `redefined.js` `bump`/`hist` event shape or `_history_merge` rules | `daySheet`, `HKIND`, admin Users view, `/api/redefined/history`, `redefined_progress_patch` caps |
| `acumen_core/html_to_md.py` output shape or `html_topic_check` rules | `ingest_watcher` place step, sidecar consumers (classify, flashcards, pearls, MCQs, linking, print, search), skill `hackccm-html-topic/contract.md`, `scripts/validate_topic_html.py`; `bs4` is pipeline-only (`requirements-pipeline.txt`), not in the portal `requirements.txt` |
| `acumen_core/note_bundle/*` (spec, render, template/) | `.claude/skills/hackccm-note-bundle/validate_bundle.py` + `dialect.md` (generated; rebuild with `scripts/build_skill_validator.py`), `scripts/test_note_bundle.py`, `scripts/migrate/roundtrip_corpus.py` + `pixel_corpus.js` (DOM/pixel gate), `docs/NOTE_BUNDLE_SPEC.md` (a test checks every error code is documented); once wired (later phases): portal loaders, ingester, console |
| `scripts/inventory_items.py` join keys or `portal/loaders.py` note shape | `scripts/migrate/build_seeds.py`, `seed_gate.py` (Phase 3 seeds and Gate G3) |
| `flashcard_engine.py` card rules or `acumen_core/mcq_quality.py` | `acumen_core/note_bundle/validate.py` (mirrored rules), `scripts/migrate/parity_check.py` |
| `hcBridge` / frame message protocol in `redefined.js` | `mountHtmlTopic`, `buildFrameToc`, `openTableView`, theme sync, `contract.md` ("What the portal does to the page"), the IV Fluids topic |
| `acumen_core/flashcards.py` store layout | `load_flashcard_decks`, `dashboard/modules/flashcards.py`, `linking.deck_entities`, `classify_theory`, `flashcards.py`, `flashcards_index.json` |
| `acumen_core/config.py` path constants | every pipeline, `portal/settings`, console, `.vercelignore` allow-list, `WEB_APP_FILES` (syncer) |
| `acumen_core/llm.py` signatures | `generator`, `maintainer`, `flashcards.py`, `classify_theory`, `theory_pearls`, `mcq_generator`, `linking`, console regenerate |
| MCQ schema or `mcq_quality` | `mcq_generator.validate`, `dashboard/modules/mcqs.EDITABLE`, `_mcq_index`, JS MCQ views, 201 seeded questions |
| Taxonomy (`subtopics.json`, folder names) | notes, flashcard files, MCQ files, pearls `system/subtopic`, `decksFor`, console theory move, cascade, linker |
| CLI flags of `flashcard_engine.py` (`--file --force --llm --gemini --dry-run --audit`) / `flashcards.py` / `mcq_generator.py` / `theory_pearls.py` / `classify_theory.py` | `ingest_watcher.run` calls, `dashboard/modules/theory.py` job spawner |
| `vercel.json` / import order in `webapp_redefined.py` | production routing, Google OAuth, every route copied into `redefined_ui.app` |
| KV key names | portal auth/bookmarks/progress, console accounts/mcqs, `scripts/*`, any stored production data (needs migration) |
| `scripts/unify_trials.py` record/row shape (incl. `status`) or `trials_curation/` ids | `portal/loaders` unified helpers, `/api/trial/{slug}`, `redefined_ui.UNIFIED_ROW_KEYS`, `redefined.js` (`trRow`, `renderTrial`, `visualAbstract`, `forest`, `appliesBlock`, `openRef`, digest), saved `trial:` bookmarks; rerun the converter and commit `output_files/trials/` |
