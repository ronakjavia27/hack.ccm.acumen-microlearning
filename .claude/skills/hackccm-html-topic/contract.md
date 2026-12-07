# HTML topic contract

Enforced by `acumen_core/html_topic_check.py` (`scripts/validate_topic_html.py`); the ingest watcher refuses a drop that has any `[X]` error.

## Errors (file is rejected)

| Rule | Why |
|---|---|
| Single file, at most 400 KB (aim for under 200 KB) | stored in git, sent to the browser whole |
| No `<link>`, `<script src>`, remote `<img>`, remote `url()`, `@import` | works offline, nothing to load or leak |
| No `<iframe>`, `<object>`, `<embed>`, `<form>`, `<base>` | nothing to submit or embed |
| No `fetch(`, `XMLHttpRequest`, `sendBeacon`, `WebSocket` | the page is sandboxed and must not call out |
| A `<title>` with the clean topic title | used as the note title |
| At least one `<h2>` | drives the portal "On this page" rail and the sidecar's `##` sections |
| A `[data-theme="dark"]` block | dark scheme is mandatory |

## Warnings (read them)

- `prefers-color-scheme` fallback missing (standalone viewing follows the OS).
- `viewport` meta missing.
- `position: fixed` or `vh` units (break the auto-height frame).
- No `<section id="...">` blocks.
- Hard-coded white without variables.

## Theme contract

```css
:root{ --ink:..; --muted:..; --line:..; --bg:..; --card:..; --on-accent:..; ... color-scheme:light }
[data-theme="dark"]{ same variable names, dark values; color-scheme:dark }
@media (prefers-color-scheme:dark){ :root:not([data-theme="light"]){ same dark values } }
```

- The page sets `data-theme` on `<html>`. The portal sets `data-theme` and `data-embedded` on `<html>` in the frame's srcdoc and re-posts `{hcTheme: "light"|"dark"}` on every toggle; the template's script listens for that message.
- `html[data-embedded] .hc-theme-toggle{display:none}`: the standalone toggle only shows when the file is opened on its own.
- Standalone default: only call the `matchMedia` initialiser when `data-theme` is not already set.

## What the portal does to the page

- Runs it in `<iframe sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox">` without `allow-same-origin`: scripts run, but `localStorage`, cookies, `parent.document` and the API are unreachable. Do not rely on storage; keep state in the DOM.
- Injects a bridge script that reports the content height (so the page scrolls in the portal, not inside the frame), the `h2`/`h3` list (portal TOC), and in-page `#anchor` clicks (the portal scrolls). Give headings stable text; ids are added when missing.
- External `http(s)` links open in a new tab.
- Adds an **Expand** button under every table with 4+ columns or one that overflows its box (`data-noexpand` on the `<table>` opts out). It opens the table full screen in a portal overlay, landscape on phones (orientation lock, else rotated 90 degrees), with an x to close. The overlay re-renders the table from this file's own `<style>` blocks, so keep table styling in plain CSS selectors on `table`/`th`/`td`/`.tw`, use `<th>` for headers and make the first column the row label. Nothing to add to the HTML.
- Hides the portal's A-/A+ buttons (the page sets its own type).

## Markdown sidecar (what the pipeline reads)

`acumen_core/html_to_md.py` drops `script/style/nav/button/footer/svg`, the hero chips and `.toc`; `h1..h6` become `#`..`####`; tables become GFM tables; lists keep nesting; `<b>`/`<i>`/`<code>` keep their marks; `<details><summary>Q</summary>A</details>` becomes `**Q:** / **A:**`; `span.tag` becomes `**[Tag]**`; `.kv` chips and `.dist .r` rows become one-line text. Anything meaningful must therefore be in text, not in CSS (`::before` content, background images) and not in `title=`/`aria-label=` attributes.
