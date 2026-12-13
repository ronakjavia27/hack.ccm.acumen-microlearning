# Changelog

Chronological record of **meaningful** changes (features, behaviour, data contracts, infra, docs structure). Newest first. Trivial typo/CSS tweaks do not belong here; use `git log` for those.

**Entry format** (copy for each change):

```
## YYYY-MM-DD — <short title>
- **Type:** feature | fix | refactor | data | infra | docs | security
- **Features:** P-xx, C-xx, G-xx (IDs from FEATURES.md)
- **Summary:** what changed and why (1-3 lines)
- **Files:** key paths
- **Dependencies checked:** upstream/downstream features reviewed (from DEPENDENCY_MAP.md)
- **Verification:** what was run / observed
- **Docs updated:** which docs changed
- **Follow-ups:** open items, migrations, risks (IDs from PROJECT_STATUS.md)
```

---

## 2026-12-13 — New `syncer.py`: safe laptop <-> cloud git sync
- **Type:** feature (new standalone dev tool; no portal, pipeline, KV or data-contract change)
- **Features:** G-09 (re-created; the old email/git-sync `syncer.py` was removed earlier today and shares nothing with it)
- **Summary:** `python syncer.py status|pull|push|sync` (stdlib only, Windows/macOS/Linux). Pull auto-handles the failures seen after Claude changes files in the cloud: files deleted in the cloud (local edits backed up, gitignored files kept), "untracked working tree files would be overwritten" (identical copy dropped, different copy backed up), stale `index.lock`, local edits (stashed and re-applied, conflicts resolved cloud-wins with backups), diverged conflicting commits (rebase aborted, nothing changed, exit 3). Push rejects the upload when the cloud branch is newer (shows files changed on both sides and deletions, offers to pull first; `--yes` never pulls by itself), asks before deleting tracked files (mass deletion needs a flag), refuses `main`/`master` (production redeploys), secret-looking files/lines, files over 90 MB and a running `ingest_watcher.py`. Never force-pushes. Moved-aside files go to `.sync_backup/<timestamp>/`.
- **Files:** `syncer.py`, `scripts/test_syncer.py`, `.gitignore` (`.sync_backup/`), `.vercelignore` (`syncer.py`, `.sync_backup/`), `AGENTS.md`, `HOW_TO_RUN.txt`, `FILE_INDEX.txt`, `CLAUDE.md`, `docs/FEATURES.md`, `docs/DEPENDENCY_MAP.md`
- **Dependencies checked:** nothing imports it; it only calls `git` and reads `ingest.lock` (same JSON `{pid,start}` as `ingest_watcher.py`). It does not replace the watcher's own batched push or the console `PushWorker` (R13: three pushers now exist; the watcher lock check is the only coordination).
- **Verification:** `scripts/test_syncer.py` 27/27 on throw-away repos (cloud deletions, overwrite collisions, ignored-file deletions, stash conflicts, diverged commits, stale/fresh index.lock, cloud-newer rejection, `--pull-first`, deletions, main refusal, secret scan, watcher lock, in-progress merge, detached HEAD, dry runs). A first test run hit the real repository because sub-parser defaults overwrote `--repo`; nothing was changed (secret scan and "up to date" stopped every command), the bug is fixed (SUPPRESS defaults), the script prints `Repo: <path>` on every run and the tests assert it. Not tested: Windows (paths, `tasklist`), real GitHub credentials/rate limits, `--branch` different from the current branch.
- **Docs updated:** as listed
- **Follow-ups:** rotate the old Gmail password (R1); run `python syncer.py pull --dry-run` on the laptop first

## 2026-12-13 — Repo cleanup, part 5: unused `together` dependency, stale `.vercelignore` entries
- **Type:** infra / docs (no behaviour change)
- **Summary:** Removed `together` from `requirements-pipeline.txt` (no code imports it or calls its API; `flashcards.py` only accepts `--llm openrouter|gemini`) and the `--together` documentation in `AGENTS.md`. Pruned 8 `.vercelignore` lines that point at files removed earlier in this cleanup (`graphify-out/`, `data/`, `health_report.json`, `format_updates_log.txt`, `package.json`, `package-lock.json`, `pnpm-lock.yaml`, `Dockerfile`); the protective patterns (`.env`, `node_modules`, `backups/`, `*.log`, `*_ledger.json`, …) stay.
- **Files:** `requirements-pipeline.txt`, `.vercelignore`, `AGENTS.md`
- **Dependencies checked:** grep for `import together`, `from together`, `Together(`, `api.together` outside archives: none; the Vercel portal installs `requirements.txt` (never listed `together`), and the pruned paths no longer exist, so the deployed bundle is unchanged.
- **Verification:** portal responses vs baseline, compile, imports, test suite (see below)
- **Follow-ups:** none

## 2026-12-13 — Repo cleanup, part 4: unused `acumen_core/config.py` constants
- **Type:** refactor (no behaviour change)
- **Summary:** Removed 15 constants nothing reads: `WEB_APP_FILES`, `ERROR_LOG_FILE`, `FORMAT_LOG_FILE`, `CONDENSATION_GEMINI_API_KEY`, `THEORY_BOOKS_DIR`, `CONDENSATION_PROGRESS_FILE`, `CONDENSATION_PROMPT_FILE`, `TRIALS_DATABASE_DIR`, `TEMPERATURE_CONDENSATION`, `MAX_TOKENS_CONDENSATION`, `SYSTEM_TO_SPECIALTY`, `CONDENSATION_MODELS`, `GEMINI_CONDENSATION_MODEL`, `CONDENSATION_TENCENT_MODEL`, `PEARLS_JSON_FIELDS` (its only user was a dead import in `generator.py`, also removed). The condenser script they served is not in the repo. Matching unused env vars dropped from `.env.example` (`CONDENSATION_GEMINI_API_KEY`, `GEMINI_CONDENSATION_MODEL`, `CONDENSATION_TENCENT_MODEL`).
- **Files:** `acumen_core/config.py`, `generator.py` (import), `.env.example`, `AGENTS.md`, `docs/FEATURES.md`, `.claude/skills/{architecture-audit,feature-change}/SKILL.md`
- **Dependencies checked:** identifier scan (word match) of every constant across `*.py/*.js/*.html/*.json` outside archives: zero references for each removed name; no `from config import *` anywhere.
- **Verification:** see below (portal responses vs baseline, compile, imports, tests)
- **Follow-ups:** a few other config imports are dead in their modules (`FLASHCARDS_DIR`, `FLASHCARDS_LEDGER_FILE` in `flashcards.py`; `FLASHCARDS_DIR` in `acumen_core/linking.py`; `BASE_INPUT_DIR`, `EXCEL_TRACKER_FILE`, `JSON_TRACKER_FILE` in `generator.py`; `JSON_TRACKER_FILE`, `OUTPUT_DIR`, `PEARLS_JSON` in `portal/settings.py`); left alone, they are imports, not config constants

## 2026-12-13 — Repo cleanup, part 3: one-time and migration-safety scripts
- **Type:** refactor / docs (no portal, pipeline or data-contract behaviour change)
- **Summary:** Removed `scripts/archive_content.py` (one-time archive, already applied 2026-12-12), `scripts/golden_snapshot.py` (byte-level snapshot/compare of everything the portal serves) and `scripts/inventory_items.py` (card/MCQ/pearl-to-note map). Both dev scripts were the safety net of the note-bundle migration, which the archive superseded. For regression checks use the CLAUDE.md approach (import `webapp_redefined` with `KV_LOCAL=1`, hit endpoints with `TestClient`); a byte-identical baseline can be rebuilt ad hoc or restored from git history.
- **Files:** the three scripts; `AGENTS.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt` (migration safety-net section), `PROJECT_STATUS.md`, `docs/DEPENDENCY_MAP.md`
- **Dependencies checked:** grep for the three names: no importer in code, skills or tests; only docs and `.gitignore` (`migration_work/`, left in place, harmless)
- **Verification:** portal responses byte-identical to the pre-cleanup baseline, all `.py` compile, `test_note_bundle.py`, `unify_trials.py --validate`
- **Docs updated:** as listed

## 2026-12-13 — Repo cleanup, part 2: syncer.py and scripts/migrate/
- **Type:** refactor / docs (no portal, pipeline or data-contract behaviour change)
- **Features:** G-09 (Syncer) retired
- **Summary:** Removed `syncer.py` (git sync, email dispatch, subscriber sync; the only file holding the hard-coded SMTP credential) and all of `scripts/migrate/` (note-bundle migration tooling for Phases 3-8: converters, seed/enrich/cutover, round-trip and parity checks, ingest and console sandboxes, `migration_decisions.json`). The migration was superseded by the 2026-12-12 archive. `scripts/test_note_bundle.py` loaded `migrate/md_to_hcm.py` in two tests: `md_to_hcm_converts_a_legacy_note_cleanly` was dropped with its converter, `plain_keeps_text_of_raw_blocks_but_not_scripts` was kept and rebuilt on the `good_files()` fixture. **The Gmail app password is still in git history; rotating it at Google is still required (R1).**
- **Files:** deletions as listed; `scripts/test_note_bundle.py`; `acumen_core/config.py` and `ingest_watcher.py` (comments only); `CLAUDE.md`, `AGENTS.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt`, `PROJECT_STATUS.md`, `docs/{ARCHITECTURE,FEATURES,DEPENDENCY_MAP,NOTE_BUNDLE_SPEC}.md`
- **Dependencies checked:** grep for `syncer` and every `scripts/migrate` module name across code, skills and docs: no importer in production code (`ingest_watcher.py` only mentioned `syncer.git_sync` in a docstring; it pushes with its own git calls); `WEB_APP_FILES` in `config.py` is now unused (left in place); only `test_note_bundle.py` loaded a migrate module.
- **Verification:** see part 1 checks re-run after the change (portal responses byte-identical to the pre-cleanup baseline, all `.py` compile, pipeline/console imports, `test_note_bundle.py`, `unify_trials.py --validate`). Not tested: nothing else depended on the removed files.
- **Docs updated:** CLAUDE.md, AGENTS, FILE_INDEX, HOW_TO_RUN, ARCHITECTURE, FEATURES, DEPENDENCY_MAP, NOTE_BUNDLE_SPEC, PROJECT_STATUS (pending #1, R1)
- **Follow-ups:** rotate the Gmail app password (R1); `scripts/archive_content.py`, `golden_snapshot.py`, `inventory_items.py` are also one-time/dev-only and could go next; `WEB_APP_FILES` and the email-related `config.py` constants are dead

## 2026-12-13 — Repo cleanup: legacy scripts, stale logs, dead artifacts
- **Type:** refactor / infra / docs (no portal, pipeline or data-contract behaviour change)
- **Features:** G-08 (Maintainer) and G-10 (Markdown backfill) retired; no P-/C- features touched
- **Summary:** Removed files that nothing in the running system reads: `maintainer.py` (PDF-pipeline health/repair CLI, superseded by `generator.py --status`), `backfill_markdown.py` (imported the non-existent `master_app_together`, could not run), tracked runtime logs (`linker*.log`, `generator.log`, `format_updates_log.txt`, `master_error_list_2026-07/08.txt`), orphaned progress/tracker JSON (`health_report.json`, `pearl_updater_progress.json`, `trial_condensation_progress.json`, `pearls_processed.json`), `backups/` (95 MB of July 2026 snapshots), `graphify-out/` (generated graph), `data/auth_kv.json` (R5), the broken `Dockerfile` (R2), unused Node manifests (`package.json`, `package-lock.json`, `pnpm-lock.yaml`, R9) and `scripts/test_auth.py`. Everything stays in git history. `.gitignore` now ignores the regenerated logs/reports, `backups/` and `graphify-out/`.
- **Files:** deletions as listed; `.gitignore`; `AGENTS.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt`, `PROJECT_STATUS.md`, `docs/{ARCHITECTURE,FEATURES,DEPENDENCY_MAP}.md`, `.claude/skills/architecture-audit/SKILL.md`
- **Dependencies checked:** grep of every removed name across `*.py/*.js/*.html/*.json` outside archives: only `generator.py` (a comment about `maintainer.py`) and unused constants in `acumen_core/config.py` (`PEARLS_TRACKER`, `FORMAT_LOG_FILE`, `CONDENSATION_PROGRESS_FILE`, `LINKER_LOG_FILE`) mention them; `LINKER_LOG_FILE`/`generator.log`/`dashboard/backup.py` recreate their files on demand; `.vercelignore` already excluded every removed artifact, so the Vercel bundle is unchanged.
- **Verification:** `KV_LOCAL=1` import of `webapp_redefined` + `TestClient`: `/api/redefined/bootstrap`, `/api/me`, `/` byte-identical (md5) before vs after; all repo `.py` compile; `dashboard_app`, `generator`, `flashcard_engine`, `mcq_generator`, `theory_pearls`, `classify_theory`, `ingest_watcher`, `flashcards` import; `ingest_watcher.py status`, `scripts/test_note_bundle.py` (95 tests, 0 failed), `scripts/unify_trials.py --validate` (326 records, 0 errors), `node --check portal_static/redefined.js`. Not tested: the console backup button (creates `backups/` on demand, code unchanged), `syncer.py`.
- **Docs updated:** AGENTS, FILE_INDEX, HOW_TO_RUN, ARCHITECTURE, FEATURES, DEPENDENCY_MAP, PROJECT_STATUS (pending #4, #8; R2, R5, R9, R11), architecture-audit skill
- **Follow-ups:** left for owner decisions: `syncer.py` (hard-coded SMTP credential, R1), `scripts/migrate/` and one-time scripts, superseded `docs/NOTE_BUNDLE_*_PLAN.md`, raw `trials_database/`, unused `acumen_core/config.py` constants, `FILE_INDEX.txt` still lists many long-gone scripts (R12)

## 2026-12-12 — Fix: trial-card tag pill overlapped the title on mobile
- **Type:** fix (note page template CSS, v2)
- **Summary:** In `acumen_core/note_bundle/template/topic.css` the `.tag` pill of a `::: trial` card was absolutely positioned top-right and overlapped long titles on narrow screens. Up to 900 px wide it now sits in its own row above the title (`.trial{padding-top:40px}`, `.tag{left:13px;right:auto;top:10px}`); wider screens are unchanged. Template v1 (`topic.v1.css`, the pre-bundle portal look) is untouched.
- **Verification:** Playwright on the rendered septic-shock note: 5 trial cards, title/tag overlap measured with text line boxes: 5/5 at 390 px before, 0/5 at 390, 430, 700, 800, 900, 1000 and 1280 px after; screenshot checked at 390 px; `test_note_bundle` 95/95, `console_check` 50/50. Not tested: real devices, dark mode.
- **Docs updated:** `docs/CHANGELOG.md`

## 2026-12-12 — Archive of the migrated notes (archived_stuff/)
- **Type:** data / infra
- **Summary:** Owner decision: instead of repairing the 72 migrated notes, archive them and author new notes with the skill. `scripts/archive_content.py --apply` moved with `git mv` (history kept) `note_bundles/` (72 bundles), `DROP/` (legacy HTML sources), `output_files/{Theory MDs,flashcards,mcqs,flashcards_index.json,related_links.json}` and the ledgers `flashcards_ledger.json`, `mcq_ledger.json`, `theory_pearls_ledger.json`, `links_ledger.json` into `archived_stuff/`, split the 1,626 bundle-owned pearls out of `pearls.json` into `archived_stuff/pearls_bundle_owned.json` (3,242 guideline/paper pearls stay) and recreated `note_bundles/` empty (`.gitkeep`). Kept: guideline/paper summaries (284 articles), trials (326), calculators. `.vercelignore` excludes `archived_stuff/`. Local tag `pre-archive`. Branch only: **not merged to `main`, production unchanged.**
- **Files:** `archived_stuff/**`, `pearls.json`, `note_bundles/.gitkeep`, `.vercelignore`, `scripts/archive_content.py`, docs
- **Dependencies checked:** no code references the repo `DROP/`; portal/console/watcher read the stores through `acumen_core.config` paths and tolerate missing dirs (tested); `project.py` recreates `output_files/{flashcards,mcqs}` on first ingest (tested via `ingest_e2e`)
- **Verification:** `test_note_bundle` 95/95; `ingest_sandbox` 32/32; `ingest_e2e` 27/27 (worktree of the archive commit); `console_check` 50/50; `console_roundtrip` 14/14; portal bootstrap flag 0/1: notes 0, decks 0, MCQs 0, articles 284, pearls 3,242, trials 326; first-note test in a worktree: the skill's ABGA example ingests (25 cards, 8 MCQs, 12 pearls) and the portal then serves 1 note, 1 deck, 8 MCQs, 3,254 pearls and the note page (200). Earlier isolated experiment: Playwright 430 px no page errors on the empty library. Not tested: production, empty-state wording in a browser after the final commit, Today digest and related links with no notes, the print route, learner-state behaviour (progress/bookmarks on archived ids stop resolving).
- **Docs updated:** `docs/NOTE_BUNDLE_ARCHIVE_PLAN.md`, `docs/CHANGELOG.md`, `PROJECT_STATUS.md`, `AGENTS.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt`
- **Follow-ups:** merge to `main` only when enough new notes exist; production `NOTE_BUNDLES=1` is then needed for the new notes to render from bundles; rebuild/upload the skill zip; `docs/DEPENDENCY_MAP.md` rows that mention the migrated stores still describe the pre-archive layout (stores are empty until new notes are ingested)

## 2026-12-12 — Skill and validator: reject mega-cards and editorial meta-text; archive plan
- **Type:** feature (validator rules + skill) / docs
- **Features:** note-bundle library, chat skill (see NOTE_BUNDLE_SPEC)
- **Summary:** New validator codes `E-CARD-MEGA` (card back with 3+ `**Label:**` segments), `E-META` ("source note", "the note says…", "Correction to the source note", "The source states…" in the topic or any item text) and warning `W-MCQ-LENGTH-TELL`; concept card back range 150-700 chars (was 200-1,200). `E-CARD-MEGA`/`E-META` are warnings in migrate mode, so the 72 migrated bundles still validate (72/72). The skill's two examples contained both defects and were rewritten (mechanical-circulatory-support loses its "Corrections to the source note" section, 2 corr cards dropped, one card replaced, deck 17 -> 16); `SKILL.md` gained rules 6-7 plus card/MCQ/pearl craft guidance; `dialect.md` and `validate_bundle.py` regenerated. `scripts/migrate/ingest_e2e.py` now starts from an empty `note_bundles/` (it had broken at the Phase 8 cutover). New plan `docs/NOTE_BUNDLE_ARCHIVE_PLAN.md` (archive old content, author new notes with the skill); the quality and Phase 9 plans are marked superseded. No bundle content, store, portal or console code changed.
- **Files:** `acumen_core/note_bundle/{spec,validate}.py`, `.claude/skills/hackccm-note-bundle/**`, `docs/NOTE_BUNDLE_SPEC.md`, `scripts/test_note_bundle.py`, `scripts/migrate/ingest_e2e.py`, docs
- **Dependencies checked:** ingest/console/watcher call `validate_bundle` (the new E-codes apply to new notes and edits of non-seed bundles; seeds use migrate mode); `scripts/build_skill_validator.py` embeds the validator (regenerated, `--check` ok)
- **Verification:** `test_note_bundle.py` 95/95; `ingest_sandbox` 32/32; `ingest_e2e` 27/27; `console_check` 50/50; `console_roundtrip` 14/14; 72/72 seeds ok in migrate mode; both examples ok in chat mode; archive experiment in an isolated worktree (portal flag 0/1, console, watcher, Playwright 430 px: no errors on an empty library). Not tested: production, the claude.ai skill upload, the empty-state copy review.
- **Docs updated:** `docs/NOTE_BUNDLE_SPEC.md`, `docs/CHANGELOG.md`, `docs/NOTE_BUNDLE_ARCHIVE_PLAN.md` (new), `docs/NOTE_BUNDLE_CONTENT_QUALITY_PLAN.md`, `docs/NOTE_BUNDLE_PHASE9_PLAN.md`, `PROJECT_STATUS.md`
- **Follow-ups:** re-upload the skill zip to claude.ai; the DROP test note must be re-authored (it fails `E-CARD-MEGA`); owner answers in the archive plan section 7.

## 2026-12-12 — Note-bundle content quality plan (docs only)
- **Type:** docs; no code or data change
- **Summary:** `docs/NOTE_BUNDLE_CONTENT_QUALITY_PLAN.md`: plan to (A) remove editorial "source note" meta-text from the 72 bundles, (B) raise flashcard/MCQ/pearl quality in reviewed waves, (C) stop the chat skill reproducing the defects. Based on read-only audits and a 3-bundle scratch pilot; no `note_bundles/` content changed. Awaiting owner approval.
- **Docs updated:** `docs/CHANGELOG.md`
- **Follow-ups:** owner decisions listed in the plan (section 5); Track A should precede production `NOTE_BUNDLES=1`.

## 2026-12-12 — Note-bundle migration: Phase 9 plan (docs only) + Vercel preview flag
- **Type:** docs / infra; no code or data change
- **Summary:** `docs/NOTE_BUNDLE_PHASE9_PLAN.md`: plan to retire the legacy theory path (legacy files, legacy ingest, per-note engines, Console Theory view, the `NOTE_BUNDLES` flag) after a stable production period; gates G9a-G9d, rollback, risks, open questions. Infra: Vercel env var `NOTE_BUNDLES=1` created for the **Preview** target and the git branch `ccr-d556b394-aeenxw` only (production and other previews unchanged, still off); it takes effect on the next deployment of that branch.
- **Docs updated:** `docs/CHANGELOG.md`, `PROJECT_STATUS.md`
- **Follow-ups:** owner reviews the preview, then decides the push to `main` and the production flag; Phase 9 needs its own go-ahead after the stable period.

## 2026-12-12 — Note-bundle migration, Phase 8 (data cutover, LOCAL commit only): 72 bundles in `note_bundles/`, projected onto the real stores, 352 dangling items dropped
- **Type:** data (production-affecting on push to `main`); **not pushed, `NOTE_BUNDLES` still off everywhere**
- **Features:** X-14, X-15, X-16, P-07/P-09/P-10 data; C-13 data. Owner decisions applied: ship the 72 **seed** bundles only (the 22 enriched notes wait for review), run the real projection locally and commit, drop the 352 dangling items, remove the Solid_Organ_Trauma widget block
- **Summary:** `scripts/migrate/cutover.py --bundles migration_work/seeds --apply` (dry run is the default and was run first on copies, same numbers): copied the 72 seed bundles into `note_bundles/` (5.1 MB); removed the class-finder `::: html` block from the `solid-organ-trauma` bundle (1,438 chars; bundle rev 1, history line; the widget moves to the future static calculators page); projected every bundle onto `output_files/flashcards`, `output_files/mcqs` and `pearls.json` (2,051 cards, 545 MCQs, 1,626 pearls claimed and stamped, 0 added/removed/moved, 0 conflicts; second pass 0 ops); dropped the dangling legacy items (153 cards, 174 MCQs, 25 pearls, none claimed, none missing), which empties 7 flashcard decks (6 Cardiology, 1 Gastroenterology) and 42 MCQ files (deleted); rebuilt `flashcards_index.json`. Store totals: cards 2,204 -> 2,051, MCQs 719 -> 545, pearls 4,893 -> 4,868 (the other pearls come from PDF summaries and are untouched). Legacy theory files stay in `output_files/Theory MDs/` until Phase 9.
- **Files:** `note_bundles/**` (new, 72 folders), `output_files/flashcards/**`, `output_files/mcqs/**`, `output_files/flashcards_index.json`, `pearls.json`, `scripts/migrate/{cutover.py (new),bundle_golden_diff.py}`, `.vercelignore` (comment only)
- **Verification:** dry run == apply numbers; `scripts/test_note_bundle.py` 92/92, `ingest_sandbox.py` 32/32, `console_check.py` 50/50, `console_roundtrip.py` 14/14, skill validator up to date. Golden snapshots on the post-cutover repo, `NOTE_BUNDLES=0` vs `=1` (`bundle_golden_diff.py p8_flag0 p8_flag1`): RESULT OK: MCQ and pearl payloads byte-identical, 66 html notes DOM-identical, 5 md notes key-identical, Solid_Organ_Trauma DOM differs by design (widget removed), 6 retired notes aliased; flag-1 bootstrap serves 72 notes, 100 decks, 545 MCQs, every theory MCQ `source.ref` resolves, a retired id still opens its survivor. Flag-0 portal imports and serves as before (minus the dropped items).
- **Observed difference (accepted, cosmetic):** with the flag on, the print page of a bundle note is built from the bundle text, so its title carries the page h1's emoji (e.g. "🩸 Arterial Blood Gas…") and the embedded markdown has no "generated from" marker; the `## ` headings are identical and word counts within 2% (the diff script now reports this as info; the Phase 5 print goldens predate the print-route fix, which is why this was not flagged then).
- **Not tested here:** production (Vercel build, KV, Google auth), the push, the flag in Vercel, md-shape notes in a browser, users' bookmarks/progress against retired ids on real KV (alias mapping is unit-tested and was exercised locally only).
- **Docs updated:** `docs/CHANGELOG.md`, `PROJECT_STATUS.md`, `docs/NOTE_BUNDLE_SPEC.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt`, `docs/ARCHITECTURE.md`
- **Follow-ups (each needs your go-ahead):** review `git diff --stat` / the commit; push to `main` (redeploys production; first deploy is behaviour-neutral); then you set `NOTE_BUNDLES=1` in Vercel and run the smoke checklist (5 notes, progress ring and Read state of a note read before, a saved note bookmark, a deck of a migrated note, MCQ "Read: note", Related, print). Rollback: `NOTE_BUNDLES=0` in Vercel, or `git reset --hard pre-cutover` locally. Enriched notes can ship afterwards as ordinary console/drop edits.

## 2026-12-12 — Note-bundle migration, Phase 7: console Bundles view (edit, check, preview, export, re-project) and owned-item guards
- **Type:** feature (console); no portal or SPA change; no store, bundle or `note_bundles/` file was modified by this change (all tests ran on temp stores / copies)
- **Features:** C-05 (Theory console), C-03/C-04/C-06 (pearls, flashcards, MCQ editors: guards), C-12 (generic routes: `ValueError` -> 400 on delete); new C-13 and X-16 (see FEATURES)
- **Summary:** (1) New console module `dashboard/modules/bundles.py` (kind `bundles`, id = uid) and view `views/bundles.js` (sidebar "Bundles"): list by uid/slug/rev with counts; editor with Topic, Items, Check, Preview (server-side render with the portal's template, in an iframe), Stores (projection dry run / re-project) and History tabs; "Export files" downloads the pair with headers filled (for an edit in chat/offline, then drop). Saving sends the `rev` it was loaded at (a stale rev is refused), forces the header lines to the stored slug/uid/rev, then runs `ingest.ingest_texts`, the same validate -> write -> project core the watcher uses (`ingest_pair` was split into `ingest_pair` + the file-free `ingest_texts`); a rejected edit returns the report and writes nothing; `E-CHURN` can be confirmed (`allow_churn`). `affected_paths` lists the bundle files and the store files written, so "Save & push" works like the other editors. Fixed routes `POST /api/bundles/{uid}/preview`, `GET .../export`, `POST .../project` (dry run by default) sit before the generic `/api/{kind}` routes; bundles cannot be deleted from the console. (2) Owned-item guards: MCQ content edits, pearl content edits, pearl delete/bulk-delete, flashcard regenerate/reclassify/move/deck delete/bulk delete are refused with a message pointing to Bundles when the item (or deck) carries `bundle_uid`; status changes (MCQ reject/restore, pearl visibility, card preserve/discard) stay allowed because the projection never changes status. The Theory module flags a file note replaced by a bundle (`bundle_uid` in the row, "bundle" chip) and refuses its edit, delete, bulk delete and Generate; the Theory sheet shows a banner instead of the Generate button. (3) `ingest.validation_mode`: an edit of a bundle with `meta.seed` (migrated from an old note) validates in `migrate` mode, where item-quality findings are warnings (all 72 seeds otherwise fail strict mode on legacy cards, which would make them uneditable); chat-authored bundles stay strict. This applies to the watcher too.
- **Files:** `dashboard/modules/bundles.py` (new), `dashboard/modules/{__init__,theory,mcqs,pearls,flashcards}.py`, `dashboard/app.py`, `dashboard/static/js/{app.js,views/bundles.js (new),views/theory.js}`, `dashboard/static/css/app.css`, `acumen_core/note_bundle/ingest.py`, `scripts/migrate/{console_check.py,console_roundtrip.py}` (new)
- **Dependencies checked:** generic console routes (`ValueError` was uncaught on delete / bulk-delete: now 400), `extra_endpoints` of `ModuleSpec` (not mounted by the generic routes, so the bundle routes are fixed routes in `app.py`), the push worker (`affected_paths` are repo-relative; paths outside the repo are returned as is), `dashboard/backup.py` (already includes `note_bundles/`), the watcher (shares `ingest_texts`; no lock between console and watcher: the `rev` check plus `Store.write`'s atomic swap turn a race into "stale, reload"), `mcq_generator`/`theory_pearls` (already keep `bundle_uid` items).
- **Verification:** `scripts/migrate/console_check.py` 50 checks, 0 failed (list/get/export/preview/update incl. stale rev, forged header, rejected edit, no-op, seed vs strict, project dry run/real/idempotent, every guard, theory refusals, unrelated note still editable); `scripts/migrate/console_roundtrip.py` (G7) 14 checks, 0 failed: export pair -> edit -> drop -> ingest -> portal (NOTE_BUNDLES=1) shows the edit, reader progress identical, no card/MCQ/pearl id changed, then a console save does the same. On a copy of the 72 enriched-store bundles: all 72 preview OK and three seed edits saved (warnings returned). `node --check` on all console JS; Playwright (desktop + 390 px, no console/page errors): Bundles list, editor tabs, Preview, save -> "rev 1", Theory list + bundled-note sheet. Regression: `scripts/test_note_bundle.py` 92/92, `ingest_sandbox.py` 32/32, `ingest_e2e.py` 27/27, `build_skill_validator.py --check` up to date, `import webapp_redefined` ok, console list endpoints 200, flag-0 golden snapshot identical to Phase 6 (165 files, 0 differ).
- **Not tested here:** "Save & push" and the push of bundle paths (no push was run); a real `CONSOLE_TOKEN` session; the Vercel console; the Export download in a browser; editing the real stores (everything ran on temp copies); `project_check.py` was not re-run (`project.py` unchanged).
- **Behaviour notes:** the console reads and writes `NOTE_BUNDLES_DIR` (default `<repo>/note_bundles`, which does not exist until the cutover), so the Bundles list is empty on the real repo until Phase 8. The Stores tab on a not-yet-projected bundle lists "update" ops: those are the pending stamps and note-ref rewrites. The `migrated` badge marks bundles validated in migrate mode; nothing clears `seed` yet (follow-up: clear it once a bundle passes strict mode).
- **Docs updated:** `docs/CHANGELOG.md`, `docs/FEATURES.md`, `docs/DEPENDENCY_MAP.md`, `docs/ARCHITECTURE.md`, `docs/NOTE_BUNDLE_SPEC.md`, `PROJECT_STATUS.md`, `AGENTS.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt`
- **Follow-ups:** Phase 8 cutover (own go-ahead: copy approved bundles into `note_bundles/`, project onto the real stores, drop the 352 dangling items, remove the Solid_Organ_Trauma widget block, `NOTE_BUNDLES=1` on Vercel); decide when `seed` is cleared; global console search does not include bundles yet.
- **Rollback:** revert the commit (console only; `ingest_texts` is a pure refactor plus `validation_mode`).

## 2026-12-12 — Note-bundle migration, Phase 6: projection of bundle items into the stores + ingester bundle mode (`INGEST_MODE`, default both)
- **Type:** feature (pipeline); no portal, console or SPA change; no store was modified by this change (all tests ran on copies / a separate git worktree)
- **Features:** G-01 (ingest watcher) extended; new X-15 (see FEATURES). Touches `mcq_generator.py` and `theory_pearls.py` (one-line guards)
- **Summary:** (1) `acumen_core/note_bundle/project.py`: projects a bundle's cards, MCQs and pearls into `output_files/flashcards`, `output_files/mcqs` and `pearls.json`. An existing store item whose id equals a bundle item id is claimed (stamped `bundle_uid/key/bundle_sha`, `data.legacy_source`, card `source` -> "bundle"), keeps its placement and status, and has its text taken from the bundle; notes retired into the survivor get their `source.ref` / `source_file` / `file_name` rewritten to the survivor's rel. Items edited in the console after a projection are HELD (reported, never overwritten); a rejected MCQ is never revived; items owned by nobody are never touched; removals are limited to the bundle's own items and refused above 30% unless allowed. Idempotent (second run: 0 operations, 0 files). (2) `acumen_core/note_bundle/ingest.py` + `ingest_watcher.py`: a dropped pair `<slug>.topic.md` + `<slug>.items.json` is paired by header slug, validated in ingest mode (all-or-nothing), written to `note_bundles/<uid>/` (new uid or rev + 1; items-only and topic-only updates of a known uid/rev accept a lone file; an identical re-drop is a no-op that completes a half-finished projection), and projected. Rejects write `<slug>.reject.txt` next to the dropped file (codes, "paste this into chat"), copy the files to `quarantine/<date>/errors/` and log to the monthly error list. No LLM, no preflight for bundle-only runs, no linker unless `INGEST_LINK=1`. `*.topic.md` is no longer a legacy candidate. `publish_paths` now includes `note_bundles/`; dropped pairs are deleted only after the push, when the bundle folder is tracked, unchanged and on origin. `status` lists bundle drops, rejects and waiting partners; `retry` clears rejects. Env: `INGEST_MODE=legacy|bundle|both` (default both), `INGEST_PAIR_WAIT=600`, `INGEST_LINK=0`; flag `--allow-churn`.
- **Files:** `acumen_core/note_bundle/{project.py,ingest.py}` (new), `ingest_watcher.py`, `acumen_core/config.py`, `mcq_generator.py`, `theory_pearls.py`, `scripts/migrate/{project_check.py,ingest_sandbox.py,ingest_e2e.py}` (new), `.env.example`
- **Couplings verified (plan 3.7 "unverified" list):** (a) pearl rows tolerate extra keys: `portal.loaders.load_pearls` only back-fills missing fields, the SPA reads `_PEARL_KEYS`, console edits copy the whole row; (b) the watcher pushes through its own `publish_paths`, `syncer.WEB_APP_FILES` is irrelevant (it lists portal code only); `.vercelignore` does not exclude `note_bundles/`, so the folder deploys; (c) `dashboard/backup.py` walks the whole repo except `EXCLUDE_DIRS`, so `note_bundles/` is in backups. `flashcard_engine` only removes `source == "engine"` cards, so claimed cards (source "bundle") are safe; `mcq_generator` and `theory_pearls` now also keep items carrying `bundle_uid` when they regenerate the same note.
- **Verification (G6):** invariance on copies of the real stores with the 72 seed bundles: 2,051 cards, 545 MCQs and 1,626 pearls claimed (matches the Phase 0 inventory), 0 added/removed/moved, no field changed except the additive stamps, `data.tier` added where missing, and the retired-note reference rewrites (30 cards `source_file`, 28 MCQ `source.ref`, 75 pearl `file_name`); second projection 0 operations. Enriched bundles (22 notes) project +191 cards, +67 MCQs, +90 pearls with their approved text edits and are idempotent too. Projection scenarios: console-edited card held, rejected MCQ stays rejected, add/remove/id assignment, churn refusal, id owned by another bundle refused. Library sandbox (32 checks): new, identical re-drop, topic edit, items-only, topic-only, stale rev, half pair then partner, duplicate slug, unknown uid, BOM+CRLF, evidence mismatch, option-length, churn with and without `--allow-churn`, fix and retry, crash between bundle write and projection (recovered by the next run), two bundles in a batch, duplicate files. Real watcher in a separate git worktree (27 checks): status, dry run, new pair, no-op, forced re-run, reject + fix, retry, half pair, watch mode; the real tree's `git status` hash is identical before and after. Regression: `NOTE_BUNDLES=0` golden snapshot still byte-identical (165 files), `scripts/test_note_bundle.py` 92/92, skill validator up to date, `import webapp_redefined` ok.
- **Not tested here:** the push and the source deletion after the push (`--no-push` was used; `_bundle_delete_blocker` needs a real tracked and pushed bundle); preflight with real keys; an interactive Windows watcher; the linker with `INGEST_LINK=1` (LLM).
- **Behaviour notes:** with the default `INGEST_MODE=both`, `watch` still runs the key preflight at start (legacy notes need keys); set `INGEST_MODE=bundle` to run without keys. A bundle without `meta.legacy` uses its uid as its `rel` (MCQ `source.ref`, pearl `file_name`, linker id `theory:<uid>`). New bundles are created as `shape: html`, template v2.
- **Docs updated:** `docs/CHANGELOG.md`, `docs/FEATURES.md`, `docs/DEPENDENCY_MAP.md`, `docs/ARCHITECTURE.md`, `docs/NOTE_BUNDLE_SPEC.md`, `PROJECT_STATUS.md`, `AGENTS.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt`, `.env.example`
- **Follow-ups:** Phase 7 (console: export-for-edit pair, history, bundle view); cutover (Phase 8) needs its own go-ahead and is where the 352 dangling items are dropped, the real stores get the projection, the Solid_Organ_Trauma widget block is removed, and `NOTE_BUNDLES=1` is set in Vercel after the deploy.
- **Rollback:** `INGEST_MODE=legacy`; revert the commit. Nothing was written to the real stores.

## 2026-12-12 — Note-bundle migration, Phase 5: portal can read note bundles behind `NOTE_BUNDLES` (default 0, off)
- **Type:** feature (read path), flag-gated; with the flag off nothing changes
- **Features:** P-07 (Theory list/reader), P-24 (interactive topics), P-09/P-17 unaffected; X-14 added (see FEATURES). Touches the progress and bookmark GETs and the print route
- **Summary:** New env flag `NOTE_BUNDLES` (default 0; read at call time by `acumen_core.config.note_bundles_enabled()`). With it on, `portal.loaders.load_theory_notes()` returns the file notes plus the bundles found in `NOTE_BUNDLES_DIR`: a bundle replaces the file note with the same `legacy.rel` and hides the notes retired into it; rows have the same keys as file rows (+ `uid`), `md` comes from `plain.to_plain`, `id`/`rel` from `meta.legacy` (or the uid), shape `md`/`md-extensionless` stays `fmt: "md"`. `/api/redefined/note` renders the page at request time (cached per uid and bundle hash, cold p95 about 10 ms) and accepts a retired note's id or rel; progress (`p` max, `r` kept, `last.note`) and bookmarks (`note:<retired id>`) of a retired note are shown on the survivor at read time (nothing is deleted or rewritten in KV); `/export/print?kind=note` resolves bundle notes and retired ids first; the linker's `theory_entities()` includes bundle notes and drops the file notes they replace/retire. `_load_mcq_store` now also hides MCQs with `status: "draft"` (none exist today).
- **Files:** `acumen_core/note_bundle/read.py` (new), `portal/bundles.py` (new), `acumen_core/config.py`, `portal/loaders.py`, `portal/content.py`, `portal/bookmarks.py`, `redefined_ui.py`, `revamped_webapp.py`, `acumen_core/linking.py`, `.env.example`, `scripts/migrate/bundle_golden_diff.py` (new), `scripts/test_note_bundle.py` (+1 test)
- **Dependencies checked:** `load_theory_notes` callers (`redefined_ui` bootstrap and note route, `portal/content.py`, `mcq_generator.py`, `scripts/inventory_items.py`, `scripts/migrate/build_seeds.py`): all read the same row keys, so the flag must stay off on the pipeline PC (set it only in Vercel). The SPA (`portal_static/redefined.js`) is unchanged. `links.json`/related data are keyed by `theory:<rel>`; bundles keep the legacy rel so existing links resolve, retired notes drop out of Related. Unverified: the Vercel runtime (the bundle folder must be included in the deployment and not be in `.vercelignore`; not done in this phase).
- **Verification:** flag off: golden snapshot byte-identical to the Phase 3 baseline (165 files; only the label and the daily pearl-of-day id differ). Flag on, 72 seed bundles: bootstrap notes match on id/rel/title/system/subtopic/fmt/date_added; 67 html pages DOM-identical to the legacy pages (script bodies compared separately); 5 md-shape notes key-identical (their plain `md` text differs); MCQ and pearl payloads byte-identical; related/print identical except the 6 retired notes. Enriched store (22 notes): only flashcard-grid contents of enriched notes differ. Playwright (uvicorn, flag on, enriched store): 8 notes (iframe height, TOC, Mark as read, progress) and 2 notes (bookmark save/unsave on the server, Related, theme toggle, print) with no console or page errors; retired ids resolve in the note, print, progress and bookmark routes. `scripts/test_note_bundle.py` 92/92, `node --check` clean.
- **Known gaps (owner decisions of 2026-12-12 in brackets):** (1) the Solid_Organ_Trauma class-finder widget keeps its markup but its inline script (4 KB) is not carried by the dialect, so it is inert in bundle mode (listed as `KNOWN_SCRIPT_LOSS` in the diff script) [owner: the widget moves to the future static calculators page; at cutover its raw `::: html` block is removed from that bundle, no dialect change]; (2) the 5 md-shape notes were not rendered in a browser here because the sandbox blocks `cdn.jsdelivr.net` (marked) [decision: accepted; their payload keys are identical and the SPA render path is unchanged; check them on the first deployed preview]; (3) `words`/`heads` differ for 4 notes whose old sidecar was shorter than the real page (read time and sort only; `heads` is unused by the SPA); (4) bundle pages carry the tabs script even when a page has no tabs (inert) [decision: leave, avoids a renderer/skill-validator change]. Flag stays off on the pipeline PC (documented in HOW_TO_RUN/DEPENDENCY_MAP).
- **Docs updated:** `docs/CHANGELOG.md`, `docs/FEATURES.md`, `docs/DEPENDENCY_MAP.md`, `docs/ARCHITECTURE.md`, `docs/NOTE_BUNDLE_SPEC.md`, `PROJECT_STATUS.md`, `AGENTS.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt`, `.env.example`
- **Follow-ups:** Phase 6 (projection of bundle items into the stores + ingester bundle mode); cutover (Phase 8) needs its own go-ahead: copy the approved bundles into `note_bundles/`, deploy, then set `NOTE_BUNDLES=1`; re-run the linker (LLM, needs approval) only if Related should include the new content. Gate G2 and G4 still pending the owner.
- **Rollback:** unset `NOTE_BUNDLES` (or set 0); revert the commit. No data was written.

## 2026-12-11 — Note-bundle migration, Phase 4 (pilot): owner decisions applied to the seeds, enrichment tooling, 7 notes enriched (dev output only)
- **Type:** infra / migration tooling and data (writes only to git-ignored `migration_work/`; no portal, ingester or console change; no LLM pipeline run, the edits are made by Claude Code in this session)
- **Features:** none changed. New dev tool `scripts/migrate/enrich.py` and `scripts/migrate/migration_decisions.json`; `build_seeds.py` and `seed_gate.py` extended
- **Summary:** (1) Owner decisions on Phase 3 applied: the 352 dangling items (153 cards, 174 MCQs, 25 pearls) are dropped (`drop_dangling`; deletion from the legacy stores is deferred to cutover); the old note of 6 same-topic pairs is retired: it gets no bundle, its id/rel become `meta.legacy.aliases` of the survivor, and its cards/MCQs/pearls are appended to the survivor as `seed: "carryover"` candidates. The seed set is therefore 72 bundles (the Phase 3 entry's 78 is superseded). (2) `enrich.py` bookkeeping around enrichment: `prepare` (copy seed, auto-pick evidence with an IDF ranker, write `work.md`), `apply` (a patch of `set`/`drop`/`new`, drop reasons limited to duplicate, unsupported-by-note, factual-error, thin), `check` (topic.md frozen, migrate-mode validation with item-quality findings as failures, no seed id lost or invented, every evidence verbatim in its section, concept share), `approve`, `status`, `table`. (3) Pilot: biomarkers-of-sepsis and teg-vs-rotem (dry run), acls-2025-changes, septic-cardiomyopathy-in-sepsis, hyperosmolar-therapy-tbi, aki-care-bundle-icu, pelvic-trauma-er-icu, all `ok`.
- **Rules kept:** `topic.md` frozen; every seed `id` and `key` kept; new items `id: null`; every MCQ and pearl has `section` and verbatim `evidence`; numbers must appear in the topic (`calc: true` only for computed answers); legacy items carrying numbers or claims the frozen note deliberately removed (for example the pelvic note's unsourced WSES figures) are dropped as `unsupported-by-note`, not kept.
- **Deliberate relaxations (owner to confirm):** the concept-share rule (at least 25%) is measured over non-authored deck cards only, because authored `**Q:**/**A:**` pairs are kept as written; page-card text is never edited (it is part of the rendered DOM), so thin page cards are set `deck: false` and replaced by new deck cards.
- **Files:** `scripts/migrate/{enrich.py,migration_decisions.json,build_seeds.py,seed_gate.py}`
- **Dependencies checked:** `enrich.py` imports `acumen_core.note_bundle` read-only and nothing imports it; `build_seeds.py`/`seed_gate.py` consumers are only the dev gates. Production code untouched.
- **Verification:** see the completion report in the session: test suite, `--verify` (Gate G3 on 72 bundles) and `enrich.py check` per note.
- **Docs updated:** `docs/CHANGELOG.md`, `docs/DEPENDENCY_MAP.md`, `docs/NOTE_BUNDLE_SPEC.md`, `PROJECT_STATUS.md`, `AGENTS.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt`
- **Follow-ups:** owner approval of the pilot before the remaining notes; Phase 5 must map progress/bookmarks of retired note ids to the survivor via `meta.legacy.aliases`; Gate G2 still pending.
- **Rollback:** delete `migration_work/enriched` and revert the two scripts (nothing else touched).

## 2026-12-11 — Note-bundle migration, Phase 3: deterministic seed bundles for all 78 notes (dev output only, not the real store)
- **Type:** infra / migration tooling (writes only to git-ignored `migration_work/`; no portal, ingester or console change)
- **Features:** none changed. New dev tools `scripts/migrate/{build_seeds,md_to_hcm,seed_gate}.py`
- **Summary:** Builds one seed bundle per note the portal serves today (67 html via the Phase 1 converter, 11 plain-Markdown legacy notes via the new `md_to_hcm.py`: strips Perplexity export debris, `[^1_N]` footnotes become `[^N]` + a `::: refs` list, ASCII flow charts become raw `<pre>` blocks, nested list items are flattened with a "↳" marker, ragged tables normalised). `items.json` = the note's EXISTING cards, MCQs and Theory pearls verbatim with their ids (inventory join), keys derived from the text, `section` best effort (274 MCQs/pearls carry `"seed": "weak-section"` because the guess was unsure), `evidence` empty (migrate mode), in-page Q/A pairs as `page` cards (merged into a deck card only when front and back are identical, else page-only `deck: false`). `meta.json` keeps the legacy `id`/`rel` (decision Q5), taxonomy, golden `date_added`, portal title. Uids are stable across rebuilds (matched by legacy rel). `seed_gate.py` implements Gate G3 and writes the relink and duplicate-pair reports. Library change: `plain.py` now keeps the text of raw `::: html` blocks (`<pre>` as a fenced block, scripts/styles skipped), because the 8 ASCII flow charts in the AMR note were otherwise missing from search/print text (-30% words).
- **Decisions applied (owner said "defaults" for Q1-Q7):** Q1 publish when all E-checks pass; Q2 `note_bundles/`; Q3 page cards from `items.json`; Q4 3 md-only notes converted, duplicates listed not retired; Q5 legacy ids kept; Q6 raw-ok widget block, calculators to a static page later; Q7 all 8 extension-less notes converted with exact ids, the 3 duplicate pairs listed side by side for the owner's keep-both / retire-old choice.
- **Files:** `scripts/migrate/{build_seeds,md_to_hcm,seed_gate}.py`, `acumen_core/note_bundle/plain.py`, `.claude/skills/hackccm-note-bundle/validate_bundle.py` (regenerated, embeds `plain.py`), `scripts/test_note_bundle.py`
- **Dependencies checked:** `plain.py` has no consumer outside the package and the dev scripts yet (portal/ingester not wired); the skill's embedded copy was rebuilt and its drift tests pass. Golden snapshot after the change is byte-identical to the Phase 0 baseline (165 files).
- **Verification (Gate G3):** 78/78 bundles validate in migrate mode with 0 errors. Tied ids in seeds == inventory exactly: 2,051 cards, 545 MCQs, 1,626 Theory pearls, no loss, no invention, none used twice. 67 html notes: 0 real DOM differences against the golden html (1 whitespace-only), pixel gate **402/402 byte-identical**. `plain.py` words within +-0.88% (mean 0.27%) of the golden sidecar word counts for the 65 html notes with a sidecar; the 2 html notes without a sidecar are not gated (golden = the loader's thin text fallback; the seed text is richer: +26% / +20% words). The 11 md notes, which were re-expressed, differ by -2% to +7% words. Titles (meta), system, subtopic and `date_added` equal the golden values for all 78. `scripts/test_note_bundle.py` 91/91.
- **Not done / needs the owner:** (1) **relink sign-off:** 153 cards, 174 MCQs and 25 pearls do not belong to any note today; the deterministic matcher proposes candidates (cards 0 high / 8 medium / 145 none; MCQs 11 high / 149 medium / 14 none; pearls 0 / 4 / 21) in `migration_work/seeds_report/relink.json`. Nothing is attached or dropped without sign-off. (2) the keep-both / retire-old choice for the same-topic pairs in `migration_work/seeds_report/decisions.md`. (3) the 11 md notes will change look when served from bundles (bundle notes render with the standard template, `fmt` becomes `html`); to be confirmed at Phase 5.
- **Docs updated:** `docs/CHANGELOG.md`, `docs/NOTE_BUNDLE_SPEC.md` (tools), `docs/DEPENDENCY_MAP.md`, `PROJECT_STATUS.md`, `AGENTS.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt`
- **Rollback:** delete `migration_work/seeds*` (nothing else touched).

## 2026-12-11 — Note-bundle migration, Phase 2: chat skill `hackccm-note-bundle` + single-file validator (not wired in)
- **Type:** feature (authoring tooling; no portal/ingester/console behaviour change)
- **Features:** none changed. New: a Claude skill that writes a note as `topic.md` + `items.json`, with a bundled validator that runs the exact repo validator in Claude's sandbox
- **Summary:** `.claude/skills/hackccm-note-bundle/` = `SKILL.md` (workflow for new notes and updates), `dialect.md` (grammar reference, generated from sections 1-6 and 8 of the spec doc), `validate_bundle.py` (generated single file: the five `note_bundle` modules embedded zlib+base64 with a sha256 per module, loaded as a private package; stdlib only; `--init`, `--explain`, `--codes`, `--vocab`, `--hashes`, `--json`) and two worked examples built from real notes (ABGA in ICU: formulas/tabs/algo/`calc` MCQs; Mechanical Circulatory Support: device and trial tables), both validating with 0 errors. `scripts/build_skill_validator.py` regenerates the validator and `dialect.md` (`--check` for drift, `--zip` writes git-ignored `dist/hackccm-note-bundle.zip` for claude.ai upload). Library changes made on the way: MCQ flag `"calc": true` (a computed correct option downgrades `E-NUM` to `W-NUM`; explanation must show the working), `validate.VOCAB_OVERRIDE` hook (the generated file injects the vocabulary), `render.render_page(..., with_template=False)` so the trial render needs no template folder.
- **Files:** `.claude/skills/hackccm-note-bundle/*`, `scripts/build_skill_validator.py`, `acumen_core/note_bundle/{validate,render}.py`, `scripts/test_note_bundle.py`, `docs/NOTE_BUNDLE_SPEC.md`, `.gitignore` (`dist/`)
- **Dependencies checked:** nothing outside the package, tests and scripts imports the changed modules (portal, ingester and console do not use them yet); `E-NUM`/`calc` only loosens a check for chat-authored bundles; golden snapshot after the change is compared with the Phase 0 baseline.
- **Verification:** `scripts/test_note_bundle.py` 89/89, including: the generated validator is byte-current, the generated validator and the repo validator return identical results on 40+ positive and negative cases, `dialect.md` is current, both examples validate clean in both validators. The zip was extracted and both examples validated with `python -I` in an empty venv (stdlib only). Not testable here: uploading the skill to claude.ai and **Gate G2** (the owner authors one new topic in chat; both files must pass the bundled validator in chat and the repo validator locally with identical results). G2 is pending the owner.
- **Docs updated:** `docs/NOTE_BUNDLE_SPEC.md` (`calc`), `docs/CHANGELOG.md`, `docs/DEPENDENCY_MAP.md`, `PROJECT_STATUS.md`, `AGENTS.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt`
- **Follow-ups:** whenever `acumen_core/note_bundle/{spec,parse,render,plain,validate}.py`, `subtopics.json` or `NOTE_BUNDLE_SPEC.md` sections 1-6/8 change, run `python scripts/build_skill_validator.py` and re-upload the zip (the test suite fails until you do). Decisions Q1-Q7 still open before Phase 3.

## 2026-12-11 — Note-bundle migration, Phase 1: core library `acumen_core/note_bundle/` (not wired in)
- **Type:** feature (library only; no runtime behaviour change)
- **Features:** none changed. New, unconsumed: note-bundle parse/render/validate/store (see `docs/NOTE_BUNDLE_SPEC.md`)
- **Summary:** Stdlib-only package that parses a note bundle (`topic.md` + `items.json`), renders the same interactive page from a fixed template (strict, with allow-listed attributes/URLs and no raw HTML for chat-authored bundles), derives plain markdown for search/print/linker, validates with 50+ error codes (evidence quotes, number grounding, MCQ option lengths, key stability, churn, `rev` optimistic concurrency) and stores bundles as one folder per note with atomic swaps. Dev-only converter and gates in `scripts/migrate/`. Nothing in the portal, ingester or console imports it yet.
- **Files:** `acumen_core/note_bundle/{__init__,spec,parse,render,plain,validate,store}.py`, `acumen_core/note_bundle/template/*` (copied verbatim from the proven round trip), `acumen_core/config.py` (+`NOTE_BUNDLES_DIR`), `scripts/test_note_bundle.py`, `scripts/migrate/*`, `docs/NOTE_BUNDLE_SPEC.md`, `.env.example`
- **Dependencies checked:** `acumen_core/config.py` is imported everywhere, but the change is one new constant; golden snapshot after the change is byte-identical to the Phase 0 baseline. Rules mirrored from `flashcard_engine.front_problem/back_problem` and `acumen_core/mcq_quality.py` (parity proven). `acumen_core/html_topic_check._EXTERNAL` reused for raw-block contract checks. No consumer of the package exists outside `scripts/`.
- **Verification:** `scripts/test_note_bundle.py` 83/83 (incl. hostile-input tests) (also in a venv with zero packages installed: stdlib only, I6). Round trip over all 67 interactive topics: 67/67 convert and render, 0 real DOM differences (1 file differs only in whitespace-only nodes), md -> html -> md idempotent, **402/402 screenshot pairs byte-identical** (one flaky pair during a concurrent run was identical when re-rendered alone 4x; the gate now retries mismatches serially and lists retries). Parity: 2,204/2,204 cards and 719/719 MCQs agree with the existing validators. `plain.py` vs existing sidecars: headings 65/65, words within 1.44%. All 67 real topics validate in migrate mode with 0 structural errors. Golden snapshot: 165 files, 0 differences vs baseline. Not tested here: Vercel runtime, Google OAuth, production KV, Windows ingest PC.
- **Docs updated:** `docs/NOTE_BUNDLE_SPEC.md` (new), `docs/CHANGELOG.md`, `docs/DEPENDENCY_MAP.md`, `PROJECT_STATUS.md` (pending item 9), `AGENTS.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt`, `.env.example`
- **Follow-ups / design changes found while building (also recorded in the plan):** (1) cards carry `page`/`deck` flags because the 1,736 in-page Q/A pairs and the 2,021 deck cards overlap but differ (1,353 equal fronts), so the migration can change neither the page nor the decks; (2) tier `authored` added to mirror the engine; (3) taxonomy rule relaxed: only 14 of 78 notes use `subtopics.json`, so system must be known and subtopic only a safe file name (new subtopic = warning); (4) tables gained native `{colspan}`/`{rowspan}` cell suffix and `{short}` rows, leaving 1 raw block (class-finder widget); (5) the engine already rejects 351 of the 2,204 existing cards under its own rules, so migrate mode reports item-quality findings as warnings; (6) two notes share the file name `Transcranial_Doppler_ICU.html` in different folders (R7) so migration slugs must include the folder when names collide.

## 2026-12-11 — Note-bundle migration, Phase 0: golden snapshot + item inventory (no behaviour change)
- **Type:** infra
- **Features:** none changed (read-only tooling around the theory read path, G-01 ingest, console theory)
- **Summary:** Dev-only safety net before the HTML/bundle storage migration. `scripts/golden_snapshot.py` freezes every response the SPA reads (bootstrap, all 78 notes incl. HTML bodies, 719 MCQs, 4,893-pearl pack, related links, print route, 220 store-file hashes) and byte-compares two snapshots; `scripts/inventory_items.py` maps every card/MCQ/Theory pearl to its note. Both refuse to touch production KV (`KV_LOCAL=1` enforced and backend asserted local), call no LLM and write only to git-ignored `migration_work/`. Local tag `pre-note-bundles` marks the baseline commit (not pushed).
- **Files:** `scripts/golden_snapshot.py`, `scripts/inventory_items.py`, `.gitignore` (`migration_work/`)
- **Dependencies checked:** read-only consumers of `portal/loaders.py::load_theory_notes`, `/api/redefined/{bootstrap,note,mcqs,related,pearls/all}`, `/export/print`, `acumen_core/config.PEARLS_JSON`; no producer touched, no data file written.
- **Verification:** two snapshots on the same data: 165 files, 0 differences; negative control (one appended byte) is detected. Inventory totals = 78 notes / 2,204 cards / 719 MCQs / 4,893 pearls; `git status` clean apart from the new scripts (`local_kv.json`, `migration_work/` ignored). Not testable here: Vercel runtime, Google OAuth, production KV.
- **Docs updated:** `docs/CHANGELOG.md`, `AGENTS.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt`
- **Follow-ups:** the portal serves **78** notes, not 68: 65 html+md pairs, 2 html without sidecar (`TEG_vs_ROTEM`, `Transcranial_Doppler_ICU`), 3 md-only, and **8 extension-less legacy files** with truncated names (each has 3 seed MCQs, no cards or pearls). Tied items: 2,051 cards, 545 MCQs, 1,626 Theory pearls; dangling: 153 cards (122 + 31 manual), 174 MCQs (6 are folder-move drift: AMR, ABGA), 25 pearls. Phases 1+ must account for the 8 extension-less notes.

## 2026-12-08 — 60 interactive HTML theory topics added to DROP (watcher input)
- **Type:** data
- **Features:** G-01 (ingest watcher input only; no code change)
- **Summary:** 60 self-contained interactive topics (generated from the `DROP/RAW` notes with the hackccm-theory-html skill; sources checked against PubMed where possible, corrections to the source notes are listed in each page's Corrections section) added at `DROP/*.html`. Merging does not publish them: they go live only after `ingest_watcher.py` runs on the pipeline PC. Two earlier pages (`TEG_vs_ROTEM`, `Transcranial_Doppler_ICU`) are also added under `output_files/`.
- **Files:** `DROP/*.html` (60), `output_files/Theory MDs/Hematology/Viscoelastic Testing/TEG_vs_ROTEM.html`, `output_files/Theory MDs/Neurology/Transcranial Doppler/Transcranial_Doppler_ICU.html`
- **Dependencies checked:** ingest watcher (hash ledgers), flashcards/MCQ/pearls engines (read the generated `.md` sidecar), portal (reads `output_files/`).
- **Verification:** `preflight.py` PASS on all 60 files; 1100 px and 390 px renders without overflow or console errors; `webapp_redefined` imports and `/` returns 200 with `KV_LOCAL=1`; `node --check portal_static/redefined.js`; `flashcard_engine.py --audit` run (read-only). Watcher and LLM pipelines were not run.
- **Docs updated:** this entry only.
- **Follow-ups:** 7 topics (`AKI_Care_Bundle_ICU`, `ASPECTS_PC_ASPECTS_Stroke_CT`, `Antiplatelet_Therapy_After_Stroke`, `CRRT_Anticoagulation`, `Intra_Abdominal_Hypertension_ACS`, `Pelvic_Trauma_ER_ICU`, `Therapeutic_Plasma_Exchange_ICU`) are already ingested on `main` from different versions of the HTML; re-ingesting the changed files changes their hashes and can regenerate cards with new ids (orphaning saved progress). Decide per topic before running the watcher on them.

## 2026-12-08 — Flashcard engine: two-tier cards, thin-card gate, console unified
- **Type:** feature
- **Features:** G-04, C-05
- **Summary:** `flashcard_engine.py` now asks the model for two tiers (recall = full-sentence single fact; concept = why/how/when with Mechanism / Key numbers / Action / Pitfall), sends the WHOLE note in sections (was the first 4 x 8k chars, 30 cards) with a target scaled to note length (15-60). The validator rejects bare fronts ("APP target?"), one-word/fragment answers, a question repeated in the answer, `---` dividers, pasted tables and near-duplicate fronts, and requires >= 25% concept cards. Authored `**Q:**/**A:**` pairs are still stored as written (stable ids) but a deck of one-liners also gets LLM concept cards. Cards carry `data.tier`. New `--dry-run` and `--gemini`; `--audit` also lists thin notes. The console Theory "Generate -> flashcards" job now runs `flashcard_engine.py` instead of `flashcards.py theory` (one generator, one set of rules).
- **Files:** `flashcard_engine.py`, `dashboard/modules/theory.py`, `dashboard/static/js/views/theory.js` (comment), docs
- **Dependencies checked:** `ingest_watcher.py` (calls `--file/--llm/--force`, unchanged), console `theory.py` job runner (`[X]` in log or non-zero exit = failed, preserved), store layout/`data` free-form (no consumer reads `data.tier`), `load_flashcard_decks`, linker deck entities.
- **Verification:** validator unit cases; dry-run with a mocked LLM on a real note (authored pairs kept, concept supplement requested, nothing written); `--help`, `--audit`; `import dashboard.modules.theory`. Real LLM output and the end-to-end console job were NOT run (no key; needs approval).
- **Docs updated:** CHANGELOG, FEATURES, DEPENDENCY_MAP, ARCHITECTURE, AGENTS, FILE_INDEX, CLAUDE.md
- **Follow-ups:** existing thin cards are untouched until regenerated with `--force` (new ids -> orphans saved cards/SM-2 for those cards). Most thin Dec cards were authored in the note sources (html topic flashcard section), so the topic template should ask for fuller answers.

## 2026-12-08 — Trials Phase 5: `archive/` kept out of the Vercel bundle
- **Type:** infra
- **Features:** X-13, P-13
- **Summary:** `.vercelignore` now lists `archive/`, so the raw ESBICM and condensed trial sets (`archive/trials_raw/`, 8.9 MB) are no longer uploaded with the portal. Nothing in the deployed code reads them: only `scripts/unify_trials.py` (itself ignored) uses the raw paths; `acumen_core/config.py` just defines the constants.
- **Files:** `.vercelignore`
- **Dependencies checked:** every reference to `TRIALS_RAW_DIR`, `ESBICM_TRIALS_DIR`, `CONDENSED_TRIALS_DIR` and `archive/` (config and converter only); no other directory named `archive` exists, so the pattern cannot hide anything else.
- **Verification:** with `archive/` moved away: `import webapp_redefined`, bootstrap returns 326 trials, `/api/trial/{active,3mg,waterfall,prevent-2018}` 200, `/api/search` 200; folder restored afterwards. Not tested: an actual Vercel preview deploy (needs this commit pushed; never push `main`).
- **Docs updated:** CHANGELOG, TRIALS_MERGE_PLAN, PROJECT_STATUS (R19), ARCHITECTURE
- **Follow-ups:** confirm on a Vercel preview that Trials and the digest load; rollback is removing the `archive/` line.

## 2026-12-08 — Trials Phase 4: per-record `status`, one visibility rule, `condensed_trials` flag retired
- **Type:** feature
- **Features:** P-13, P-14, X-13, P-04, accounts (console)
- **Summary:** Every unified record now carries `status`, derived in the converter from `provenance.check` (`pubmed` → `verified`, `reviewed` → `reviewed`, `source` → `draft`) and mirrored in the index row. Visibility is one rule (`portal.loaders.unified_trial_visible(row, trials_on, is_admin)`): anyone with the `trials` flag sees `verified` and `reviewed` records (316); `draft` records (10, not matched in PubMed) are admin-only, in the bootstrap and on `/api/trial/{id}` (403 otherwise). The `condensed_trials` flag is removed from `portal/auth.py` (`FEATURE_FLAGS`, defaults) and `dashboard/modules/accounts.py`; the bootstrap no longer reads it (`redefined_ui`). Per-user `condensed_trials` values already stored in KV are now inert (nothing reads them). This makes the 123 condensed-only trials (120 PubMed-checked) visible to every user with `trials`; admins see a "Draft" tag on draft records in the list and reader. `--validate` now checks `status` against `provenance.check` and index sync.
- **Files:** `scripts/unify_trials.py`, `portal/loaders.py`, `portal/content.py`, `portal/auth.py`, `dashboard/modules/accounts.py`, `redefined_ui.py`, `portal_static/redefined.js`, `output_files/trials/` (326 records + index regenerated: only the `status` field added)
- **Dependencies checked:** feature-flag logic in its 3 places (`portal/auth.py`, `redefined_ui._has_feature` [generic, no per-flag code], `dashboard/modules/accounts.py`); P-04 bootstrap `trials` rows and `features` keys; `/api/trial/{slug}`; bookmarks/digest (unchanged, keyed by id)
- **Verification:** `import webapp_redefined`; `node --check`; `--validate` (326 records, 0 errors, 0 warnings); TestClient with admin / `trials`-only / `trials`+stale `condensed_trials:false` / no-flag users: admin 326 (227 verified, 89 reviewed, 10 draft), `trials` users 316 (no drafts; `/api/trial/3mg` 403, `/api/trial/active` 200), no-flag user 0 (all 403); bootstrap `features` has no `condensed_trials`; Playwright as local admin: "Draft" tag on 3MG in the reader, no page errors. Spot-check of the 123 condensed-only records: all have two or more arms, a one-liner, a primary outcome and a verdict; 65 visible primary outcomes (about 8 condensed-only) have no effect text (pre-existing gap). Not tested: production KV, the console accounts page in a browser.
- **Docs updated:** CHANGELOG, FEATURES (P-13/P-14), DEPENDENCY_MAP, AGENTS, PROJECT_STATUS (R19), TRIALS_MERGE_PLAN
- **Follow-ups:** Phase 5 (`.vercelignore` for `archive/`); fill missing primary effect text; the 10 draft records need a manual source check

## 2026-12-08 — Trials Phase 3: legacy trial routes and UI removed
- **Type:** refactor
- **Features:** P-13, P-14, P-04, P-16, X-13
- **Summary:** The unified store (`hackccm.trial/v1`) is now the only trials path. Removed `GET /api/trials`, `/api/trials/stats`, `/api/condensed-trials`, `/api/condensed-trial/{system}/{name}` (404 now) and the legacy ESBICM/condensed fallback in `/api/trial/{slug}` (now unified-only; old ESBICM slugs still resolve through the `esbicm` aliases). Bootstrap no longer sends `trials_schema` or `condensed`; `_trial_rows`/`_condensed_rows` are gone. `portal/loaders.py` lost `load_trial_index`, `load_condensed_trial_index`, `load_condensed_trial`, `find_unified_trial_by_condensed`; `ESBICM_TRIALS_INDEX_FILE` and the `portal.settings` re-exports of the raw paths were dropped (the raw sets are read only by `scripts/unify_trials.py`). In `redefined.js` the legacy views (`legacyTrialsView`, `legacyOpenTrial`, `openCond`, `data-cond` handler, `uTrials()` guards) were deleted; a `condensed:System:Name` bookmark opens the unified record that carries that `cond` ref, else shows "Not available". `/api/search` (R10) and the summary lookups now skip `output_files/trials/` so trial records are no longer returned as summaries.
- **Files:** `portal/content.py`, `portal/loaders.py`, `portal/settings.py`, `acumen_core/config.py`, `redefined_ui.py`, `portal_static/redefined.js`, `revamped_webapp.py` (docstring)
- **Dependencies checked:** P-04 bootstrap (`trials` rows), P-06 digest (`trial` key), P-16 bookmarks (`trial:`/`condensed:` refs), `/api/summary`, `/export/print`, `/api/search` (walk exclusion), `generator.py` `NON_SUMMARY_JSON_DIRS` (unchanged, still harmless)
- **Verification:** `import webapp_redefined`; `node --check portal_static/redefined.js`; `--validate` (326 records, 0 errors); TestClient: removed routes 404, `/api/trial/{waterfall,prevent,3mg,sort,waterfall-2022}` 200 with expected ids, all 209 ESBICM aliases resolve; Playwright (`KV_LOCAL=1`): list 326, search, reader, saved `trial:`/`condensed:` refs, digest trial item, no page errors. Not tested: production KV, Vercel preview.
- **Docs updated:** CHANGELOG, FEATURES (P-13/P-14), DEPENDENCY_MAP, ARCHITECTURE, AGENTS, PROJECT_STATUS (R10, R19), TRIALS_MERGE_PLAN
- **Follow-ups:** Phase 4 (single flag + per-record `status`), Phase 5 (`.vercelignore` for `archive/`)

## 2026-12-08 — Trials Phase 2: canonical unified store, `--validate`, raw sets archived
- **Type:** refactor
- **Features:** X-13, P-13, P-14
- **Summary:** (1) `python scripts/unify_trials.py --validate` schema-checks the committed store (required fields, `verdict.result` enum and label, unique ids, alias collisions, `provenance.check`/PMID, arm pct vs counts, plot value inside its CI, orphan files, index in sync); exits 1 on errors. (2) The raw ESBICM and condensed directories moved from `output_files/` to `archive/trials_raw/` (`git mv`; `TRIALS_RAW_DIR`, `ESBICM_TRIALS_DIR`, `CONDENSED_TRIALS_DIR`, `ESBICM_TRIALS_INDEX_FILE` repointed; the legacy `/api/trial` fallback now resolves index `file_path` against the new root). `output_files/trials/` is canonical and is edited only through `trials_curation/` patches. (3) The validator found two legacy-slug clashes: ESBICM `waterfall` (CLASSIC) and `prevent` (SUP-ICU) were also ids of unrelated unified records, so old bookmarks resolved to the wrong trial. The unrelated records are now `waterfall-2022` and `prevent-2018` (the unified store is not on `main`, so no production bookmark uses the new ids); the sibling `prevent-2019` / `prevent-3` ids were pinned so they do not shift.
- **Files:** `scripts/unify_trials.py`, `acumen_core/config.py`, `portal/content.py`, `archive/trials_raw/` (moved), `trials_curation/00_merge.json`, `10_arms.json`, `31_pubmed_ards.json`, `37_pubmed_gi.json`, `output_files/trials/`
- **Dependencies checked:** `portal/loaders.py` (`load_trial_index`, `load_condensed_trial*`, alias lookup), `portal/settings.py` re-exports, `generator.py` `NON_SUMMARY_JSON_DIRS` (now moot for the two names, left in place), `/api/search` and the summary-file walk over `output_files/` (no longer see the raw trial JSON, which also removes file-name collisions with summaries), Dockerfile/`.vercelignore` (`archive/` still ships; Phase 5 excludes it).
- **Verification:** `--validate` 326 records, 0 errors, 0 warnings; converter rebuild from `archive/` writes 0 files on second run; TestClient: bootstrap (326 rows), `/api/trial/{waterfall,prevent}` resolve to `classic` and `sup-icu`, new ids resolve, `/api/trials`, `/api/trials/stats`, `/api/condensed-trials`, `/api/condensed-trial/*` 200; `node --check` passes. Not tested: the `/api/trial` fallback branch end to end (path resolution checked directly), production KV bookmarks, Vercel bundle size.
- **Docs updated:** AGENTS.md, FILE_INDEX.txt, HOW_TO_RUN.txt, docs/ARCHITECTURE.md, docs/FEATURES.md, docs/DEPENDENCY_MAP.md, docs/TRIALS_MERGE_PLAN.md, PROJECT_STATUS.md (R19).

---

## 2026-12-08 — Trials: PubMed check of the Hematology, Infection and Sedation batches (last areas)
- **Type:** data
- **Features:** P-13, P-14, X-13
- **Summary:** 18 trials checked against PubMed abstracts: 8 hematology/transfusion, 8 infection/antimicrobial and 2 sedation. Corrections: SuDDICU 90-day deaths (1175/4215 vs 1494/5065, OR 0.94); CLIP-II re-labelled harm (noninferiority not established, more bleeding and transfusion); PATCH-Trauma placebo count; COCA 30-day survival P; NONSEDA risk difference added. TRICC had no primary outcome row (30-day mortality 18.7% vs 23.3%, P=0.11, and in-hospital mortality added; DOI added). STOP-IT's DOI pointed to the accompanying editorial and was replaced by the trial DOI.
- **Files:** `trials_curation/41_pubmed_last.json`, `output_files/trials/`
- **Dependencies checked:** converter patch semantics only; no code change.
- **Verification:** converter run, spot check of patched records, second run writes 0 files.
- **Docs updated:** this entry.

---

## 2026-12-08 — Trials: PubMed check of the Renal & Electrolytes batch
- **Type:** data
- **Features:** P-13, P-14, X-13
- **Summary:** 11 renal trials checked against PubMed abstracts. Corrections: AKIKI 2 had the wrong DOI (an AJRCCM record that does not resolve in PubMed; citation replaced by the Lancet 2021 report whose data match), RRT-free-day medians on the wrong arms, the wrong population (KDIGO stage 3), and is re-labelled harm (60-day mortality multivariable HR 1.65, 95% CI 1.09-2.50); RICH 90-day mortality is now a primary outcome and plots the reported adjusted HR; AKIKI mortality shown as Kaplan-Meier estimates (311 early-arm patients).
- **Files:** `trials_curation/40_pubmed_renal.json`, `output_files/trials/`
- **Dependencies checked:** converter patch semantics only; no code change.
- **Verification:** converter run, spot check of patched records, second run writes 0 files.
- **Docs updated:** this entry.

---

## 2026-12-08 — Trials: PubMed check of the Trauma, Hemorrhage & VTE batch; `prefer_reported` plot opt-in
- **Type:** data
- **Features:** P-13, P-14, X-13
- **Summary:** 12 trauma/haemorrhage/VTE trials checked against PubMed abstracts. Corrections: PROCOAG IQRs; ROX TXA primary row showed one-sided confidence limits as a CI (removed, percentages kept because the source denominators were not the analysed population); PAMPer 30-day mortality 23.2% vs 33.0%; HYPOLYTE ventilator-free-day difference added. Converter: an outcome may now carry `prefer_reported: true` (curation patch) so the plotted effect is the reported adjusted/time-to-event ratio instead of the crude computed RR; used on HYPOLYTE, where the crude RR CI crossed 1 but the reported HR (0.51, 0.30-0.83) did not. Default behaviour is unchanged.
- **Files:** `scripts/unify_trials.py`, `trials_curation/39_pubmed_trauma.json`, `output_files/trials/`
- **Dependencies checked:** `finish()` only; plot shape and the index `pip` are unchanged, and a second converter run writes 0 files.
- **Verification:** converter run, spot check of patched records.
- **Docs updated:** this entry.

---

## 2026-12-08 — Trials: PubMed check of the General ICU batch
- **Type:** data
- **Features:** P-13, P-14, X-13
- **Summary:** 11 general-ICU trials checked against PubMed abstracts; numbers matched the source for all of them. EMERGE and AIRWAYS-2 had no DOI and were matched by author search (DOIs added); BOX-Oxygenation `design.n` set to the 789 randomised. FAST has no DOI and was not matched, so it stays at `source`.
- **Files:** `trials_curation/38_pubmed_general.json`, `output_files/trials/`
- **Dependencies checked:** converter patch semantics only; no code change.
- **Verification:** converter run, spot check of patched records, second run writes 0 files.
- **Docs updated:** this entry.

---

## 2026-12-08 — Trials: PubMed check of the GI & Liver batch
- **Type:** data
- **Features:** P-13, P-14, X-13
- **Summary:** 12 GI/liver trials checked against PubMed abstracts. Corrections: SORT event counts for renal impairment, mortality and infection resolution were on the wrong arms (ORs inverted to the albumin arm); CONFIRM HRS-reversal count 78/199; AntibioCor primary row now carries the abstract percentages (event counts not in the abstract); RELIEF adjusted OR added. ELAD has no PubMed abstract and Keays has no DOI, so both stay at `source`.
- **Files:** `trials_curation/37_pubmed_gi.json`, `output_files/trials/`
- **Dependencies checked:** converter patch semantics only; no code change.
- **Verification:** converter run, spot check of patched records, second run writes 0 files.
- **Docs updated:** this entry.

---

## 2026-12-08 — Trials: PubMed check of the Nutrition & Metabolic batch
- **Type:** data
- **Features:** P-13, P-14, X-13
- **Summary:** 17 nutrition/metabolic trials checked against PubMed abstracts. Corrections: PRECISe and OMEGA re-labelled harm, MetaPlus mixed (higher 6-month mortality in the medical subgroup); VITdAL-ICU length-of-stay medians were on the wrong arms; RE-ENERGIZE DOI was truncated and the TARGET Protein DOI had a stray suffix (both fixed); VIOLET and NUTRIREA-1 primary effect sizes added.
- **Files:** `trials_curation/36_pubmed_nutrition.json`, `output_files/trials/`
- **Dependencies checked:** converter patch semantics only; no code change.
- **Verification:** converter run, spot check of patched records, second run writes 0 files.
- **Docs updated:** this entry.

---

## 2026-12-08 — Trials: PubMed check of the Neurocritical Care batch
- **Type:** data
- **Features:** P-13, P-14, X-13
- **Summary:** 15 neurocritical-care trials checked against PubMed abstracts. Corrections: CRASH re-labelled harm (2-week death 21.1% vs 17.9%, RR 1.18, P=0.0001); ISAT absolute-risk-reduction row retyped from RR to an absolute difference (6.9%, CI 2.5-11.3). IST and NASCIS III (bracken-iii) did not resolve in PubMed by DOI and stay at `source`.
- **Files:** `trials_curation/35_pubmed_neuro.json`, `output_files/trials/`
- **Dependencies checked:** converter patch semantics only; no code change.
- **Verification:** converter run, spot check of patched records, second run writes 0 files. Index now 146 pubmed / 89 reviewed / 91 source.
- **Docs updated:** this entry.

---

## 2026-12-08 — Trials: PubMed check of the Cardiovascular & Shock and Cardiac Arrest batches
- **Type:** data
- **Features:** P-13, P-14, X-13
- **Summary:** 15 cardiovascular/shock and 17 cardiac-arrest trials checked against PubMed abstracts. Corrections: Bickell survival counts on the wrong arms, BOX Fever Control arm order and p-value, INCEPTION control denominator, BOX 90-day CI, LINC CI, Hayes re-labelled harm, ARREST (2020) DOI/PMID added. 3MG and CHASTER: the source DOI resolves to an unrelated PubMed record, so it was removed (numbers unverified). DIABOLO not found in PubMed under its DOI.
- **Files:** `trials_curation/33_pubmed_cv.json`, `trials_curation/34_pubmed_ca.json`, `output_files/trials/`
- **Dependencies checked:** converter patch semantics only (arm_labels / arm_detail shorthands, citation, outcomes); no code change.
- **Verification:** converter run, spot check of patched records, second run writes 0 files.
- **Docs updated:** this entry.

---

## 2026-12-08 — Trials: PubMed check of the Airway & Procedures batch; converter minus-sign fix
- **Type:** data | fix
- **Features:** P-13, P-14, X-13
- **Summary:** 19 airway trials checked against PubMed abstracts. Corrections: RSI primary-outcome counts (330/1173 vs 345/1186), PreVent 2 (laryngeal injury, SF-36, cognitive, possible VAP, IVAC counts and CIs), IRIS event counts attached to the wrong arms plus risk difference, DEVICE and BEAM effect sizes. Converter fix: `num()` / `ci_pair()` in `scripts/unify_trials.py` now read an en/em dash before a digit as a minus sign (source text such as "–0.03 to 0.20" had lost its sign, giving wrong CIs on 4 records: PreVent 2, TARGET-protein, ARREST, REALITY). BREATHE tracheostomy and antibiotic-use CIs corrected.
- **Files:** `scripts/unify_trials.py`, `trials_curation/31_pubmed_ards.json`, `trials_curation/32_pubmed_airway.json`, `output_files/trials/`
- **Dependencies checked:** only the converter's numeric parsing changed; a repo-wide audit found no remaining record whose point estimate lies outside its CI.
- **Verification:** converter run, audit script, second run writes 0 files.
- **Docs updated:** this entry.

---

## 2026-12-08 — Trials: PubMed check of the ARDS & Mechanical Ventilation batch
- **Type:** data
- **Features:** P-13, P-14, X-13
- **Summary:** 27 trials checked against PubMed abstracts (`check: pubmed`, PMID stored). Corrections: ACTiVE ventilator-free-day IQRs, PILOT intermediate-arm n and higher-target median, FACTT and ALVEOLI risk-difference sign/CI, OSCAR unverifiable ICU-mortality CI removed, ART and OSCILLATE re-labelled harm (mortality increased), PROMIZING p-value added.
- **Files:** `trials_curation/31_pubmed_ards.json`, `output_files/trials/`
- **Dependencies checked:** same as the sepsis batch (converter patch semantics only; no code change).
- **Verification:** converter run, spot check of patched outcomes, second run writes 0 files.
- **Docs updated:** this entry.

---

## 2026-12-08 — Trials: PubMed check of the sepsis batch; consolidation plan
- **Type:** data | docs
- **Features:** P-13, P-14, X-13
- **Summary:** 31 sepsis trials checked against PubMed abstracts (`check: pubmed`, PMID stored; total now 52 pubmed, 89 reviewed, 185 source). Corrections: ANDROMEDA-SHOCK-2 usual-care wins, CLOVERS percentage, CLASSIC effect shown as the abstract's adjusted absolute difference, LOVIT control denominators (434) and result changed to harm, VICTAS ICU-mortality CI (signs reversed), CITRIS-ALI numbers and n=167 filled in, BICAR-ICU p-value, SSSP-2 / 6S / FEAST result changed to harm. JONES 2017 and BESSON 1995 could not be matched in PubMed and stay at `source`. New `docs/TRIALS_MERGE_PLAN.md` proposes how to retire the ESBICM and condensed stores (awaiting approval).
- **Files:** `trials_curation/30_pubmed_sepsis.json`, `output_files/trials/` (31 records, index, report), `docs/TRIALS_MERGE_PLAN.md`
- **Dependencies checked:** converter patch semantics (`provenance`, `verdict`, `outcomes`, `design`); result-label and plot derivation reran from the new values; no change to routes, flags or UI code.
- **Verification:** converter run (31 files written), spot check of patched outcomes, plot values recomputed, index counts.
- **Docs updated:** this entry; `docs/TRIALS_MERGE_PLAN.md`
- **Follow-ups:** PubMed-check the remaining 185; decisions listed in the plan.

---

## 2026-12-08 — Credits removed from the About dialog
- **Type:** fix | content
- **Features:** P-04 (bootstrap), account menu "About"
- **Summary:** The editor/contributor credits block is removed: `CREDITS_TEXT` deleted from `portal/settings.py`, `credits` dropped from the `/api/redefined/bootstrap` payload, the About dialog shows only the disclaimer, and the menu label is "About" (was "About & credits").
- **Files:** `portal/settings.py`, `redefined_ui.py`, `portal_static/redefined.js`
- **Dependencies checked:** grep shows `CREDITS_TEXT`/`D.credits` used only by `redefined_ui.py` and `redefined.js`; `revamped_webapp` re-export needs no change. `backups/` still holds an old copy (untouched).
- **Verification:** `node --check`, `py_compile`, bootstrap has no `credits` key (see session notes)
- **Docs updated:** this entry; `AGENTS.md` settings row

---

## 2026-12-08 — Trials revamp: unified trial store (hackccm.trial/v1) and new Trials view
- **Type:** feature | data
- **Features:** P-13, P-14, P-04, P-06, P-12 (bookmarks), new X-13 (trial converter)
- **Summary:** The ESBICM set (228 indexed) and the condensed set (242 files) are merged into one store of 326 trials, `output_files/trials/<area>/<id>.json` + `trials_index.json`, in one schema (`hackccm.trial/v1`: citation, 14 ICU areas, design, PICO, two arms, verdict with applies-to / does-not-mean, outcome rows with arm events and a plotted ratio, appraisal, sections, provenance). `scripts/unify_trials.py` builds it deterministically from the two sources plus Claude-authored curation in `trials_curation/` (identity merges, exclusions, duplicates, arm labels, per-trial corrections). No pipeline LLM was called; enrichment was done in-session and numbers for 21 trials were checked against PubMed abstracts (`provenance.check`). The Trials view is now one list (layout A: arms, result tag and a primary-outcome pip on a log scale) and one reader (B visual abstract, C outcome forest plot, G applies-to / does-not-mean, then sections and a source note). The ESBICM/Condensed toggle is gone.
- **Data decisions:** 19 ESBICM entries excluded (not real trials, content not matching the named trial, or off-topic; reasons in `trials_curation/00_merge.json`), 6 folded into another record as legacy aliases, 88 trials matched across both sources (9 by forced merge), 7 rewritten from PubMed abstracts (COVIDICUS, DECIMAL, HYBERNATUS, COIITSS, CORTICUS, Delclaux 2000, SuDDICU 2022) and Halonen 2007 corrected (the source had the result inverted). Condensed files whose content is a different trial are identified by content DOI, not filename.
- **Files:** `scripts/unify_trials.py`, `trials_curation/*.json`, `output_files/trials/`, `acumen_core/config.py` (`UNIFIED_TRIALS_DIR`, `UNIFIED_TRIALS_INDEX_FILE`, `TRIALS_CURATION_DIR`, `ESBICM_TRIALS_DIR`), `portal/loaders.py` (`load_unified_trial_index`, `find_unified_trial`, `find_unified_trial_by_condensed`, `unified_trial_visible`, `load_unified_trial`), `portal/content.py` (`/api/trial/{slug}`), `redefined_ui.py` (`UNIFIED_ROW_KEYS`, bootstrap `trials`/`trials_schema`), `portal_static/redefined.js`, `portal_static/redefined.css`, `generator.py` (`NON_SUMMARY_JSON_DIRS`), `.vercelignore`
- **Contracts:** `/api/trial/{slug}` now returns a `hackccm.trial/v1` record and accepts the unified id or any legacy ESBICM slug/alias (excluded slugs 404); it falls back to the ESBICM file only when `trials_index.json` is absent. Bootstrap `trials` rows are unified rows (`id`, `acronym`, `area`, `result`, `pip`, `esbicm`, `cond`, `src`, …) and `condensed` is `[]`; `trials_schema` tells the client which. `/api/trials`, `/api/trials/stats`, `/api/condensed-trials`, `/api/condensed-trial/...` are unchanged. Flags are combined, not changed: a record is visible when `trials` is on and it has an ESBICM source, or `condensed_trials` is on and it has a condensed source.
- **Compatibility:** bookmarks `trial:<esbicm slug>` resolve to the unified record (e.g. `trial:nutrirea-3` → NUTRIREA-2); `condensed:<System>:<Name>` opens the unified record that holds that ref (fallback: legacy reader). New saves use `trial:<id>`. Digest picks by `id`, so today's trial of the day changes once.
- **Dependencies checked:** DEPENDENCY_MAP P-13/P-14 rows; all `os.walk(OUTPUT_DIR)` callers (generator skip list updated; maintainer only edits top-level `specialty`/`doi`, which unified records do not have; `/api/search` is unused by the SPA); linker has no trial entities; feature-flag logic untouched in its three homes.
- **Verification:** `node --check portal_static/redefined.js`; `py_compile`; converter `--dry-run` and real run (second run writes 0 files); `KV_LOCAL=1` TestClient: bootstrap, `/api/trial/` for unified ids, legacy slugs, aliases, excluded slugs (404), non-admin flag combinations (203/211/326/0 visible; condensed-only record 403 with `trials` only), legacy condensed route, legacy list; Playwright at 1366 light/dark and 390: list, reader (ADRENAL, COVIDICUS, Halonen, PICARD), palette search, digest open, save, legacy `trial:` and `condensed:` bookmarks, legacy fallback list; no page errors. Not tested: production KV, Google OAuth sessions, markdown rendering (marked.js CDN blocked in the sandbox).
- **Docs updated:** this file, FEATURES.md, DEPENDENCY_MAP.md, ARCHITECTURE.md, PROJECT_STATUS.md, AGENTS.md, FILE_INDEX.txt, HOW_TO_RUN.txt
- **Follow-ups:** R12 (trial lineage now has an in-repo converter, but the original ESBICM/condensed producers are still absent); 216 records are `check: source` (numbers as in the source collections, not PubMed-verified); condensed-only trials (123) stay hidden for accounts without `condensed_trials` (default off); consider removing `output_files/esbicm_trials` and `trials_database_condensed` from the deploy once the legacy routes are retired.

## 2026-12-08 — Interface polish pass (unslop, polish mode)
- **Type:** refactor
- **Features:** P-05, P-07, P-08, P-10, P-27 (presentation only)
- **Summary:** Audit found the interface mostly clean (neutral ramp, one teal accent, no emoji, gradients or glows), so only the findings were fixed: (1) the closed reader panel's shadow bled a grey strip along the right edge of every light screen, shadow now only when open; (2) pills and tile meta ("10 decks 130 cards") were all mono, now sans labels with mono figures; (3) specialty dots reused red for Cardiology, Trauma, Hematology and Sepsis, now one distinct hue per specialty (`_DISTINCT_COLORS`); (4) Today had no single bright element, the activity trace now fills the hero row beside the title and shows as many days as fit; (5) on phones the trace box was narrower than the cards, now full width.
- **Files:** `portal_static/redefined.css`, `portal_static/redefined.js` (`traceSpan`), `redefined_ui.py` (`_DISTINCT_COLORS`, bootstrap `colors`), `design-system/hack-ccm/MASTER.md`
- **Dependencies checked:** `color(s)` consumers (tiles, pills, topic map, pearls); legacy `SPEC_COLORS` and the console untouched; no API shape, KV key or id changed; trace behaviour (scroll, day sheet) unchanged.
- **Verification:** screenshots before and after at 1440 (light, dark) and 390; `ecgtest`, `overflow`, `clicktest`, `pearltest`, `sgtest`, `drawertest`, `savedtest`, `digesttest` pass (the `ecgtest` visible-days check was updated from about 7 to at least 7). Contrast of the new dot colours was judged by eye, not measured.
- **Docs updated:** this file, FEATURES.md, DEPENDENCY_MAP.md, AGENTS.md, `design-system/hack-ccm/MASTER.md`
- **Follow-ups:** none

## 2026-12-08 — Scrollable activity trace with per-day history, cold-start skeleton
- **Type:** feature
- **Features:** P-27, P-28 (new); P-05, P-20 (changed)
- **Summary:** (1) Today's monitor now scrolls back through every stored day (7 visible; drag, swipe, arrows, Today chip, arrow keys) and each day opens a sheet of what was done: topics read, cards by deck, MCQs by system (correct of total), pearls by specialty, digest reads. This needs a record of what was done, so the browser sends `history_add` events with the PATCH and the server keeps them in a new KV key `user:{email}:history` (`GET /api/redefined/history?day=`); earlier days keep only the count. The PATCH also takes `activity_date` (client local date) so the day count, streak and history agree with the user's day (the server used to count by UTC day). Admin Users shows the last 14 days of history; resetting activity or zeroing a day clears it. (2) Cold start: shimmer skeleton in the content area and nav until bootstrap returns, a "Waking the server" note after 6 s, and a retry card if bootstrap fails (it used to leave a blank page).
- **Files:** `redefined_ui.py`, `portal_static/redefined.js`, `portal_static/redefined.css`
- **Dependencies checked:** all `bump` call sites (topic read, card rating, card browse, MCQ record, pearl quick-fire incl. Serendipity, digest read); P-21 admin reset/edit; progress GET payload unchanged in size (history is a separate key read per day); streak logic unchanged. If the Vercel function itself is cold, the HTML is delayed and the skeleton cannot show; a static shell would be needed (not done).
- **Verification:** `KV_LOCAL=1` TestClient: PATCH with history events, per-day GET, bad dates/kinds ignored, counts add up, admin reset clears history. Playwright (desktop 1280, mobile 390, dark, reduced motion): delayed and failed bootstrap, strip scroll/drag/arrows/Today chip, keyboard roving focus, day sheet content and topic link, real pearl events appear in today's sheet, no page overflow. Regression: `clicktest`, `digesttest`, `savedtest`, `pearltest`, `overflow`, `drawertest`, `sgtest`, `admintest` (the sandboxed-frame localStorage messages come from the test's init script). **Not tested:** real Vercel cold start, production KV size behaviour.
- **Docs updated:** this file, FEATURES.md, DEPENDENCY_MAP.md, ARCHITECTURE.md, PROJECT_STATUS.md, AGENTS.md
- **Follow-ups:** R18 in `PROJECT_STATUS.md`; optional static shell for true cold-start paint

## 2026-12-07 — Interactive HTML topics, table Expand viewer, Serendipity, specialty-first Cards and Topics
- **Type:** feature
- **Features:** P-24, P-25, P-26 (new); P-07, P-08, P-10 (changed); G-01, G-02, C-05 (html support); X-10, X-11, X-12 (new)
- **Summary:** (1) A topic can be one self-contained `Name.html`: the portal shows it in a sandboxed iframe (no `allow-same-origin`) with an injected bridge (auto height, portal "On this page" rail, anchors, theme sync); a generated `Name.md` sidecar (`html_to_md`, bs4, deterministic) feeds classify/flashcards/pearls/MCQs/linker/search/print; the watcher validates the contract (`html_topic_check`) before placing; the console moves/deletes both files and refuses to edit the generated sidecar; skill `hackccm-html-topic` authors them; IV Fluids is the first topic. (2) Tables with 4+ columns or overflow get an Expand button that opens a full-screen viewer, landscape on phones (orientation lock, else rotated 90 degrees), closed by x, Esc or Back. (3) Pearls: Serendipity button (N = 1-50, per specialty or all, unread/total shown, Reset seen), Recall mode and the quick-fire key-hint line removed, new tagline. Cards get the same Serendipity (browse mode, no SM-2 writes). Seen sets live in `localStorage` per user per device. (4) Cards and Topics now land on specialty tiles; `?v=cards|topics&spec=X` shows that specialty's decks / topics (Topics in List, Outline or Tiles); landing search in Topics stays global.
- **Files:** `acumen_core/html_to_md.py`, `acumen_core/html_topic_check.py`, `scripts/validate_topic_html.py`, `portal/loaders.py`, `redefined_ui.py`, `portal_static/redefined.{js,css}`, `ingest_watcher.py`, `classify_theory.py`, `acumen_core/linking.py`, `dashboard/modules/theory.py`, `.claude/skills/hackccm-html-topic/*`, `output_files/Theory MDs/Multisystem/IV Fluids/IV_Fluids_DrNB_CCM.{html,md}`, `theory_notes_meta.json`
- **Dependencies checked:** P-07 note ids unchanged (html note id = `Name.md`, progress and bookmarks keep working); sidecar consumers G-04/05/06/07 read `.md` only and skip `.html`; C-05 move/delete; Today topic map and topic crumbs use `go('topics',{spec})`; Pending/digest/Today links into cards unaffected; no KV key, API route or progress field added (one extra `html` field on `/api/redefined/note` for html notes and `fmt` in the note index). `bs4` is pipeline-only (`requirements-pipeline.txt`); portal runtime does not import it.
- **Verification:** Playwright at 320/390/768/1440, light and dark: `htmltest`, `tbltest`, `sgtest` (Serendipity rounds with no repeats, reload persistence, two-step reset, mid-round leave marks only passed items, tile landings, spec URL/back/forward/reload, global landing search), plus `clicktest`, `tviews`, `pearltest`, `overflow`, `drawertest`, `digesttest`, `savedtest` passed; watcher and console paths exercised locally. Deployed (`3047d21`, `bc73c98`, both READY). **Not tested:** real iOS/Android orientation lock and fullscreen behaviour (the CSS-rotate fallback is the tested path), live LLM runs of the watcher on an HTML drop.
- **Docs updated:** this file, FEATURES.md, DEPENDENCY_MAP.md, ARCHITECTURE.md, PROJECT_STATUS.md, AGENTS.md, FILE_INDEX.txt, HOW_TO_RUN.txt, `design-system/hack-ccm/MASTER.md`, `.claude/skills/hackccm-html-topic/contract.md`
- **Follow-ups:** R15, R16, R17 in `PROJECT_STATUS.md`

## 2026-12-07 — Watcher progress output, LINKING message, delete published drops
- **Type:** feature
- **Features:** G-01
- **Summary:** `run()` streams each step with a start line, a heartbeat every 30 s (elapsed + last script line) and an OK/X line with duration; the linker prints `LINKING...`. After a push that leaves nothing unpushed, dropped `.md`/`.html` files are deleted from `DROP_FOLDER` once the placed copy is verified identical, tracked and committed (`INGEST_DELETE_SOURCE`, default on).
- **Files:** `ingest_watcher.py`, `acumen_core/config.py`, `.env.example`, `AGENTS.md`, `HOW_TO_RUN.txt`
- **Dependencies checked:** watcher only; pipeline scripts, CLI flags, ledger fields (one new optional `published`) and stored content unchanged
- **Verification:** stubbed subprocess heartbeat/exit-code test; temp git repo (bare origin) delete test: unpushed, edited-placed-copy and failed-step files kept, verified file removed; `status` command runs. Real push, live LLM runs and Windows file locking not tested
- **Docs updated:** this file, AGENTS.md, HOW_TO_RUN.txt, .env.example
- **Follow-ups:** none

## 2026-12-07 — Establish dependency-aware documentation and change-management system
- **Type:** docs
- **Features:** all (inventory only; no application code changed)
- **Summary:** Audited the repo against the code and added `docs/ARCHITECTURE.md`, `docs/FEATURES.md`, `docs/DEPENDENCY_MAP.md`, this changelog, `PROJECT_STATUS.md`, and two skills (`feature-change`, `architecture-audit`). Root `CLAUDE.md` now makes dependency analysis, regression checks and doc updates mandatory.
- **Files:** `CLAUDE.md`, `PROJECT_STATUS.md`, `docs/*`, `.claude/skills/*`
- **Dependencies checked:** n/a (documentation only)
- **Verification:** import graph generated from the AST; routes enumerated by grep; SPA API calls grep-verified; row counts taken from disk.
- **Docs updated:** all of the above. `AGENTS.md`, `FILE_INDEX.txt`, `HOW_TO_RUN.txt` deliberately left untouched; known drift is logged as R12.
- **Follow-ups:** security and drift items R1-R14 in `PROJECT_STATUS.md`; none were fixed in this change.

---

## Earlier history (reconstructed from `git log`, high level)

| Date (commit) | Change |
|---|---|
| 2026-12-04 (`93beb72`) | Pearls: full set cached in browser (IndexedDB, `pearl_ver`); pearl card pill/source text fixes |
| 2026-12 (`314d521`) | Skeuomorphic flashcard index card + deck stack; Today activity-monitor trace |
| 2026-12 (`bf2eb77`, `bfa6df3`) | MCQs: option-length equalisation (±10 chars) in generator and console; rewrote the 201 seeded questions |
| 2026-12 (`3d50d9f` … `fc26cfc`) | Hand-seeded MCQ set (201 questions across theory notes), per-system commits |
| 2026-08-07 | Related-links cross-linker (backup `backups/pre_related_links_2026-08-07`) |
| 2026-07-08 | "Major revamp" snapshot (`backups/20260708_…`) |

For anything older use `git log --follow <path>`.
