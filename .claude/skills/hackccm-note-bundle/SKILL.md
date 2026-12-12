---
name: hackccm-note-bundle
description: Write one hack.CCM critical-care study note as a note bundle - two files, topic.md (the note) and items.json (flashcards, MCQs, pearls) - that pass the bundled validator and drop straight into the DROP folder. Use when the user asks for a new topic or note for the hack.CCM portal, wants to convert notes/PDF/markdown into one, or wants to update an exported note. Not for the old single-file HTML format (use hackccm-html-topic for that).
---

# hackccm-note-bundle

One note = **two files with the same slug**. The portal renders the page from `topic.md` with a fixed template, so you write content and structure, never HTML, CSS or JavaScript. The cards, MCQs and pearls live in `items.json`, each one tied to the section it came from with a verbatim evidence quote. The ingester assigns ids; you never invent them.

Files in this skill:

| File | Use |
|---|---|
| `validate_bundle.py` | the exact validator the ingester runs. Run it, read its output, fix, run again. Never edit it. |
| `dialect.md` | grammar reference: header lines, frontmatter, sections, directives, tables, item rules, error codes. Read it before writing. |
| `examples/abga-in-icu/` | a calculation-heavy note (formulas, tabs, algorithm rows, `calc` MCQs). Copy its shape. |
| `examples/mechanical-circulatory-support-icu/` | a comparison/trial-heavy note (device table, trial cards, contraindication table). |

## Rules that matter most

1. **Facts only from the source.** Use what the user supplied (notes, PDF, guideline, trial paper) or what you can verify. If a dose, threshold or trial result is missing or uncertain, leave it out or say "verify". The footer names the sources.
2. **Write `topic.md` first, validate, then write `items.json` against the final text.** Evidence quotes must be copied from the final `topic.md`; changing the topic afterwards breaks them.
3. **Both files start with the same identity.** A new note: `uid: -` and `rev: 0` in both files. Run `python validate_bundle.py --init <slug>` to print the two correct first lines.
4. **Never run the two files past each other by hand.** The slug in the `topic.md` header, in `items.json` `_bundle`, and in the file names you deliver must be identical.
5. **Authors write `"id": null`** on every item and never rename a `key` once delivered.
6. **Write the fact, never the paperwork.** The page must never mention "the source note", "the note says", "Correction to the source note", "could not be matched to a source" or "The source states…" (the validator rejects it: `E-META`). If the user's material is wrong or unverifiable, fix the sentence or leave the figure out, and tell the user in your reply, not on the page. A real clinical caveat is a plain `> [!warn]` statement.
7. **One fact per card.** No template-filled mega-cards (`**Why:** … **Action:** … **Key numbers:** … **Pitfall:** …`): a back with three or more `**Label:**` segments is rejected (`E-CARD-MEGA`). Split the content into separate cards and do not restate the same fact in several cards or pearls.
8. **No raw HTML** (`::: html` is rejected in chat). No external images, scripts, iframes or forms. Calculators are out of scope; write the formula with `::: formula`.

## Workflow: a new note

1. **Plan the sections.** 6-12 sections, each `## Title {#id toc="Short label"}`. Typical order: concept/physiology, master comparison table, one card per entity, evidence (trial cards), protocol or algorithm, scenarios, one-liners, `::: refs`, then `::: flashcards from=items` last. The note needs at least 150 words and 3 sections.
2. **Taxonomy.** `system` is one of the known systems (`python validate_bundle.py --vocab`) or `General` / `Cardiothoracic`. `subtopic` is a short folder-safe name (2-80 chars, none of `/ \ : * ? " < > |`); use an existing subtopic from `--vocab` when one fits.
3. **Write `topic.md`.** Header line, frontmatter, sections. Use the directives from `dialect.md`; follow an example for the shape.
4. **Validate the topic early.** Write a stub `items.json` (the `--init` header plus `"cards": [], "mcqs": [], "pearls": []`) and run `python validate_bundle.py topic.md items.json`. At this stage ignore the `E-CARD-COUNT`, `E-CARD-PAGE`, `E-MCQ-COUNT` and `E-PEARL-COUNT` errors; fix everything else (`E-HDR`, `E-FM`, `E-DIRECTIVE`, `E-TABLE`, `E-SECTION-*`, `E-ATTR`, `E-URL`, `E-THIN`, ...).
5. **Write `items.json`.** One item per line inside each array keeps diffs small.
   * **Cards (15-60 with deck on).** `tier: "recall"` for one-fact Q/A (back 30-400 chars); `tier: "concept"` for one reasoning step (back 150-700 chars, at least two sentences). Fronts name their subject and are answerable without the note ("What is the corrected anion gap formula in hypoalbuminemia?", never "What does it adjust?"). Back = the answer first, then the why in a sentence or two; at most one closing `**Pitfall:**` line. Numbers in a back must appear in the topic. About a third of the deck should be concept cards. `"page": true` on the cards that should also appear in the in-page flashcard grid (about 15-25).
   * **MCQs (at least 6, aim for 8-12).** 4-5 options keyed `A`, `B`...; every wrong option within 10 characters of the right one, plausible and of the same kind (all drugs, all thresholds, all next steps); no "all/none of the above". Use a clinical stem (a patient, a number, a decision), not "According to the text…" and not trial-statistic trivia unless the trial changed practice. One best answer; vary the position of the right answer and avoid making it the longest option. The explanation says why the answer is right and why the best distractor is wrong, in plain statements. `evidence` is a verbatim 20-300 character quote from ONE paragraph, list item, callout or table row of the section named in `section`. Calculation questions whose correct option is computed carry `"calc": true` and show the working in the explanation.
   * **Pearls (at least 8).** 15-500 chars, one actionable, self-contained teaching point (a threshold, a pitfall or a decision), with `evidence` and `section`. A pearl is not a card in disguise: if it restates a card, write a different point.
6. **Validate until clean.** `python validate_bundle.py topic.md items.json` must end with `RESULT: OK - ready to drop in the DROP folder`. Warnings (`W-*`) are allowed; read them, but they are not blockers. Do not "fix" an error by weakening the content to dodge the check: if the validator says an evidence quote is not found, copy it again from the topic.
7. **Deliver** both files, named `<slug>.topic.md` and `<slug>.items.json` (the ingester reads the first lines, never the file names, but keep them matching), and tell the user to drop both in the DROP folder. Report counts (cards, MCQs, pearls) and any warnings.

## Workflow: updating an existing note

The user exports the note from the console ("Export for edit") and gives you the pair. **Do not start from scratch and do not change the header line.** The exported header carries the real `uid` and `rev`.

1. Edit `topic.md` in place. Keep section ids stable (items point at them). Never change `slug`, `uid` or `rev`.
2. Edit `items.json` in place. Keep every existing `key` and `id`. Add new items with `"id": null` and a new unique `key`. Remove an item by deleting it (removing more than 30 percent of an item kind is rejected unless the user confirms churn).
3. Re-check every `evidence` quote whose section text you changed.
4. Validate. A stale `rev` (`E-STALE`) is raised by the ingester, not by this validator: it means someone edited the note after the export, so ask the user for a fresh export.

## Reading validator output

* `E-*` lines reject the bundle; `W-*` lines are advice.
* `python validate_bundle.py --explain E-EVIDENCE` explains one code; `--codes` lists them all.
* `--json` gives a machine-readable report.
* The check includes a trial render, so a clean result also means the page renders.

## What the validator cannot judge

It checks structure, safety, rendering, item quality rules and that numbers and quotes trace back to the text. It cannot judge **clinical correctness**. Read the note and the MCQ answers once as a clinician before delivering.
