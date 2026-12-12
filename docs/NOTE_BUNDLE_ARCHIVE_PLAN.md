# Archive-and-author plan (replaces the cleanup/regeneration plan and most of Phase 9)

Status: **APPLIED on branch `ccr-d556b394-aeenxw` (commit `df97916`, local tag `pre-archive`); NOT on `main`.** The owner approved the archive with the recommended defaults of section 7 (scope: stream 1 + 1b only; `archived_stuff/` committed in the repo; hold the merge to `main` until there are enough new notes). Deviation from section 6A.4: `scripts/migrate/` stays in place because tests load `md_to_hcm.py` and the core checks (`ingest_sandbox`, `ingest_e2e`, `console_check`, `console_roundtrip`) live there; the seed-only scripts (`cutover.py`, `enrich.py`, `build_seeds.py`, `bundle_golden_diff.py`...) are historical and `cutover.py` refuses to run now (it requires `note_bundles/` to be absent).
Supersedes: `docs/NOTE_BUNDLE_CONTENT_QUALITY_PLAN.md` (bulk cleanup + regeneration) and the legacy-retirement steps of `docs/NOTE_BUNDLE_PHASE9_PLAN.md` (kept for reference).

## 1. Decision

Instead of repairing the 72 migrated notes (editorial "source note" text, poor cards/MCQs/pearls), **archive that content out of every live path** and grow the library with new notes written one by one with the `hackccm-note-bundle` skill. Quality is held by the validator, not by bulk repair.

Why this is cheaper and safer than repair: no per-note clinical review of old text, no id-churn rules, no regeneration cost; the strict validator already rejects the defects for any new note.

## 2. Step 0 (done): the skill and validator now enforce the bar

Changed in this commit (all tested, see CHANGELOG):
- `E-CARD-MEGA`: a card back with 3+ `**Label:**` segments (Why/Action/Key numbers/Pitfall) is rejected. Concept back is now 150-700 chars (was 200-1,200).
- `E-META`: "source note", "the note says/states…", "Correction to the source note", "per the note", "The source states/lists…", "could not be matched to a source" are rejected in the topic and in every learner-visible item text (card front/back, MCQ stem/options/explanation, pearl). Item keys/slugs are not scanned.
- `W-MCQ-LENGTH-TELL`: warns when the correct option is the strictly longest in more than half of the MCQs (6+ MCQs).
- Both are errors for new notes (chat/ingest) and warnings in migrate mode, so the 72 archived-to-be seeds still validate (72/72 ok) until they are moved.
- The skill's own examples were rewritten: they previously contained mega-cards and the same meta-text ("user source note", a "Corrections to the source note" section, "The source states…"), so every note written from them would have inherited the problem. Examples now validate clean with no E-codes; `SKILL.md` has rules 6-7 (write the fact, one fact per card) and MCQ/pearl craft guidance; `dialect.md` regenerated from `NOTE_BUNDLE_SPEC.md`.
- Evidence from the test note in DROP (`fluids-and-inotropes-in-septic-shock`, written before these rules): it ingests end to end, but 10 of its 38 cards are mega-cards, so under the new validator it is rejected with `E-CARD-MEGA` until re-authored with the updated skill. That is the intended behaviour. **Re-upload the skill zip to claude.ai (`python scripts/build_skill_validator.py --zip`, then Settings > Skills) before authoring.**

## 3. Scope: what is archived and what stays

Verified read-only: the portal serves four content streams, only the first is replaced.

| Stream | Where | Count | Plan |
|---|---|---|---|
| 1. Notes + their cards, MCQs, pearls | `note_bundles/` (72), `output_files/Theory MDs/`, `output_files/flashcards/` + `flashcards_index.json`, `output_files/mcqs/`, bundle-owned entries of `pearls.json` (1,626) | 72 notes, 2,051 cards, 545 MCQs, 1,626 pearls | **Archive** |
| 1b. Legacy pipeline sources and ledgers | `DROP/*.html` (61), `flashcards_ledger.json`, `mcq_ledger.json`, `theory_pearls_ledger.json`, `links_ledger.json`, `related_links.json`, `theory_notes_meta.json` (if present) | | **Archive** (ledgers would otherwise point at missing files) |
| 2. Guideline / paper summaries and their pearls | `output_files/<System>/<Type>/*.json`, `sent_summaries.json`, 3,242 non-bundle pearls in `pearls.json` (Review/Guideline/Other types) | 284 articles | **Keep** (separate PDF pipeline; Guidelines and Papers tabs) |
| 3. Trials database | `output_files/trials/` | 326 | **Keep** |
| 4. Calculators | static widgets | | **Keep** (future static calculators page) |

`pearls.json` is mixed: archive only the 1,626 bundle-owned pearls (`bundle_uid` set), keep the 3,242 others in place. The system folders under `output_files/` (Cardiology, Pulmonology…) hold stream-2 guideline summaries as well as stream-1 theory notes under `Theory MDs/`, so move `Theory MDs/`, `flashcards/`, `mcqs/` and not the system folders. **Owner to confirm this split (section 7, Q1).**

## 4. What I tested (isolated copy, nothing moved in the real tree)

I moved every stream-1 path (plus, for a harsher test, all pearls and the system folders) into `archived_stuff/` in a throwaway git worktree and ran:
- Portal `webapp_redefined` with `NOTE_BUNDLES=0` and `1`: bootstrap 200 with `notes 0, decks 0, mcqs 0`, `articles 284`, `trials 326`; progress, me, pearls, mcqs endpoints 200; page `/` 200.
- Browser (Playwright, 430 px): navigated Today/Topics/Flashcards/MCQs/Pearls/Guidelines/Saved/Papers/Trials: no page errors; the only console errors were the blocked CDN (sandbox network, unrelated).
- Console `dashboard_app`: module lists (`summaries 284`, `pearls`, `theory`, `flashcards`, `bundles` all 200 and empty where moved).
- Watcher `ingest_watcher.py status` in bundle mode: "bundles in store: 0", no crash.
- Authoring path on an empty store: `scripts/migrate/ingest_e2e.py` (27/27 once it starts from an empty `note_bundles/`, which I fixed: it had silently broken at the Phase 8 cutover because the repo now ships 72 bundles).

Not tested: production (Vercel build, KV, Google login); what a learner sees on the empty Topics/Flashcards/MCQs pages (counts show 0; no browser screenshot review of the empty-state copy); the Related/links feature on an empty library (the `related` endpoint needs parameters and returned 422 in my probe); Today's digest and spaced-repetition behaviour when every card id disappears; the print route.

## 5. Consequences you need to accept

1. **Learner state.** Progress, bookmarks and MCQ reports are keyed by item/note id. After the move those ids no longer exist. Nothing is deleted from KV, but learners see their history vanish (streaks and counts may reset). If the archive is ever restored the old ids work again (retired-id aliases still resolve).
2. **Production only changes when `main` changes.** Do the move on the working branch, inspect the preview, merge only when the new library is worth showing. Merging earlier would put an empty or near-empty Topics/Flashcards/MCQs in front of learners.
3. **The portal stays up** on an empty library (tested above), so the order below is a choice, not a requirement.
4. **Rollback** = `git revert` of the archive commit; local tags `pre-note-bundles` and `pre-cutover` already exist. The archive is committed (history is also kept), not just a tag.
5. **Repo size**: `archived_stuff/` adds ~30 MB of tracked files at the root; it must be in `.vercelignore` so the deploy stays small.

## 6. Plan

**A. Archive (one reviewable commit, after your approval of the move list)**
1. `git mv` the stream-1 and 1b paths into `archived_stuff/` keeping their relative paths (`archived_stuff/note_bundles`, `archived_stuff/output_files/{Theory MDs,flashcards,mcqs,flashcards_index.json}`, `archived_stuff/DROP`, `archived_stuff/*_ledger.json`, `archived_stuff/pearls_bundle_owned.json`), and rewrite `pearls.json` without the bundle-owned entries. A script (`scripts/archive_content.py`, dry run by default, clean-tree and tag preconditions like `cutover.py`) performs and reports exactly this; it also refuses to run twice.
2. Add `archived_stuff/` to `.vercelignore`; make sure no pipeline scans it (`DROP_FOLDER` is outside the repo for the watcher; verify `generator.py`, `linker`, `classify_theory.py`, `maintainer.py` do not glob the repo root).
3. Recreate empty `note_bundles/` (with a `.gitkeep`) so the store path exists; keep `NOTE_BUNDLES` default and set production `NOTE_BUNDLES=1` only when ready (with zero bundles the flag changes nothing; with new bundles it is required for pages to render from them).
4. Dev scripts that assume the 72 seeds (`scripts/migrate/*`, `console_check`, `bundle_golden_diff`, `cutover`, `project_check`, golden snapshots) move to `archived_stuff/scripts_migrate/` or are marked historical. The core tests (`scripts/test_note_bundle.py`, `ingest_sandbox.py`, `ingest_e2e.py`, `console_check.py`, `console_roundtrip.py`) must keep passing on the empty library (they use the skill's examples, not the seeds).
5. Docs in the same commit: CHANGELOG, FEATURES, DEPENDENCY_MAP, ARCHITECTURE, PROJECT_STATUS (counts), AGENTS, FILE_INDEX, HOW_TO_RUN; Phase 9 plan marked superseded (the legacy-retirement it describes is subsumed: the legacy files are no longer in the repo).
6. Re-run the section 4 checks on the real tree, then show you the preview before anything touches `main`.

**B. Daily authoring loop (per note)**
1. In Claude chat with the updated skill: give a source, get `<slug>.topic.md` + `<slug>.items.json`; the skill runs the validator.
2. Drop both in the Drive DROP folder; the watcher (bundle mode) validates, writes the bundle, projects cards/MCQs/pearls into the stores, and pushes (or `--no-push` and review).
3. Your 2-minute read as a clinician (the validator cannot judge correctness): the answer key of each MCQ and any dose/threshold. Edit in the console Bundles view if needed (rev-checked, history kept).
4. Weekly: deploy to preview, skim the new notes on the rendered page, merge to `main`.

**C. Keep the bar from drifting**
- The validator is the gate (E-CARD-MEGA, E-META, evidence, counts). No `seed` bundles remain, so every note is validated strictly on later edits.
- Optional later: a console warning count per note, and promoting more lints (card front self-containment, near-duplicate pearls/cards, trial-trivia MCQs) to `W-` codes. These were measured in the audit but are not implemented yet.

## 7. Questions for the owner

1. Scope: archive stream 1 and 1b only, keeping guideline/paper summaries, their 3,242 pearls, trials and calculators (recommended)? Or also archive guideline/paper content?
2. Learner state: accept that existing progress/bookmarks stop resolving (recommended: yes, nothing is deleted from KV), or hold the merge until you have enough new notes to make that acceptable (recommended: hold the merge until ~10 notes)?
3. Archive location: `archived_stuff/` committed in this repo (recommended) or a separate repo/zip kept out of the deploy?
4. Dev migration scripts and the 22 enriched work dirs: move the scripts to the archive too (recommended); `migration_work/` is git-ignored and stays on this machine only.
5. The DROP test note (`fluids-and-inotropes-in-septic-shock`): re-author it with the updated skill as your first new note (it is a good test of the new rules)?
6. Do you want the archive moved to the branch preview first so you can look at the empty portal before deciding the merge?
