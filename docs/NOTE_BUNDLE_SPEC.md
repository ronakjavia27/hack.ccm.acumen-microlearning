# Note bundle spec — dialect 1

**Status: Phase 8 data cutover committed locally, not deployed (72 bundles in `note_bundles/`); Phase 7 (console Bundles view; ingester bundle mode and projection; portal read path behind `NOTE_BUNDLES`, default off).** `acumen_core/note_bundle/` is tested; the portal reads bundles only when `NOTE_BUNDLES=1` (`read.py`, `portal/bundles.py`); the ingester (`INGEST_MODE`, `acumen_core/note_bundle/{ingest,project}.py`) writes bundles and projects their items; the console edits bundles through the same ingest core (`dashboard/modules/bundles.py`), and nothing in production sets the flag. Migration phases: see the "Note-bundle migration" entries in `docs/CHANGELOG.md`.

A **note bundle** is one note stored as two authored files plus two generated ones:

```
note_bundles/<uid>/
  topic.md        the note, in HCM-Markdown (authored)
  items.json      cards[], mcqs[], pearls[] (authored; ids filled in by the ingester)
  meta.json       uid, slug, rev, title, taxonomy, legacy ids, hashes, counts, timestamps (generated)
  history.jsonl   one line per accepted change (generated, append-only)
```

Why: the interactive HTML pages were static (a change meant regenerating the page), each page also needed a generated `.md` sidecar (double storage), and editing a page orphaned its cards/MCQs/pearls. A bundle keeps **one source of truth** (`topic.md`), renders the same page from a fixed template at request time, and keeps items next to the text they came from with verbatim evidence quotes.

Everything under `acumen_core/note_bundle/` is **stdlib only** (the Vercel portal installs only fastapi, requests, python-dotenv, openpyxl). Dev-only converters that need `beautifulsoup4` live in `scripts/migrate/` and are never imported by production code.

## 1. Identity

| Field | Rule |
|---|---|
| `uid` | 8 characters from `abcdefghjkmnpqrstvwxyz23456789`, chosen by `secrets.choice`, collision-checked; never derived from content or path. Immutable. |
| `slug` | `^[a-z0-9][a-z0-9-]{2,63}$`, unique across bundles, the human handle used in the files' first line. Cannot change on update. |
| `rev` | integer, starts at 0, +1 on every accepted change. Used for optimistic concurrency. |
| `legacy` | for migrated notes `{id, rel}`: the portal keeps serving the old `id`/`rel`, so progress, bookmarks and MCQ links keep working. New notes: `id = rel = uid`. |
| item `key` | author-assigned slug, unique per kind inside a bundle, **stable across edits**. |
| item `id` | owned by the ingester (cards/MCQs: uuid; pearls: next integer string). Authors write `null`; existing ids are preserved verbatim. |

## 2. First-line headers

`topic.md`, line 1: `<!-- hcm-bundle: <slug> | uid: <uid or -> | rev: <n> | dialect: 1 -->`

`items.json`: the first four keys are, in order, `"_bundle": "<slug>", "uid": null|"<uid>", "rev": <n>, "dialect": 1`.

A new note has `uid: -` (`null` in JSON) and `rev: 0`. An update copies `uid` and `rev` from the console's "Export for edit". The two files must agree on all four values (`E-HDR`). The ingester trusts headers, never file names. If `rev` is not the stored `rev` the bundle is rejected (`E-STALE`): someone edited the note since the export.

## 3. `topic.md`

After the header line, a frontmatter block: a `---` line, one `key: <JSON value>` per line, a `---` line.

| Key | JSON type | Required | Notes |
|---|---|---|---|
| `title` | string | yes | `<title>` |
| `h1` | string | yes | page heading (inline markdown allowed) |
| `subtitle` | string | yes | hero paragraph |
| `system`, `subtopic` | string | yes | taxonomy, see section 6 |
| `chips` | list of strings | yes | hero chips |
| `footer` | string | yes | |
| `template` | `"v1"`, `"v2"` or `"p1"` | no (default `v2`; `p1` for practical) | stylesheet generation; the 6 older notes use `v1`; `p1` = `v2` base plus the practical addendum `topic.p1.css` |
| `kind` | `"practical"` | no (absent = theory) | a Practical-area note (instrument / station page); see "Practical notes" below |
| `order` | integer 0-999999 | practical only | sort key inside the Practical area: tile x 100 + position (`1402` = tile 14, 2nd page); `E-ORDER` if missing, or present on a theory note |
| `date_added` | string `YYYY-MM-DD` | no | set by the ingester |

The body is a list of sections, each `## Title {#section-id toc="Short label"}` (add the flag `notoc` to hide it from the contents bar). Section ids: `^[a-z][a-z0-9-]{0,47}$`, unique. Nothing may precede the first section.

### Blocks inside a section

| Syntax | Result |
|---|---|
| paragraph lines | `<p>`; a new block start ends it |
| `- item` / `1. item` | `<ul>` / `<ol>` |
| `### Heading`, `#### Heading` | `<h3>`, `<h4>` |
| `> [!pearl]`, `> [!warn]`, `> [!info]`, `> [!mnemo]` followed by text (and `> ` lines) | callout; continuation lines are rendered as blocks |
| GFM table | see below |
| `{: .class #id key="v" flag}` on the line right after a block | attributes for that block |
| `::: name args` ... `:::` | directive (nestable), table below |

Inline: `**bold**`, `*italic*`, `` `code` ``, `[text](https://...)`, `[^N]` citation (links to the Nth `::: refs` entry), `[text]{.class .other}` span, `[text]{sub}` subscript, `&nbsp;`, backslash escapes.

**Tables**: header row, then a separator row (`| --- | --- |`, same number of cells), then rows. A cell starting `! ` is a row-header (`<th>`). A single-cell row `| == Group title |` is a group row. A trailing `{.class}` styles the row. A cell may end with `{colspan="2"}` / `{rowspan="3"}`. A row narrower than the header (after spans) needs the row flag `{short}`. An attribute line after the table accepts the flags `thead`, `noclass`, `bare` and the attribute `tw-style`.

### Directives

| Directive | Body | Renders |
|---|---|---|
| `::: grid <cls>` / `::: card <cls>` | blocks | `<div class="grid <cls>">` / `<div class="card <cls>">` |
| `::: div <classes>` | text | `<div class="...">` |
| `::: kv` | `- text` lines | pill row |
| `::: dist` | `- label / width-percent / value` separated by ` | `, optional `{b bg=name}` | bar chart rows |
| `::: steps` | `- text` lines | numbered step boxes |
| `::: algo` | `- condition => action` lines | decision rows |
| `::: formula` | text | formula box; each source line stays on its own line |
| `::: trial` | `class: text` and `tag class: text` lines | trial card |
| `::: refs` | one reference per line | numbered references (`[^N]` links here) |
| `::: ask <question>` | blocks (the answer) | collapsible `<details class="fc ask">`: the question is always visible, the answer opens on tap; the question and answer are topic text |
| `::: tabs <group>` containing `::: tab <key> [on] "Label"` ... `:::` | blocks | tab bar + panels |
| `::: flashcards from=items` | empty | in-page flashcards = the cards with `"page": true`, in `items.json` order, plus the button bar |
| `::: figure <id> [wide] alt="..."` | caption line(s), then one `<svg>...</svg>` | a static diagram: `<figure class="fig">` with the sanitised SVG and a `<figcaption>`; see Figures below |
| `::: html` | raw HTML | **only** allowed in migration mode and only if it passes the HTML contract (no external resources, forms, iframes, network calls). Forbidden in chat-authored bundles (`E-RAW`). Used by one existing calculator widget until calculators move to a static page. |

### Figures (`::: figure`)

```
::: figure dka-flow wide alt="Flowchart of the first 24 hours of DKA management"
Figure 2. DKA management sequence.[^3]
<svg viewBox="0 0 420 606"> ... </svg>
:::
```

* **One static diagram per block**, anywhere a block may go (section, `::: tab`, `::: grid`). The head is `::: figure <id> [wide|narrow] alt="..."`: `<id>` lowercase letters, digits, hyphens (2-31 chars, unique in the note, at most 8 figures per note); `alt` is required (3-200 characters, no quotes or braces) and becomes the figure's accessible name. Lines before the first `<svg` are the caption (one inline-markdown paragraph, so `[^N]` citations work; it and `alt` are text units that items may quote as evidence). The SVG's own text is not topic text: it does not count towards words, evidence or sidecar text. Nothing may follow `</svg>`.
* **The SVG is parsed and re-serialised, never passed through.** Elements: `svg g defs marker path rect circle ellipse line polyline polygon text tspan title desc`. Attributes: geometry (`viewBox x y x1 y1 x2 y2 cx cy r rx ry width height d points transform`), paint (`fill stroke stroke-width stroke-dasharray stroke-linecap stroke-linejoin opacity fill-opacity stroke-opacity fill-rule`), text (`font-size font-weight font-style text-anchor dominant-baseline`), `marker-start/mid/end`, marker geometry, `id`. `style="..."` is read into the same properties; `font-family`, `class`, `xmlns` and root `width`/`height` are dropped. Anything else is `E-FIG`: `<script>`, `<style>`, `<image>`, `<foreignObject>`, `<use>`, `<a>`, animation, gradients/filters, `href`/`xlink`, `on*`, `<!DOCTYPE>`/entities, nested `<svg>`, and `url()` other than `url(#marker-id)` of a marker in the same figure.
* **Palette colours only** (`E-FIG-COLOUR`): `fill`/`stroke` may be `none`, `currentColor`, `var(--token)` (tokens: ink muted line bg card teal teal-l blue blue-l purple purple-l orange orange-l green green-l red red-l amber amber-l grey-l) or a hex that equals a light-theme token (rewritten to `var(--token)`, which is what makes the figure follow dark mode). Any other colour is rejected.
* **Size and shape** (`E-FIG-SIZE`): at most 40 KB and 4000 elements per figure; `viewBox` required, 200 to 1200 wide (design for about 420 so text stays readable on a phone) and at most 3:1 tall. `W-FIG-SMALLTEXT` warns when text would render below 9 px on a 390 px wide phone; `W-FIG-CAPTION` warns when there is no caption.
* **Portal:** the figure is a card (560 px wide; `wide` = full width) and, inside the portal's note frame, gets a "Full screen" button (and tap on the figure) that opens it in the full-screen viewer used for tables. Print/sidecar text carries the caption only.
* Write figures by hand in chat (the validator is the gate) or convert an existing SVG/HTML file with `python scripts/figure_import.py <file>`.

### Safety rules (enforced by the renderer, so "validated" implies "safe to serve")

* Attribute names allowed in `{: ... }`, section specs and row specs: `style`, `tw-style`, `title`, `colspan`, `toc`, `lang`. `style` values are plain `prop: value;` declarations (no `url()`, `expression`, braces or quotes). No event handlers (`E-ATTR`).
* Link targets: `http://`, `https://`, `mailto:` or `#anchor` only (`E-URL`).
* Raw HTML only as described above. Figures only as sanitised above (the figure safety rules also apply in migration mode).

## 4. `items.json`

```json
{"_bundle": "abga-in-icu", "uid": null, "rev": 0, "dialect": 1,
 "cards":  [{"key": "c-normal-ph", "id": null, "front": "...?", "back": "...", "tier": "recall",
             "section": "normal", "page": true, "deck": true, "subtopic": null, "tags": []}],
 "mcqs":   [{"key": "q-acidemia", "id": null, "stem": "...", "options": [{"key": "A", "text": "..."}],
             "answer": "B", "explanation": "...", "pearl": "...", "difficulty": "easy", "section": "normal",
             "evidence": "verbatim quote", "tags": [], "status": null}],
 "pearls": [{"key": "p-winter", "id": null, "text": "...", "topic": "...", "section": "comp", "evidence": "verbatim quote"}]}
```

* **Cards.** `tier`: `recall` (30-400 chars), `concept` (150-700 chars, at least two fragments, fewer than 3 `**Label:**` segments) or `authored` (a Q/A pair kept as the author wrote it, up to 900 chars). `page: true` shows the card in the page's flashcard grid; `deck: false` keeps a card on the page only (it is not projected into the decks). The two flags exist because today the page's Q/A pairs and the deck cards overlap but are different sets (measured: 1,736 page pairs vs 2,021 deck cards, only 1,353 with the same front); this lets the migration change neither the page nor the decks. `subtopic` (optional) selects the deck file; default is the note's subtopic.
* **MCQs.** 4-5 options keyed `A`, `B`, ...; every wrong option within 10 characters (either way) of the right one; no "all/none of the above"; `status` is `null`, `draft`, `published` or `rejected`.
* **Pearls.** 15-500 characters.
* **Card craft.** One fact or one reasoning step per card, so a card tests one thing. The front names its subject and is answerable without seeing the note. The back gives the answer first and then the why in a sentence or two; a concept back may end with one `**Pitfall:**` line, but a back with three or more `**Label:**` segments (Why / Action / Key numbers / Pitfall) is a template-filled mega-card and is rejected (`E-CARD-MEGA`): split it into several cards. Do not restate the same fact in several cards.
* **No meta-text.** Write the fact itself. Wording that refers to "the source note", "the note says…", "Correction to the source note" or "The source states…" is rejected in the topic and in every item text (`E-META`); put a clinical caveat as a plain `> [!warn]` statement and keep sources in the footer and refs.
* **Evidence** (MCQs and pearls): a verbatim 20-300 character quote that is contained in **one** text unit (paragraph, list item, callout, table cell, table row joined with ` | `, directive line) of the item's `section`. Comparison is after NFKC normalisation, whitespace collapse, dash/quote folding and removal of markdown markers and citations.
* **Numbers.** Every number (two or more characters, or containing a decimal point) in a card back, a pearl or an MCQ's correct option must also appear in the topic text (`E-NUM`). In explanations and distractors this is only a warning (`W-NUM`), because derived and foil numbers are legitimate. A calculation question whose correct option is computed (e.g. an expected PaCO2 from the Winter formula) declares `"calc": true` on the MCQ; the check then warns instead of rejecting, and the explanation must show the working.

### Practical notes

`kind: "practical"` marks a page for **Topics > Practical** (viva instrument pages: one bundle per sub-tile). Same files, same ingester, same console editor, but:

* it lives in its own store root (`PRACTICAL_BUNDLES_DIR`, default `practical_bundles/`), so no Theory surface (tiles, Today, search, Cards/MCQs/Pearls, linker, classifier) can see it; `E-KIND` if the `kind` does not match the store it is ingested into;
* `system` is the **tile** title (any folder-safe name, no vocabulary check, no `W-TAXON`); `order` positions the page inside the Practical area;
* template `p1`; the renderer adds **no** automatic section number, so authors type the frame number in the title (`## 1 · Working principle`, `toc="1 Principle"`);
* the thin-page waiver applies (limits below); cards / MCQs / pearls may be empty (content-only phase), and any present still obey the item rules.

### Guideline pages

`kind: "guideline"` marks an interactive page of the portal's **Guidelines** list. Same files, same ingester, same console editor, but:

* it lives in its own store root (`GUIDELINE_BUNDLES_DIR`, default `guideline_bundles/`), read regardless of `NOTE_BUNDLES`; `E-KIND` if it is dropped into another store;
* extra frontmatter: `source_file` (required; the PDF's file name, the permanent key that ties the page to its row in `sent_summaries.json` by file stem; unique in the store and fixed on update), `year` (required, a number), `doi`, `search_hint` (words shown as the search example). These keys are refused in other kinds;
* template `g1` (`topic.css` + `topic.g1.css`, `script1-3.js` + `g1.js`), chosen by the kind; no automatic section numbers;
* the first section is `## Bottom line {#bottom toc="Bottom line"}` with a `> [!pearl]` summary (`E-GL-SUMMARY`), which becomes the statement in the page head; its `::: kv` becomes "About this guideline" and its first list the key points;
* `::: numbers` (guidelines only, in the Bottom line section): 1-4 lines `- value | what it is | Rec 12`. Each becomes a tile that opens that recommendation; it must exist on the page (`E-GL-NUM`) and its wording should contain the value (`W-GL-NUM`);
* a recommendation is a `::: trial` block: `tag <class>: <strength>` first (Strong, Conditional, Weak, Moderate, Best practice advice, Best practice statement or Ungraded; add `, against`), an optional `tag neutral: <certainty>`, `t: <statement, word for word>`, `meta: <number>`. The number is the printed one (`Rec 13`, `Rec 4.2.1`, `Rec 10A`, `BPA 3`, `GPS 1`, `CQ 2`, `Statement 5`); `Item 7` when the guideline prints none. Missing grade, statement or number, or a repeated number, is `E-GL-REC`; holes in plain running numbers are `W-GL-GAP`;
* recommendations and reasons sit in `::: tabs` as `::: tab recs on "Recommendations (n)"` and `::: tab why "Why"`; the ids `protocol`, `drugs`, `strengths`, `refs`, `cards` get their own layout and place in the contents;
* cards, MCQs and pearls follow the theory rules and limits. They are filed under the page's `system` / `subtopic`; MCQs get `source.kind: "guideline"`, pearls `type: "Guideline"`, all pointing at `source_file`.

## 5. Limits

`topic.md` at most 250 KB, `items.json` at most 400 KB; topic at least 150 words and 3 sections (counted on the topic text only, not on card text; practical notes: at least 50 words and 1 section); 15-60 deck cards, at least 6 MCQs, at least 8 pearls (configurable); an update may drop at most 30 percent of an item kind's existing keys unless `allow_churn` is given. All constants live in `acumen_core/note_bundle/spec.py`.

## 6. Taxonomy

The measured reality: only 14 of the 78 existing notes use a system and subtopic from `acumen_core/subtopics.json`, because theory notes are filed by `classify_theory.py` with free-form subtopics. So the validator requires only:

* `system`: one of the vocabulary systems **or** `General` / `Cardiothoracic` (`E-TAXON` otherwise);
* `subtopic`: 2-80 characters, none of `/ \ : * ? " < > |` (it becomes a folder and a deck file name on Windows);
* a subtopic that is not in the vocabulary is only `W-TAXON` ("a new folder/deck will be created").

## 7. Validation modes

| Mode | Use | Differences |
|---|---|---|
| `chat` | the skill's pre-flight check | strict, no raw HTML |
| `ingest` | the ingester (Phase 6) | `chat` plus store checks: slug uniqueness, `E-UID-UNKNOWN`, `E-STALE`, `E-KEY-RENAME`, unknown item ids, `E-CHURN` |
| `migrate` | seed bundles built from existing notes | raw HTML allowed if contract-clean; item-quality findings (`E-CARD-*`, `E-MCQ-*`, `E-PEARL-*`, `E-EVIDENCE`, `E-NUM`, `E-TAXON`) are reported as warnings because existing items were never held to these rules (the engine already rejects 351 of the 2,204 existing cards); structure, rendering and identity stay errors |

Validation includes a trial render, so a bundle that validates always renders.

## 8. Error codes

`E` rejects the bundle; `W` is reported only. This table is checked against `spec.CODES` by `scripts/test_note_bundle.py`.

| Code | Severity | Meaning |
|---|---|---|
| `E-HDR` | E | header line missing, malformed, or the two files disagree (slug/uid/rev/dialect) |
| `E-DIALECT` | E | unsupported dialect number |
| `E-KIND` | E | `kind` is not `practical` or `guideline` (or absent), or does not match the store (theory, practical, guideline) the note is ingested into |
| `E-ORDER` | E | a practical note needs `order` as an integer 0-999999; a theory note must not have one |
| `E-JSON` | E | items.json is not valid JSON |
| `E-FM` | E | frontmatter grammar (one `key: <JSON>` per line between two --- fences) |
| `E-GL-SOURCE` | E | a guideline needs `source_file` (the PDF's file name) and `year`; one source_file can belong to one guideline only |
| `E-GL-SUMMARY` | E | a guideline must start with `## Bottom line {#bottom ...}` holding a `> [!pearl]` summary line |
| `E-GL-REC` | E | a recommendation (`::: trial`) needs a strength tag, a statement (`t:`) and a unique number (`meta: Rec 12`, `Rec 4.2`, `BPA 3`, `GPS 1`, `CQ 2`, `Statement 5`; `Item 7` when the guideline prints none) |
| `E-GL-NUM` | E | `::: numbers` lines read `- value \| what it is \| Rec 12` (at most 4) and must point to a recommendation on the page |
| `W-GL-NUM` | W | no `::: numbers` block, or a value is not in the recommendation it points to |
| `W-GL-GAP` | W | recommendation numbers have gaps: check that none was left out of the source |
| `E-SLUG` | E | slug is not lowercase-hyphen 3-64 chars, or already used by another bundle |
| `E-UID-UNKNOWN` | E | uid in the header does not exist in the store (update of an unknown note) |
| `E-STALE` | E | rev in the header is not the stored rev (someone edited since you exported) |
| `E-SECTION-DUP` | E | two sections share an id |
| `E-SECTION-ID` | E | section heading must be `## Title {#id}` with a valid id |
| `E-DIRECTIVE` | E | unknown, unclosed or misplaced `:::` directive / callout |
| `E-TABLE` | E | malformed table (separator row, ragged rows) |
| `E-INLINE` | E | malformed inline markup (unbalanced emphasis, bad link/span) |
| `E-URL` | E | link target not allowed (only http(s), mailto and #anchors) |
| `E-ATTR` | E | attribute not in the allow-list |
| `E-RAW` | E | raw `::: html` block not allowed here |
| `E-SIZE` | E | file larger than the limit |
| `E-FIG` | E | `::: figure` block malformed, or its SVG uses a forbidden element/attribute/URL (script, style, image, href, on*, ...) |
| `E-FIG-COLOUR` | E | figure colour is not a palette token (use var(--teal), var(--red-l), ... or a hex that equals a light-theme token) |
| `E-FIG-ALT` | E | figure needs alt="..." (3-200 characters) describing what it shows |
| `E-FIG-SIZE` | E | figure too large (40 KB, 4000 elements, 8 per note) or its viewBox is outside 200-1200 wide / 3:1 tall |
| `W-FIG-SMALLTEXT` | W | figure text renders below 9 px on a 390 px wide phone: raise font-size or shorten labels |
| `W-FIG-CAPTION` | W | figure has no caption line before the <svg> |
| `W-NORMALISED` | W | BOM / CRLF / NUL normalised |
| `E-TAXON` | E | system is not a known system, or subtopic is not a safe folder/file name |
| `W-TAXON` | W | subtopic is not in acumen_core/subtopics.json: a new folder/deck will be created |
| `E-CARD-SUBTOPIC` | E | card subtopic is not a safe deck file name |
| `E-THIN` | E | topic too thin (words / sections) |
| `W-NO-CITES` | W | topic has no [^N] citations |
| `E-CITE` | E | [^N] used but no matching entry in the refs list |
| `E-CARD-FRONT` | E | card front is not a real question |
| `E-CARD-BACK` | E | card back too short/long, bare, a pasted table, or repeats the question |
| `E-CARD-DUP` | E | duplicate card front |
| `E-CARD-COUNT` | E | number of deck cards outside the allowed range |
| `E-CARD-PAGE` | E | `::: flashcards from=items` needs at least one card with page=true (and vice versa) |
| `W-CONCEPT-SHARE` | W | less than 25% concept-tier cards |
| `E-CARD-MEGA` | E | card back has 3+ **Label:** segments (template-filled mega-card): one fact or one reasoning step per card, answer first |
| `E-META` | E | editorial meta-text ("source note", "the note says", "Correction to the source note", "The source states"): write the fact itself |
| `E-MCQ-OPTS` | E | options: 4-5 unique, answer must be one of the keys |
| `E-MCQ-LEN` | E | a wrong option is more than 10 characters longer/shorter than the right one |
| `E-MCQ-NOTA` | E | 'all/none of the above' option |
| `E-MCQ-EXPL` | E | explanation too short |
| `E-MCQ-DUP` | E | duplicate stem |
| `E-MCQ-COUNT` | E | too few MCQs |
| `W-MCQ-ANSWER-SPREAD` | W | answer letters are badly unbalanced |
| `W-MCQ-LENGTH-TELL` | W | the correct option is the longest in more than half of the MCQs |
| `E-PEARL-LEN` | E | pearl length |
| `E-PEARL-DUP` | E | duplicate pearl |
| `E-PEARL-COUNT` | E | too few pearls |
| `E-EVIDENCE` | E | evidence quote is missing, wrong length, or not verbatim inside the item's section |
| `E-NUM` | E | a number in a card back / pearl / correct option does not appear in the topic text |
| `W-NUM` | W | a number in an explanation or distractor does not appear in the topic text |
| `E-ITEM` | E | item is not an object, or required field missing / wrong type |
| `E-KEY-DUP` | E | duplicate item key within a kind |
| `E-KEY-RENAME` | E | an existing item id now appears under a different key |
| `E-CHURN` | E | too many existing items dropped in one update |
| `E-SECTION` | E | item.section is not a section id of topic.md |
| `W-NEW` | W | items added |
| `W-DROP` | W | items dropped |

## 9. Tools

| Tool | Purpose |
|---|---|
| `python scripts/test_note_bundle.py` | plain-assert tests: one good fixture, one negative fixture per error code, store atomicity, doc drift |
| `python scripts/migrate/roundtrip_corpus.py [--keep]` | html to topic.md to html for every interactive topic; DOM compare and idempotency (needs bs4) |
| `node scripts/migrate/pixel_corpus.js migration_work/roundtrip` | 6 screenshots x 2 renders per topic, byte-compared (needs the `roundtrip_corpus.py --keep` artifacts) |
| `python scripts/figure_import.py <file.html\|svg> [--out blocks.md]` | convert the `<svg>` diagrams of an existing page into sanitised, palette-mapped `::: figure` blocks (captions from the nearest heading; edit them) |
| `python scripts/build_skill_validator.py [--check] [--zip]` | regenerate the chat skill's single-file `validate_bundle.py` and `dialect.md` from this package and this document; `--zip` writes `dist/hackccm-note-bundle.zip` for claude.ai |
| `KV_LOCAL=1 python scripts/migrate/build_seeds.py [--verify\|--report]` | Phase 3: seed bundles for every portal note into `migration_work/seeds` (git-ignored); `--verify` is Gate G3; `--report` lists relink candidates and duplicate pairs |
| `KV_LOCAL=1 python scripts/migrate/enrich.py prepare\|apply\|check\|approve\|status\|table` | Phase 4: bookkeeping around Claude Code's enrichment of seed bundles (no LLM call); output in `migration_work/enriched/<slug>` (git-ignored) |
| `KV_LOCAL=1 python scripts/migrate/parity_check.py` | new item rules vs `flashcard_engine.problem` and `mcq_quality` on every existing item |

## 10. Measured results (Phase 1)

* 67/67 interactive topics: html to topic.md to html is DOM-identical (one file differs only in whitespace-only nodes), md to html to md is idempotent, 402/402 screenshot pairs identical. 1 raw `::: html` block remains (the class-finder widget in `Solid_Organ_Trauma`; calculators are planned to move to a static page).
* HTML 2.54 MB to topic.md 0.82 MB (32 percent) because CSS and JS are template-owned.
* `plain.py` vs the existing sidecars (65 paired notes): headings 65/65 equal, words within 1.44 percent (mean 0.29 percent).
* Parity: cards 2,204/2,204 and MCQs 719/719 agree with the existing validators.
