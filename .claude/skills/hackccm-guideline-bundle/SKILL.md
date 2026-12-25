---
name: hackccm-guideline-bundle
description: Turn one clinical guideline into an interactive hack.CCM Guidelines page (kind guideline) as a note bundle - topic.md and items.json - from the guideline PDF or from its saved summary JSON. Every page gets the same look and navigation from the shared template. Use when a new guideline comes out, when a saved guideline must become an interactive page, or to update an exported guideline. Not for papers or Theory notes (use hackccm-note-bundle).
---

# hackccm-guideline-bundle

One guideline = **two files with the same slug**: `topic.md` (the page) and `items.json` (flashcards, MCQs, pearls). You write content only. The page head, strength bar, contents, search, filters, the Recommendations | Why swipe, the protocol line, the drug cards and the card deck all come from the shared template (`g1`), so every guideline looks and works the same and one template change updates them all. **Never write HTML, CSS or JavaScript.**

| File | Use |
|---|---|
| `validate_bundle.py` | the exact checker the ingester runs (identical in every hack.CCM bundle skill). Never edit it. |
| `guideline_tool.py` | `draft`: saved summary JSON -> first draft. `compare`: proves no recommendation was lost or reworded. |
| `dialect.md` | grammar reference ("Guideline pages" in section 4 and the `E-GL-*` codes are the guideline rules). Generated; do not edit. |
| `examples/aga-cdi-update-2026/` | a finished page. Copy its shape. |

## Rules that matter most

1. **Recommendation statements are copied word for word** from the guideline (or the saved data). Never shorten, merge or "improve" one. Bold may be added to a dose, threshold or drug, nothing else.
2. **Facts only from the source.** Every number, dose and grade on the page is in the PDF or the saved data. If the source does not say it, leave it out. Never fill a gap from memory.
3. **Numbers as printed.** `meta: Rec 13`, `Rec 4.2.1`, `Rec 10A`, `BPA 3`, `GPS 2`, `CQ 5`, `Statement 7`. Use `Item 1..n` only when the guideline prints no numbers, so the page never shows an official-looking number that does not exist.
4. **Grades as printed.** The first tag is `Strong`, `Conditional`, `Weak`, `Moderate`, `Best practice advice`, `Best practice statement` or `Ungraded`; add `, against` when the recommendation is against. No grade in the source = `Ungraded`, never a guess.
5. **Only the guideline's own content.** Results of papers it cites are not recommendations or key points.
6. **No hedging** on the page. The one allowed caveat is "Confirm with local protocol". Anything missing, doubtful or contradictory in the source goes in your reply to the user, not on the page.
7. Item rules (cards, MCQs, pearls, evidence quotes) are those of `hackccm-note-bundle`: evidence copied from the final `topic.md`, one fact per card, `"id": null`, 15-60 cards, at least 6 MCQs and 8 pearls. MCQ options are bare answers without reasons, and a distractor must not be easy to rule out.

## The page shape

```
<!-- hcm-bundle: aga-cdi-update-2026 | uid: - | rev: 0 | dialect: 1 -->
---
title: "Full official title"
h1: "Short name 2026"                       # what the reader sees at the top
subtitle: "AGA · 2026 · 14 recommendations"
system: "Gastroenterology"
subtopic: "Gastrointestinal Infections"
chips: ["AGA", "2026", "Guideline"]         # first chip = who issued it
footer: "Source: ... doi ... · Educational summary, confirm with local protocol."
kind: "guideline"
source_file: "AGA_Clinical_Practice_Update.pdf"   # permanent key, see below
year: 2026
doi: "10.1016/j.cgh.2026.05.007"
search_hint: "fidaxomicin, ileus, FMT"      # 2-3 words readers would search for
---
```

* **`source_file` is the PDF's exact file name** as in the saved guidelines list. It ties the page to its saved row, bookmarks and pearls; it can never change later. For a new guideline use the file name of the PDF the user supplied.
* Sections, in this order: `Bottom line {#bottom}`, one section per topic of recommendations, `Bedside protocol {#protocol}`, `Drugs and doses {#drugs}`, `Strengths and limitations {#strengths}`, `References {#refs}`, `Flashcards {#cards}`. Leave out protocol, drugs or strengths when the source has none.
* **Bottom line section:** `> [!pearl] **Bottom line:** ...[^1]` (two or three sentences a tired registrar can act on, built only from the recommendations); `::: numbers`; `::: kv` with About / Issued by / Year / Recommendations / Method; `### Key points` with a plain list (the template shows the first six).
* **`::: numbers`**: at most four `- value | what it is | Rec 13` lines: the doses, times and targets worth memorising. Tapping a tile opens that recommendation, so the value must be in its wording.
* **A recommendations section** is `::: tabs tN` with `::: tab recs on "Recommendations (n)"` holding one `::: trial` per recommendation, and `::: tab why "Why"` holding the reasons as a plain list (leave the Why tab out when the source gives none).
* Give each section a short `toc="..."` label.

## Workflow: from the PDF (a new guideline)

1. Extract the whole text of the PDF, recommendation tables and supplements included. List every recommendation with its number, wording, strength and certainty **before** writing anything, and count them.
2. If a saved summary JSON also exists, start from `python guideline_tool.py draft ...` and correct it against the PDF. Else write `topic.md` in the shape of the example.
3. `python guideline_tool.py compare <slug>.topic.md <pdf text>.txt`: every statement must be found word for word.
4. `python validate_bundle.py topic.md items.json`; at this stage ignore only the item-count errors. `W-GL-GAP` lists missing numbers: find each one in the PDF or say why it is absent.
5. Write `items.json`, validate until `RESULT: OK`, run `compare` once more.

## Workflow: from the saved JSON only

1. `python guideline_tool.py draft saved.json <slug> "<System>" "<Subtopic>" "<source file.pdf>" <empty folder>`
2. Edit the draft: short `h1`, the bottom line, `::: numbers`, `search_hint`, short `toc` labels, and take out key points that are not this guideline's own. Do not touch the `t:` lines.
3. `python guideline_tool.py compare <slug>.topic.md saved.json` must end `COMPARE: OK`.
4. Write `items.json`, validate until `RESULT: OK`.
5. Tell the user what the saved data could not settle: missing numbers, ungraded recommendations, contradictions. Those need the PDF.

## Workflow: update an existing page

Console -> Bundles -> (Kind = guideline) -> Export for edit. Keep the header line, `source_file`, section ids, item keys and ids. Edit, compare, validate, deliver the pair. For a **new edition** of a guideline make a new slug and a new `source_file`; do not overwrite the old page.

## Deliver

`<slug>.topic.md` + `<slug>.items.json`; the user drops both in `DROP_FOLDER`. The watcher files them in `guideline_bundles/`, adds the cards, MCQs and pearls, and pushes. In your reply give: number of recommendations on the page against the source, the compare and validator results, and every open question about the source.

## What the tools cannot judge

Wording, grades and structure are checked; **clinical correctness is not**. Read the bottom line, key numbers and MCQ answers once as a clinician before delivering.
