---
name: hackccm-practical-bundle
description: Write or edit one hack.CCM Practical-topic page (a viva instrument / table-station page shown under Topics > Practical) as a note bundle - topic.md plus an empty items.json - that passes the bundled validator and drops into the DROP folder. Use when the user wants a new practical topic or instrument, wants to edit, move or rename an existing practical page or tile, or has a DrNB viva table-station file to add. Not for Theory notes (use hackccm-note-bundle).
---

# hackccm-practical-bundle

A Practical page is a normal **note bundle** (same two files, same validator, same console editor as Theory) with three differences: frontmatter `kind: "practical"` and `order: <int>`, **no flashcards/MCQs/pearls** in this phase, and the viva page frame below. The portal shows it as a sub-tile of the tile named by `system`. Read `dialect.md` for the grammar (it is shared with Theory; the "Practical notes" part of section 3 and the `E-KIND` / `E-ORDER` codes are the practical rules). The single practical stylesheet is `template/topic.p1.css` in the repo; you write content, never HTML or CSS.

| File | Use |
|---|---|
| `validate_bundle.py` | the exact validator the ingester runs (identical to the Theory skill's). Never edit it. |
| `dialect.md` | grammar reference. Generated; do not edit. |
| `tiles.md` | tile names, `order` bands, slug conventions, the current page list |
| `examples/crrt-instrument/` | a full instrument page: 7 numbered points, flowchart, tables |
| `examples/mcs-comparison/` | a comparison page: one section, one table |
| `examples/flotrac-elaborated/` | **the depth to aim for**: an instrument page with At a glance, cited points, figure, examiner Q&A and references |

## Depth and evidence standard (approved by the owner on the pilot pages)

Worked example: `examples/flotrac-elaborated/` (the FloTrac page). In the repo, `practical_bundles/w62ac3da/topic.md` (IABP) shows a timing figure and a trial table.

* **Instrument page**, about 1,400-1,800 words before references: `At a glance`, the 7 numbered points (each about 250 words at most), `## Examiner questions {#viva-questions toc="Viva Q&A"}` with 6-8 `::: ask` blocks, `## References {#refs toc="Refs"}` with `::: refs`.
* Per point: mechanism; part -> function; the reason behind each important indication or contraindication; value plus why; problem -> cause -> action table; complications split into insertion / in use / removal with prevention and management; key trials (design, n, result, take-home) and the guideline position.
* 1-2 diagrams where a picture teaches (`::: figure` SVG or `grid flow`).
* **Comparison / part-intro page**, about 500-900 words: why each option wins, a "which one when" flowchart, Q&A, references.
* **Viva Toolkit page**: fact-check and cite only. A sheet must not contradict its instrument page: where the page was corrected or annotated, add the same point beside the sheet line.
* **Evidence**: cite only records you have looked up (PubMed or the guideline itself), with PMID and DOI link. A number, trial result or guideline statement you cannot verify is left out when new, or kept and reported to the owner when it came from the owner's source. Never change the owner's number silently. No record from memory.
* Tables: at most 3 columns with `{: .fit}` wherever possible. No soft hyphens or other invisible characters.
* **Cite only what you read.** Check the abstract or text states the claim, not just that the trial exists. A composite end point is not evidence for each of its parts. A document with no abstract may only name its source.
* A figure or flowchart teaches as much as the text: view it in light and dark, and check no branch or arrow says something unsafe or different from the text.
* In the repo, record what was changed, what the literature disputes, what was read only as an abstract and what stays unverified in `docs/PRACTICAL_REVIEW.md`.
* Editing an existing page: export it, edit the copy (keep header, frontmatter, section ids), validate, ingest through `DROP_FOLDER`; then `python scripts/practical_noloss.py <slug>` (numbers and bold terms only: reread reworded claims yourself).

## Rules that matter most

1. **Facts only from the source** (the user's material or what you can verify). A dose, threshold or setting you are unsure of is left out or marked "verify"; the footer says these are typical adult values to check against the local machine and protocol.
2. **Write the fact, never the paperwork** (`E-META`): no "the source says", no editing notes on the page.
3. **Do not delete or soften a number to pass the validator**; fix the markdown instead.
4. **Leave `items.json` empty**: `"cards": [], "mcqs": [], "pearls": []`. (Study items for Practical are a later phase. If cards are added they would project into the shared Cards deck store, so do not add them unasked.)
5. **No raw HTML, external images, scripts.** Diagrams are `::: figure` SVGs (see `hackccm-note-bundle` -> Figures; palette tokens only, viewBox width 200-1200).
6. **Never change `slug`, `uid` or `rev`** of an existing page. A new page: `uid: -`, `rev: 0` in both files (`python validate_bundle.py --init <slug>` prints the first lines).

## The page shape (what the portal's reader and styles expect)

Frontmatter (after the header line):

```
title: "Intra-aortic balloon pump (IABP)"
h1: "Intra-aortic balloon pump (IABP)"
subtitle: "One-line what-it-is and why it matters"
system: "ECMO & Mechanical Circulatory Support"    # = the tile
subtopic: "Intra-aortic balloon pump (IABP)"
chips: ["A2", "ECMO & Mechanical Circulatory Support"]   # first chip = the frame tag, second = the part
footer: "Settings and ranges are typical adult values; ... For revision only."
kind: "practical"
order: 1402                                       # tile 14, 2nd page (see tiles.md)
```

An instrument page has up to **seven numbered points**, in this order. **Type the number in the title and the toc label** (the renderer adds no number for practical): `## 1 · Working principle {#working-principle toc="1 Working principle"}`:

1. Working principle  2. Components  3. Indications & contraindications  4. Settings & normal values  5. Troubleshooting  6. Complications  7. Limitations & key evidence

Optional extras: `## At a glance {#glance toc="Glance"}` first (`::: grid glance` with three `::: card gl1|gl2|gl3`: key numbers / must-quote / classic trap, each starting with a bold label), and **Examiner traps** as a `> [!warn]` callout. A comparison or part-intro page is simply one section (`## Overview`) with a table or text; it needs at least 50 words.

Practical components (all plain dialect, styled by `p1`):

* `::: grid g2` with `::: card` + `#### Heading` - paired mini-cards (indications | contraindications).
* Flowchart: `::: grid flow` containing `::: card fs` steps (`fs hd` header, `fs q` question, `fs go` outcome, `fs st` stop). A side note inside a step: `[text]{.side}`. A two-way branch: `::: grid fork` with two cards, labels `[YES]{.lab}`. Span specs need the dot: `{.side}`, `{.lab}`, `{sub}`, `{sup}`.
* Tables are GFM tables (`{: noclass}` after a table to drop the default style); a small paragraph is `{: .small}` on the line after it.
* Phone reading: put `{: .fit}` on the line after a table of 2-3 columns so it wraps inside the screen. Keep tables to 3 columns where possible; wider tables scroll sideways.
* Examiner question with a collapsed answer: `::: ask <question>` then the answer blocks, then `:::`.
* Callouts: `> [!pearl]`, `> [!warn]`, `> [!info]`, `> [!mnemo]`.

## Workflow: a new instrument or topic

1. Pick the tile and `order` from `tiles.md` (existing tile: next free position; new tile: next band). Pick the slug `pr-<group>-<name>`.
2. Write `topic.md` (frontmatter + points as above); copy the shape of `examples/crrt-instrument/`.
3. Write `items.json` with the `--init` header and empty arrays.
4. `python validate_bundle.py topic.md items.json` until `RESULT: OK`. An elaborated instrument page should not raise `W-NO-CITES`.
5. Deliver `<slug>.topic.md` + `<slug>.items.json`; the user drops both in `DROP_FOLDER`. The watcher routes `kind: practical` into `practical_bundles/` and pushes.

## Workflow: edit, move or rename

* **Edit a page**: console -> Bundles -> (filter Kind = practical) -> open -> edit `topic.md` -> Preview -> Save, then push. Or "Export for edit", change the pair (keep header, slug, section ids), validate, drop it back.
* **Move a page** to another position or tile: change `order` (and `system` for another tile). **Rename a tile**: change `system:` in every page of that tile.
* **Add a source HTML station file** (DrNB-viva format): `python scripts/migrate/viva_to_hcm.py --src <folder> --ingest` (dev-only; needs bs4; originals are kept in `practical/source/`). Check the parity report (`scripts/migrate/viva_parity.py`) and the rendered pages before pushing.

## What the validator cannot judge

Structure, safety and rendering are checked; **clinical correctness is not**. Read the page once as a clinician before delivering.
