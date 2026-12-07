---
name: hackccm-html-topic
description: Generate one self-contained interactive HTML study topic for the hack.CCM portal (Topics section), with built-in light and dark colour schemes. Use when the user asks for an HTML topic, an interactive theory note, or to convert a markdown/PDF/notes topic into the portal's HTML format. Output is one .html file that passes scripts/validate_topic_html.py (bundled, standalone) and can be dropped into the hack.CCM ingest watcher.
---

# hackccm-html-topic

One topic = one `.html` file. The portal shows it in a sandboxed frame; the pipeline converts it locally to a `.md` sidecar (`acumen_core/html_to_md.py`) that feeds flashcards, pearls, MCQs, search and related links. So the HTML must read well **and** convert cleanly.

Read `contract.md` (rules the validator enforces) and start from `template.html` (all components, light + dark schemes, theme listener), both next to this file.

## Steps

1. **Gather the source.** Topic markdown, notes, a guideline or paper the user names. Do not add facts the source does not contain. If a dose, threshold or trial result is missing or ambiguous, leave it out or mark it "verify" rather than guess.
2. **Plan the sections.** 6 to 12 `<section id="...">`, each with one `<h2>` (they become the portal's "On this page" rail). Typical order: physiology/concept, master comparison table, one card per entity, evidence, protocols or algorithms, scenarios, formulas, one-liners, flashcards last.
3. **Copy `template.html`** and fill it. Keep the `<style>` block and the two scripts; replace the `{{placeholders}}`, delete components you do not need, repeat the ones you do.
4. **Colour only through variables.** Use `var(--teal)`, `var(--card)`, `var(--red-l)` and the other variables from the `:root` block. Never write a hex colour in a rule or inline `style=` (the only exceptions are the hero gradient, which uses `--hero-*`, and print). Every variable has a dark value in `[data-theme="dark"]` and in the `prefers-color-scheme` block; if you add a variable, add it to all three places.
5. **Check the dark scheme.** Text on a coloured fill uses `var(--on-accent)` (dark ink in dark mode, white in light mode); table headers use `--th` / `--th-ink`.
6. **Flashcards.** End with a flashcards section of `<details class="fc"><summary>Question</summary><div class="a">Answer</div></details>`. 20 to 40 cards. One fact per card, numbers and units exact. Convert-friendly: no nested details.
7. **Validate.** Run the bundled checker (from this skill's folder, or give its full path):
   ```bash
   python scripts/validate_topic_html.py Topic.html    # must print "ok"; fix every [X], read every [!]
   ```
   If you cannot run code, re-read `contract.md` and check each rule by hand. The `.md` sidecar is produced later by the hack.CCM repo (`python -m acumen_core.html_to_md`); you do not write it. Keep every meaningful fact in visible text (not CSS content or attributes) so it converts cleanly.
8. **Hand over.** Name the file `Topic_Name.html` (letters, digits, underscores). Give the user the file (in chat: as an attachment or artifact; in Cowork: saved to the working folder). They drop it in the repo's `DROP_FOLDER`; the watcher validates, converts, classifies, generates flashcards/pearls/MCQs and pushes. Never write the `.md` sidecar by hand and never edit it afterwards; change the HTML and re-ingest.

## Design rules (portal quality bar)

- Mobile first: design at 320 to 390 px, then widen. No sideways page scroll; wide tables live in `.tw` (scrolls inside its box).
- Touch targets at least 40 px; body text 15 px; tables 13 px minimum.
- One accent per card (the `card teal|blue|purple|orange|green|red` top border); callouts for pearls, pitfalls, mnemonics.
- No external fonts, images, scripts, CDNs, `fetch`, forms or iframes. Emoji only in the hero title, at most one.
- No `position: fixed`, no fixed heights, no `vh` units (the portal sizes the frame to the content and would loop).
- Keep under 150 KB (hard limit 400 KB).
- Clinical content: exact numbers, doses, units, trial names and years from the source; name the source in the footer.
