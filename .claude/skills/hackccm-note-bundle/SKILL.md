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
| `examples/abga-in-icu/` | a calculation-heavy note (formulas, tabs, algorithm rows, `calc` MCQs) with one `::: figure` (a four-step flow). Copy its shape. |
| `examples/mechanical-circulatory-support-icu/` | a comparison/trial-heavy note (device table, trial cards, contraindication table). |

For a **Practical** page (instrument / viva table station, `kind: practical`, no study items) use the `hackccm-practical-bundle` skill instead.

## Rules that matter most

1. **Facts only from the source.** Use what the user supplied (notes, PDF, guideline, trial paper) or what you can verify. If a dose, threshold or trial result is missing or uncertain, leave it out or say "verify". The footer names the sources.
2. **Write `topic.md` first, validate, then write `items.json` against the final text.** Evidence quotes must be copied from the final `topic.md`; changing the topic afterwards breaks them.
3. **Both files start with the same identity.** A new note: `uid: -` and `rev: 0` in both files. Run `python validate_bundle.py --init <slug>` to print the two correct first lines.
4. **Never run the two files past each other by hand.** The slug in the `topic.md` header, in `items.json` `_bundle`, and in the file names you deliver must be identical.
5. **Authors write `"id": null`** on every item and never rename a `key` once delivered.
6. **Write the fact, never the paperwork.** The page must never mention "the source note", "the note says", "Correction to the source note", "could not be matched to a source" or "The source states…" (the validator rejects it: `E-META`). If the user's material is wrong or unverifiable, fix the sentence or leave the figure out, and tell the user in your reply, not on the page. A real clinical caveat is a plain `> [!warn]` statement.
7. **One fact per card.** No template-filled mega-cards (`**Why:** … **Action:** … **Key numbers:** … **Pitfall:** …`): a back with three or more `**Label:**` segments is rejected (`E-CARD-MEGA`). Split the content into separate cards and do not restate the same fact in several cards or pearls.
8. **No raw HTML** (`::: html` is rejected in chat). No external images, scripts, iframes or forms. Calculators and interactive widgets are out of scope (the portal has its own Calculators overlay); write the formula with `::: formula`. A diagram goes in a `::: figure` block (see "Figures" below), never as HTML.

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

## Figures (diagrams)

Use a figure when a picture teaches faster than a paragraph: a mechanism or pathway, a decision flowchart, a time-course. One idea per figure; at most 8 per note; never decorative. Put it in the section it illustrates, after the text it supports, as:

```
::: figure dka-flow alt="Flowchart: DKA management from fluids to transition to SC insulin"
Figure 2. DKA management sequence.[^3]
<svg viewBox="0 0 420 606"> ... </svg>
:::
```

Rules (the validator enforces them: `E-FIG`, `E-FIG-COLOUR`, `E-FIG-ALT`, `E-FIG-SIZE`; `W-FIG-SMALLTEXT`, `W-FIG-CAPTION`):

* **Canvas.** `viewBox="0 0 420 H"` (width about 420; H up to about 3 times the width, flowcharts 400-650). No `width`/`height`, no `font-family`, no `xmlns` needed. The portal scales it to the page and offers a full-screen button on phones, so design for a 390 px wide phone.
* **Text.** `font-size` 11-13 (never below 10), `font-weight` 400 or 700, `text-anchor="middle"` centred in its box, at most about 30 characters per line and 12 words per label; break longer labels over several `<text>` lines (about 16 units apart). Every label is a fact from the note, not new content: numbers you draw must be numbers that are in the topic text.
* **Colours: palette only.** Write `fill`/`stroke` as `var(--token)`. Tokens: `ink muted line bg card teal teal-l blue blue-l purple purple-l orange orange-l green green-l red red-l amber amber-l grey-l`. Convention: boxes `fill="var(--blue-l)" stroke="var(--blue)"` (neutral step), `teal` (check/decision), `green` (target/safe), `orange` (caution), `red` (danger/stop), `purple` (drug/insulin), text `var(--ink)` or the box's accent, connectors `var(--muted)`. Light fills (`-l`) with the same hue's solid stroke and text work in light and dark mode. Never a literal colour such as `#ff0000` or `red`.
* **Elements.** `svg g defs marker path rect circle ellipse line polyline polygon text tspan title desc` only. No `script`, `style`, `image`, `foreignObject`, `use`, `a`, `href`, animation, gradients, filters or `on*` attributes. Arrowheads: one `<marker>` in `<defs>` and `marker-end="url(#id)"` on the path (ids are namespaced per figure automatically).
* **Size.** Under 40 KB and 4000 elements; use short path data, round coordinates to whole numbers.
* **Caption and alt.** The line before `<svg` is the caption (inline markdown, `[^N]` citations allowed, starts "Figure N."). `alt="..."` (3-200 characters, no quotes or braces) says what the figure shows, for screen readers. The figure's text is not topic text: items may quote the caption but not the drawing, so keep every fact a card or MCQ needs in the section prose too.
* **Pasting an existing SVG.** Paste the `<svg>` into the block and fix what the validator names, usually a colour outside the palette (a hex equal to a palette colour is converted for you; `font-family`, `class` and `xmlns` are dropped) or a forbidden element. In the repo, `python scripts/figure_import.py file.html` does this conversion and writes the blocks.

## Reading validator output

* `E-*` lines reject the bundle; `W-*` lines are advice.
* `python validate_bundle.py --explain E-EVIDENCE` explains one code; `--codes` lists them all.
* `--json` gives a machine-readable report.
* The check includes a trial render, so a clean result also means the page renders.

## What the validator cannot judge

It checks structure, safety, rendering, item quality rules and that numbers and quotes trace back to the text. It cannot judge **clinical correctness**. Read the note and the MCQ answers once as a clinician before delivering.
