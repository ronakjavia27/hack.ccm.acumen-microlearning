# Note-bundle content quality plan (editorial meta-text + item quality)

Status: **SUPERSEDED by `docs/NOTE_BUNDLE_ARCHIVE_PLAN.md` (the owner chose to archive the old content and author new notes with the skill instead of repairing it); kept for its measurements and rubric.** Original status: PLAN ONLY. Nothing in `note_bundles/` has been changed.** Needs owner approval (data/content regeneration, >3 files).
Written after the Vercel preview review. Sources: three read-only audits, kept outside the repo in
`/tmp/claude-0/s/678175233701/scratchpad/p10/{cleanup,quality,pipeline}/` (REPORT.md / QUALITY_REPORT.md / PIPELINE_REPORT.md; scripts alongside).

## 1. The two problems

**P1. Editorial meta-text on learner pages.** Callouts such as "Correction to the source note: the note states..." , a `## Corrections to the source note` section, "(the note uses 325 mg)", footers saying "user source note", "could not be matched to a source" hedges, and MCQ explanations starting "The source states...".
- It is **not** an enrichment artefact. It comes from the original generated notes (fact-checked against the user's source note) and was migrated as is. The same text is in the legacy files that production serves today while `NOTE_BUNDLES=0`.
- Reach (measured over all 72 bundles): 59 bundles have some meta-text; 31 have a Corrections section; "source note" in 45; "the note says/states..." in 39; "could not be matched/confirmed" in 33; "The source states..." in items of 46 bundles (139 hits); 47 items in 26 bundles sit in the removed `corr` section.

**P2. Poor flashcards, MCQs and pearls** (2,051 deck cards, 545 MCQs, 1,626 pearls). Measured:
- 94% of concept cards (589/624) are template mega-cards (3+ bold labels Why/Action/Pitfall/Key numbers, median back 622 chars); 55/240 "Key numbers" labels contain no digit. The chat skill's own examples have the same shape, so a regenerate with today's skill would recreate it.
- 11.3% of deck cards have backs under 30 chars ("No.", "Daily."); 48% of recall cards are restated inside a concept card; ~21% of pearls near-duplicate an earlier pearl; one fact appears in up to 9 items (pocus-in-trauma, negative eFAST).
- ~12% of MCQs are trial-statistics / document-history trivia; 34% of explanations leak "the source/the note"; decorative vignettes, number-shifted distractors, some items with two defensible answers.
- No item has `evidence` (2,171 MCQ+pearl items); 9 notes are short on MCQs or pearls, 11 are outside 15-60 deck cards; one pearl contradicts its own topic (toxidromes: cyproheptadine "2 mg q6h" vs "every 2 hours").
- Estimate (wide margin, 40/24/40 item read samples): cards ~1,150 keep / ~750 rewrite / 150-200 drop; MCQs ~180 keep / ~205 light edit / ~90 rewrite / ~70 drop; pearls ~1,000 keep / ~160 rewrite / ~450 drop (lenient) or 600-700 keep (strict).
- The earlier **enrichment of 22 notes did not fix quality**: mostly grounding quotes and padded counts (source-leak explanations 37 -> 37, short fronts 153 -> 153, context-free fronts 20 -> 34, correct MCQ option is the longest in 45%; 15/61 rewritten backs echo the front; evidence is only checked as verbatim, not as supporting; its review file was self-attested). So those 22 stay unshipped and are treated as drafts.

## 2. Proposed tracks (in this order)

| Track | What | Touches | Blocks flag flip? |
|---|---|---|---|
| **A** Editorial clean-up | Remove all meta-text from the 59 bundles' topic.md and items; keep real clinical caveats as neutral callouts; preserve what was removed as reviewer notes | `note_bundles/*/topic.md`, `items.json`, `meta.json` (hashes), projection stores | **Yes. Do before production `NOTE_BUNDLES=1`** |
| **B** Item quality | Re-author cards/MCQs/pearls per note to a rubric, evidence-grounded, id-stable; reviewer + owner gates; waves | `items.json`, stores | No (stores already serve today's poor items; improves in waves) |
| **C** Prevent regression | Fix the chat skill's example shape (mega-cards), add quality lints, clear `meta.seed` after a strict pass | `.claude/skills/hackccm-note-bundle/**`, `acumen_core/note_bundle/{validate,spec,ingest}.py` | Before the next new note |

Why A first: topic text is what the learner reads; B depends on a stable topic (items quote it verbatim), so topic edits must precede item regeneration.

### Track A: rules (validated on the pilot)
- R1 never change a clinical claim on our own. Where a callout says the body is wrong, make the body state the corrected fact; where the body already does, delete the callout.
- R2 genuine learner-useful caveats stay, rephrased neutrally without "the note/correction" wording (pilot: severity grading is for intubated ARDS; "21-day course comes from CHANCE, not POINT").
- R3 remove `## Corrections...` sections after folding each correction into the body; re-point items with `section: corr`; drop only pure restatements, logged.
- R4 footers: drop "user source note", keep real references. R5 items: "The source states X" -> "X"; keep ids/keys/answers/order/evidence. R6 no `rev` change by hand (apply via the console/ingest path). R7 minimal diff.
- Removed content is preserved as `editor_notes` (what each correction said + resolution) outside the learner page.

**Pilot result (3 bundles, scratch copies only)**: `g7jjd25t` ARDS, `7a6vjpzw` antiplatelet, `q4v4kyvd` perioperative. All pass migrate-mode validation, error-free, warning sets identical (perioperative +2 W-NUM on distractor numbers that were only in the removed section), zero grep hits for the meta patterns, no id/answer/option change; one card dropped (a digest of the removed corrections), three items re-pointed, two sections removed. Your screenshot callout becomes: "**Severity grading applies to intubated ARDS.** In the published definition the severity grading is given for intubated patients. Check the original paper before using a severity label for a non-intubated patient." (or can be deleted outright; the body already says it).

**Needs a clinician (pilot found)**: cards still carrying figures the removed corrections called unconfirmed (antiplatelet: "THALES HR 0.83", COR grades, "ASA + cilostazol (verify dose: 100mg BID?)"); claims left bare after "the note uses..." was removed (aspirin 325 mg, NIHSS limits); one dose added to the body (cilostazol 100 mg twice daily) taken from the callout; limitation sentences that are not source references ("full text of its antiplatelet tables was not available when this page was prepared").

**Scale**: about 60% of changed sites are mechanical (footers, "The source states", re-pointing), 40% need judgement (each correction callout/section). ~10-20 agent-minutes per bundle, then clinician review ~10-15 min per bundle with a Corrections section (31) and ~5 min for the rest. Tooling: detector, dry-run diff generator, `meta.json` hash/count refresh, anchored grep gate that ignores immutable `key`/`slug` fields.

**Track A procedure**
1. `scripts/improve/meta_clean.py` (new, dev-only, no LLM): detect shapes (regexes in pilot REPORT section 6(i)), mechanically fix footers and "The source states", emit per-bundle work list.
2. One subagent per bundle for the judgement sites, writing proposed topic/items into `improve_work/<slug>/` (git-ignored), never into `note_bundles/`.
3. Gate per bundle: migrate-mode validator ok with no new warnings, anchored grep = 0, footnotes and section ids consistent, no item pointing at a removed section, figures named in removed corrections searched across all items.
4. Review pack for you: per bundle, editor notes + unified diff + warning diff; order: corrections vs new body, bare claims, kept caveats, flagged figures. Start with the 5 highest-traffic bundles on the rendered page.
5. Ship via `dashboard.modules.bundles.update_item` (rev check, projection, history), one commit per bundle, owner-approved push to the preview branch.

### Track B: pipeline (from the pipeline design)
Per note: audit -> **one worker subagent** writes a `patch.json` (ids kept; meaning change = drop + new) -> mechanical gate -> **independent blind reviewer** scores against a rubric -> owner review by exception (static HTML pack) -> ship per note. Key gates:
- Strict validator (item-quality as errors, evidence required) even for `seed` bundles (ingest would otherwise use migrate mode); topic frozen; counts 15-60 cards, MCQs >= max(8, #sections) capped at 20, pearls 8-30; concept share >= 25%.
- Id guard: every base id kept or has a ledger drop reason; deck demotion counts as drop; >15% dropped needs justification, >30% needs your explicit `churn_allow` (the worker can never set it).
- Lints: no source-leak wording, self-contained fronts, no echo backs, MCQ length-tell <= 35%, trial-number stems <= 15% and only practice-changing, near-duplicate limits, evidence support coverage, section coverage.
- Card shape: one fact or reasoning step; answer first, then the why in 1-2 sentences (no 700-char Action/Pitfall mega-cards). MCQ: decision stem, 4 homogeneous options, explanation covers why the best distractor is wrong. Pearl: one actionable sentence with threshold, not a card restatement.
- Acceptance: note score >= 85 and >= +15 over base in the same blind pass, every changed item >= 60, zero clinical-accuracy-3, support >= 95% "full". New MCQs with clinical-accuracy 2 ship as `draft` until you publish.
- Reported MCQs (KV `mcqreport:*`): rules per reason (wrong_answer re-derived from topic, unclear rewritten with same answer, etc.); a corrected answer is drop + new so learner stats are not inherited; pipeline never writes KV; you resolve reports in the console afterward. Production report volume is **unverified** (local KV has none).
- Waves: pilot of 4 (two worst never-enriched: maha-tma-in-pregnancy, trauma-induced-coagulopathy; two known-bad enriched: hyperosmolar-therapy-tbi, acls-2025-changes), then wave 1 of 8 (the hollow notes with 0 cards/pearls, lowest risk), then ~10 per wave, ordered by open reports, traffic and defect index. 22 enriched notes: re-scored and polished, not shipped as they are (their 83 drops would be shown to you).
- Rollback: `git revert` of the per-note commit is the only exact rollback (re-ingesting old items cannot restore dropped ids); progress on new ids is orphaned on revert. Tag `pre-improve-<batch>`.
- Cost (assumed prices, verify): ~7-8M input and ~2.6M output tokens in total, about $60-70 at mid-tier prices, $300-350 at top-tier; ~25 agent-minutes per note, ~6 h wall at 5 parallel. **You are the bottleneck**: ~8-15 min per note, 10-18 h over ~8 sessions.

### Track C
- Rewrite the skill examples (`.claude/skills/hackccm-note-bundle/examples/`) and prompt away from mega-cards; add the lints as `W-*` codes in `spec.CODES` (+ `docs/NOTE_BUNDLE_SPEC.md`, regenerate the chat validator with `scripts/build_skill_validator.py`).
- Clear `meta.seed` (or add `meta.quality: "strict"`) after a bundle passes strict mode so later console/watcher edits cannot reintroduce evidence-less items.

## 3. Sequencing against the main merge

1. Production is unchanged today (`NOTE_BUNDLES` unset there). Merging the cutover to `main` with the flag **off** shows learners nothing new, but the legacy pages they read today already have this meta-text.
2. Recommended: finish **Track A on the preview branch**, you review, **then** merge to main and set production `NOTE_BUNDLES=1`. Track B waves follow on top (items are projected stores: they are live on any build of the branch regardless of the flag).
3. Content waves go to the one branch that has the Preview flag (`ccr-d556b394-aeenxw`); a different branch name builds a preview with the flag off.
4. Legacy copies of the meta-text (`output_files/Theory MDs`, `DROP/*.html`, legacy decks) disappear from learner view when the flag is on and are deleted in Phase 9; they need no cleaning. A re-ingest from `DROP/` could reintroduce text: the watcher must stay on bundle mode (`INGEST_MODE=bundle`, Phase 9.1).

## 4. Risks
- Deleting a correction callout can hide a warning without fixing the items that still carry the unverified figure (search all items per bundle).
- Removing attribution promotes hedged claims to flat statements; each needs clinician confirmation.
- `meta.json` hashes/counts go stale after edits; go through `update_item`, not hand edits.
- Preview writes to the real shared KV (saves on preview hit production KV); owner testing is not isolated.
- `ingest.validation_mode` uses migrate mode for `seed` bundles, so evidence is not enforced on ingest until the marker is cleared.
- `project_check.py` stops at the hyperosmolar E-CHURN refusal; aki-care-bundle and pelvic-trauma also exceed 30% in the enriched drafts. Needs `--allow-churn` and continue-past-refusal.
- Stale figures/typos in items that the validator cannot see (1-digit numbers ignored).
- Over-deletion of legitimate "source" wording ("undetermined source", Sources footers).

## 5. Decisions needed from the owner
1. Approve Track A (pilot -> your review of the 3 diffs -> remaining ~56 bundles)? Delete the severity callout outright or keep the neutral caveat?
2. Resolve the clinician-flag items from the pilot (antiplatelet figures, bare claims, added dose, limitation sentences: remove too?).
3. Track A before merging to main and enabling the flag in production? (recommended)
4. Track B: approve the pilot wave of 4 and the rubric/thresholds? MCQ minimum `max(8, #sections)`? Trial-number cap 15%? Churn lines 15%/30%?
5. 22 enriched notes: treat as drafts to polish (recommended) or discard?
6. May page cards (`page: true`) and authored Q/A pairs be reworded? Should topic additions be proposed in a separate lane (e.g. dropped WSES pelvic-trauma figures)?
7. New MCQs as `draft` until you publish, or only the clinically uncertain ones?
8. Reference hierarchy when topic and current guideline disagree; jurisdiction rule for India-specific notes.
9. Reviewer independence: same model with different prompt, or a different model; 10% human second check.
10. May you run an aggregates-only KV snapshot (open MCQ reports, per-note traffic) before ordering the waves?
11. Duplicate pair `transcranial-doppler-icu` / `transcranial-doppler-transcranial-doppler-icu`: keep both or retire one first?
12. Budget (~$60-350, ~6 h wall, 10-18 owner hours) and a learner-facing changelog notice for dropped/renamed items?

## 6. Not tested / unverified
Production behaviour and report volume; whether any production page still reads legacy files for a given note with the flag on (no: bundle path replaces them, but not browser-tested for every note); audit samples are small (40 cards, 24 MCQs, 40 pearls); cost figures use assumed prices; the pilot validated with the migrate-mode validator only (strict fails before and after on the same pre-existing codes) and was not rendered on the portal.
