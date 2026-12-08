# Trials: merge into one database and retire the old ones

Status: **proposal, awaiting approval** (2026-12-08). Phase 0 is done; nothing below Phase 0 has been changed in code.

## Where we are

| Store | Path | Records | Still used at runtime by |
|---|---|---|---|
| **Unified** (`hackccm.trial/v1`) | `output_files/trials/` (+ `trials_index.json`) | 326 | new Trials view, `/api/trial/{id-or-legacy-slug}`, bootstrap rows, bookmarks, digest, palette |
| ESBICM (legacy) | `archive/trials_raw/esbicm_trials/` (4.1 MB; moved from `output_files/` in Phase 2) | 228 indexed | `scripts/unify_trials.py` input only (routes and fallback removed in Phase 3) |
| Condensed (legacy) | `archive/trials_raw/trials_database_condensed/` (4.9 MB; moved in Phase 2) | 242 files | `scripts/unify_trials.py` input only (routes and fallback removed in Phase 3) |

Verification level of the 326 unified records (`provenance.check`): **227 pubmed**, 89 reviewed, **10 source** (after the Phase 1 step 1 PubMed pass of 2026-12-08; as converted it was 52 / 89 / 185). Since Phase 4 the 123 condensed-only records are visible to everyone with `trials` (120 are PubMed-checked); the 10 `source` records are `draft` and admin-only.

## Target

One store (`output_files/trials/`), one flag (`trials`), one set of routes, and no raw ESBICM or condensed directories in the deployment. Old bookmarks (`trial:<esbicm slug>`, `condensed:<System>:<Name>`) keep working through the `esbicm` / `cond` alias lists in the index.

## Phases

**Phase 1: enrich and verify (no contract change, safe to ship any time)**
1. **Done 2026-12-08:** PubMed-check of every `source` record, area by area (`trials_curation/30_*` to `41_*`); 10 could not be matched or have no abstract (DIABOLO, 3MG, CHASTER, FAST, Jones 2017, Besson 1995, IST, NASCIS III, ELAD, Keays 1991) and stay at `source`. Each batch: DOI to PMID, compare primary outcome and key secondaries with the abstract, correct numbers and result labels, set `check: pubmed` with the PMID. Output: `trials_curation/30_pubmed_<area>.json`, then rerun the converter.
2. Fill gaps in every record: DOI (7 missing), PMID, registration id, arm sizes, outcome values where the source had none (e.g. CITRIS-ALI), `design.n` consistency.
3. Resolve the unmatched: `jones-et-al-2017` (DOI does not resolve in PubMed) and `besson-et-al-1995` (an esmolol-in-sepsis RCT from 1995 could not be found; may be mislabelled, compare with Morelli 2013).
4. Review the 123 condensed-only records before they are shown to everyone (see Phase 4).
5. Add cross-links: trial to guidelines, pearls, theory notes and decks, using the existing linker output.
6. Add `provenance.verified_at` and a PubMed correction/retraction check at each refresh.

**Phase 2: make the unified store canonical (done 2026-12-08)**
1. Add `python scripts/unify_trials.py --validate`: schema check (required fields, result enum, ids unique, aliases do not collide, every plot-able outcome has totals or CI). Run it in the smoke test.
2. Decide how edits are made from now on. Recommended: keep `trials_curation/` patches as the edit log and keep the raw directories only as an archive input; do not hand-edit `output_files/trials/*.json`.
3. Move the raw directories to `archive/trials_raw/` (git history keeps them either way) so the converter can still rebuild from them, and point `ESBICM_TRIALS_DIR` / `CONDENSED_TRIALS_DIR` there.

**Phase 3: remove the legacy runtime paths (done 2026-12-08)**
- Backend: delete `/api/trials`, `/api/trials/stats`, `/api/condensed-trials`, `/api/condensed-trial/*`, `load_trial_index`, `load_condensed_trial_index`, `load_condensed_trial`, the legacy branch of `/api/trial/{slug}`, and the non-unified branch of the bootstrap (`_trial_rows`, `_condensed_rows`, `trials_schema` switch). Keep `find_unified_trial` alias resolution.
- Frontend: delete `legacyTrialsView`, `legacyTrialsAfter`, `legacyTrList`, `legacyOpenTrial`, `legacyTrialBody`, `openCond`, the `data-cond` click handler and the `condensed:` fallback in `openRef`. Keep the `trial:` and `condensed:` bookmark resolution.
- Config and generator: remove the ESBICM/condensed constants that nothing reads; keep `trials` in `NON_SUMMARY_JSON_DIRS`.
- Check `/api/search` (R10): it walks every JSON in `output_files/`; exclude `trials/` or retire the route.

**Phase 4: one flag, one visibility rule (done 2026-12-08, Option 1: verified + reviewed to everyone, draft admin-only)**
- Replace the `src`-based rule (`trials` + ESBICM source, or `condensed_trials` + condensed source) with a record-level `status` (`verified` / `reviewed` / `draft`). Show `verified` and `reviewed` to everyone with `trials`; show `draft` only to admins.
- Retire the `condensed_trials` flag. The flag logic exists in three places (`portal/auth.py`, `redefined_ui._has_feature`, `dashboard/modules/accounts.py`) and must change together; stored per-user values for the old flag become inert.

**Phase 5: shrink the deployment (done 2026-12-08 in code; preview deploy check pending)**
- Add the archived raw directories to `.vercelignore`, drop `esbicm_trials/` and `trials_database_condensed/` from the deploy (about 9 MB), keep `_report.json` and `trials_curation/` out of the bundle as today.

## Gates and rollback

| Phase | Gate before moving on | Rollback |
|---|---|---|
| 1 | converter second run writes 0 files; TestClient bootstrap + `/api/trial/*`; `node --check` | revert the curation file and rerun the converter |
| 2 | `--validate` passes; docs updated | repoint the config constants |
| 3 | no `grep` hits for the removed names; legacy bookmark ids still open; browser pass on desktop and mobile; deploy a preview first | revert the commit (routes and loaders come back as one unit) |
| 4 | flag switch tested for admin, non-admin with `trials` only, and user with neither | restore the flag rule; stored flags were never deleted |
| 5 | preview deploy loads Trials and the digest | remove the `.vercelignore` lines |

Each of Phases 3 and 4 is a significant change under CLAUDE.md (API, feature flags): it needs your approval before it starts, and a push to `main` redeploys production.

## Enrichment backlog (after the merge)

- A small `scripts/smoke_portal.py` covering the trial endpoints, alias resolution and visibility (also closes part of R11).
- Table view and hover details for the forest plot; compare two trials side by side.
- New trials since the source data: PubMed search per area, add a curation entry, rerun.
- A "last verified" date and a visible check badge on every record.

## Open decisions

1. Archive the raw directories in-repo (recommended) or delete them? **Decided: archived in Phase 2.**
2. Show `reviewed` records to everyone, or only `verified`? **Decided: everyone.**
3. Retire `condensed_trials` as soon as Phase 1 step 4 is done, or keep it for a trial period? **Decided: retired in Phase 4.**
