# Note bundles — Phase 9 plan: retire the legacy theory path

> **Note (2026-12-12):** superseded in large part by `docs/NOTE_BUNDLE_ARCHIVE_PLAN.md`: the legacy files are archived out of the live paths instead of being deleted after a soak period.

**Status: PLAN ONLY, nothing here is implemented or approved.** Written 2026-12-12 after Phase 8 (data cutover, pushed to the working branch, `NOTE_BUNDLES` on for that branch's Vercel preview only). Phase 9 starts only after the owner has (1) seen the preview, (2) pushed to `main` and switched production to `NOTE_BUNDLES=1`, and (3) a stable period has passed (criteria below). Each step needs its own go-ahead.

## 1. Why Phase 9 exists, and why it must wait

Until Phase 9 the repo keeps **two copies** of every migrated note: `note_bundles/<uid>/` (the truth) and the old file under `output_files/Theory MDs/` (`.md`, plus `.html` for 67 interactive topics). The old copy is what makes `NOTE_BUNDLES=0` an instant rollback. Deleting it removes that safety net, so Phase 9 is a one-way door (recoverable only from git tag `pre-note-bundles` / `pre-cutover`).

**Stable-period criteria (all must hold before step 9.1):**
1. Production has run with `NOTE_BUNDLES=1` for at least 2 weeks.
2. The smoke checklist (5 notes, progress ring, Read state of a previously read note, a saved note bookmark, a migrated deck, MCQ "Read: note", Related, print) was green, on production.
3. No open issue about a missing/changed note, a lost progress entry or a broken bookmark; the console MCQ reports queue shows nothing about migrated notes' wrong ids.
4. At least one new note has gone through the full bundle path (chat skill -> drop -> ingest -> push -> portal) and one existing note was edited in the console and pushed.
5. The owner decides what to do with the 50 not-yet-enriched seeds (they can stay as seeds, see 6).

## 2. What is legacy (verified by grep, 2026-12-12; re-verify before editing)

| Legacy piece | Where | Fate |
|---|---|---|
| 136 note files (68 `.md`, 67 `.html`) + `theory_notes_meta.json` (534 entries) | `output_files/Theory MDs/` (4.2 MB, 17 system folders) | delete the files of every note that has a bundle; keep `BOOKS/` if it exists (none today) |
| `html_to_md.py`, `classify_theory.py` | `acumen_core/html_to_md.py`, repo root | delete (history in the tag) |
| Legacy ingest path (`.md`/`.html` drop -> classify -> place -> flashcards/pearls/MCQs -> push) | `ingest_watcher.py` (`legacy_enabled`, `scan_drop_folder`, legacy steps, ledger keys without `bundle:`), `config.INGEST_MODE` | remove; `INGEST_MODE` env var disappears (bundle only); `.md`/`.html` drops get a clear "use the note-bundle skill" message |
| Per-note engines | `flashcard_engine.py`, `theory_pearls.py` (+ `theory_pearls_ledger.json`, `flashcards_ledger.json`), `mcq_generator.py --source theory` | delete `flashcard_engine.py` and `theory_pearls.py`; keep `mcq_generator.py` for **guidelines** only (remove the theory source); keep `generator.py` (PDF summaries) untouched |
| Console Theory view/module | `dashboard/modules/theory.py`, `js/views/theory.js`, `/api/theory*`, the Generate sheet | remove (Bundles replaces it); remove `refuse_if_owned` plumbing only where it served Theory |
| File loader + flag | `portal/loaders.py::_load_theory_notes_files`, `portal/bundles.merge_notes` flag logic, `config.note_bundles_enabled()`, the `html_rel` branch in `redefined_ui` note route, print-route file walk, `linking._theory_file_entities` | collapse to "bundles only"; **keep `alias_map` / `remap_progress` / `remap_bookmarks` forever** (they are what keeps old ids alive) |
| Skills/validators for the old HTML format | `.claude/skills/hackccm-html-topic/`, `scripts/validate_topic_html.py`, user-level `hackccm-theory-html` plugin | retire (document in the skill list); `hackccm-note-bundle` stays |
| Migration tooling | `scripts/migrate/*`, `migration_work/` (git-ignored) | keep `scripts/migrate/` for one more release as reference, then move to `archive/`; `migration_work/` stays local |
| `inventory_items.py` | `scripts/` | keep as a read-only audit tool, point it at bundles |

**Must not be touched:** the PDF pipeline (`generator.py`, summaries, trials), guideline MCQs, portal progress/bookmark/report KV keys, `meta.legacy` in every bundle (ids and rels live there for good), `dashboard/backup.py` (already includes `note_bundles/`).

## 3. Steps

Each step is its own commit and is reversible by `git revert` until the files are gone, and by the tag after that.

**9.0 Preconditions & snapshot.** Verify the criteria in section 1. Fresh golden snapshots (flag on). Console backup (C-09). Local tag `pre-phase9`. Re-run `architecture-audit` and fix drift first (plan item 7 of CLAUDE.md).

**9.1 Freeze legacy writes (reversible).** Set `INGEST_MODE=bundle` on the pipeline PC (config only, no code). Console Theory edit/delete/generate are already refused for bundled notes; make Theory read-only for every note. Watch for one week: no legacy drop should arrive.

**9.2 Dead-code removal, flag still present.** Remove the legacy ingest path, `flashcard_engine.py`, `theory_pearls.py`, `classify_theory.py`, `html_to_md`, the theory source of `mcq_generator`, the Console Theory view and module. Tests: `ingest_sandbox.py`, `ingest_e2e.py`, `console_check.py` adjusted (they never relied on legacy); `python -c "import webapp_redefined"`; `ingest_watcher.py status/once --dry-run`; `node --check` on console JS; console list endpoints 200.

**9.3 Delete the legacy note files.** `git rm` the 136 files + `theory_notes_meta.json` entries that belong to bundled notes (the 6 retired notes' files go too; their ids stay as aliases). Re-run golden snapshots with the flag on and compare with `p8_flag1`: the `/note`, bootstrap, MCQ, pearl and print payloads must be identical (the file side no longer exists, so flag 0 is no longer a valid comparison). `NOTE_BUNDLES=0` stops being a rollback here.

**9.4 Remove the flag.** Make bundles the only source (`merge_notes` returns bundles; delete `note_bundles_enabled`, `NOTE_BUNDLES` from `.env.example`, Vercel env var removed by the owner after the deploy). Keep the alias/remap code. Regression: bookmarks, progress remap, Related, print, MCQ "Read: note", Solid_Organ_Trauma page, a retired id.

**9.5 Docs and skills sweep.** CHANGELOG, FEATURES (retire IDs, never reuse), DEPENDENCY_MAP (data contracts: "Theory note path", "HTML topic pair" rows become historical), ARCHITECTURE, PROJECT_STATUS, AGENTS, FILE_INDEX, HOW_TO_RUN, CLAUDE.md (conventions mention drop-folder `.md` -> theory; interactive-topic paragraph), `.claude/skills` list. Run `architecture-audit` again.

**9.6 Deploy.** Push to a branch -> preview check -> the owner pushes to `main`, removes `NOTE_BUNDLES` in Vercel, runs the smoke checklist again.

## 4. Gates and rollback

| Gate | Pass when |
|---|---|
| G9a (before 9.2) | stable-period criteria met, snapshot + backup + tag exist |
| G9b (after 9.2) | all dev checks green, `import webapp_redefined`, console endpoints 200, watcher `status`/dry-run clean |
| G9c (after 9.3) | flag-on golden identical to `p8_flag1` (DOM for html notes, key-identical for md notes, MCQ/pearl payloads byte-identical) |
| G9d (after 9.4/9.6) | production smoke checklist green |

Rollback: 9.1 = restore `INGEST_MODE`; 9.2 = `git revert`; 9.3/9.4 = `git revert` (restores the files from history) and, if production is affected, redeploy the previous deployment in Vercel (instant) — Vercel keeps every earlier deployment promotable.

## 5. Risks and open questions

| # | Risk / question | Mitigation or decision needed |
|---|---|---|
| R1 | Deleting files is irreversible without git | tag `pre-note-bundles` and `pre-phase9`; one commit per step |
| R2 | A user still holds progress/bookmarks under a retired id | alias remap stays forever; test with a real account in the smoke checklist |
| R3 | The 50 seed bundles are "migrated" (item-quality findings are warnings); the old pages' text is unchanged | decide whether to enrich the rest before or after Phase 9 (enriched notes ship as ordinary edits either way) |
| R4 | `meta.seed` is never cleared, so migrated notes stay in lenient validation | decision: clear it per note once it passes strict mode (small console action) |
| R5 | Preview and production share the same KV store (the KV vars are set for `production, preview, development`; only `preview/auth` has its own) | a smoke test on the preview writes to production KV under your account; use a test account or accept the writes |
| R6 | Console Generate buttons and per-note engines disappear | confirm you never regenerate flashcards for old notes outside the bundle flow |
| R7 | `inventory_items.py` and `scripts/migrate/*` import legacy loaders | update or archive in 9.2/9.5 |
| Q1 | Delete the 6 retired notes' files too? (recommended: yes, aliases are enough) | owner |
| Q2 | Keep `scripts/migrate/` in the repo after Phase 9? (recommended: move to `archive/`) | owner |
| Q3 | Should `INGEST_MODE` stay as a documented no-op for a release? (recommended: remove it) | owner |

## 6. Size and order of work

9.0 S, 9.1 S, 9.2 M (largest: watcher + console), 9.3 S, 9.4 S, 9.5 S, 9.6 S. Nothing in 9.2-9.6 starts without an explicit go-ahead, and none of it before the production stable period.
