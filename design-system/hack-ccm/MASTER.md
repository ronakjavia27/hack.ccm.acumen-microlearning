# Design System Master File

> **LOGIC:** When building a specific page, first check `design-system/pages/[page-name].md`.
> If that file exists, its rules **override** this Master file.
> If not, strictly follow the rules below.

---

**Project:** hack.CCM
**Generated:** 2026-11-28 06:00:38
**Category:** Knowledge Base/Documentation
**Design Dials:** Motion 3/10 (Subtle) | Density 5/10 (Standard)

---

## Global Rules

### Color Palette

| Role | Hex | CSS Variable |
|------|-----|--------------|
| Primary | `#475569` | `--color-primary` |
| On Primary | `#FFFFFF` | `--color-on-primary` |
| Secondary | `#64748B` | `--color-secondary` |
| On Secondary | `#FFFFFF` | `--color-on-secondary` |
| Accent/CTA | `#2563EB` | `--color-accent` |
| On Accent/CTA | `#FFFFFF` | `--color-on-accent` |
| Background | `#F8FAFC` | `--color-background` |
| Foreground | `#1E293B` | `--color-foreground` |
| Card | `#FFFFFF` | `--color-card` |
| Card Foreground | `#1E293B` | `--color-card-foreground` |
| Muted | `#EAEFF3` | `--color-muted` |
| Muted Foreground | `#475569` | `--color-muted-foreground` |
| Border | `#E2E8F0` | `--color-border` |
| Destructive | `#DC2626` | `--color-destructive` |
| On Destructive | `#FFFFFF` | `--color-on-destructive` |
| Ring | `#475569` | `--color-ring` |

**Color Notes:** Neutral grey + link blue

### Typography

- **Heading Font:** Atkinson Hyperlegible
- **Body Font:** Atkinson Hyperlegible
- **Mood:** accessible, readable, inclusive, WCAG, dyslexia-friendly, clear
- **Google Fonts:** [Atkinson Hyperlegible + Atkinson Hyperlegible](https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap)

**CSS Import:**
```css
@import url('https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap');
```

### Spacing Variables

*Density: 5/10 — Standard*

| Token | Value | Usage |
|-------|-------|-------|
| `--space-xs` | `4px` / `0.25rem` | Tight gaps |
| `--space-sm` | `8px` / `0.5rem` | Icon gaps, inline spacing |
| `--space-md` | `16px` / `1rem` | Standard padding |
| `--space-lg` | `24px` / `1.5rem` | Section padding |
| `--space-xl` | `32px` / `2rem` | Large gaps |
| `--space-2xl` | `48px` / `3rem` | Section margins |
| `--space-3xl` | `64px` / `4rem` | Hero padding |

### Shadow Depths

| Level | Value | Usage |
|-------|-------|-------|
| `--shadow-sm` | `0 1px 2px rgba(0,0,0,0.05)` | Subtle lift |
| `--shadow-md` | `0 4px 6px rgba(0,0,0,0.1)` | Cards, buttons |
| `--shadow-lg` | `0 10px 15px rgba(0,0,0,0.1)` | Modals, dropdowns |
| `--shadow-xl` | `0 20px 25px rgba(0,0,0,0.15)` | Hero images, featured cards |

---

## Component Specs

### Buttons

```css
/* Primary Button */
.btn-primary {
  background: #2563EB;
  color: #FFFFFF;
  padding: 12px 24px;
  border-radius: 8px;
  font-weight: 600;
  transition: all 200ms ease;
  cursor: pointer;
}

.btn-primary:hover {
  opacity: 0.9;
  transform: translateY(-1px);
}

/* Secondary Button */
.btn-secondary {
  background: transparent;
  color: #475569;
  border: 2px solid #475569;
  padding: 12px 24px;
  border-radius: 8px;
  font-weight: 600;
  transition: all 200ms ease;
  cursor: pointer;
}
```

### Cards

```css
.card {
  background: #F8FAFC;
  border-radius: 12px;
  padding: 24px;
  box-shadow: var(--shadow-md);
  transition: all 200ms ease;
  cursor: pointer;
}

.card:hover {
  box-shadow: var(--shadow-lg);
  transform: translateY(-2px);
}
```

### Inputs

```css
.input {
  padding: 12px 16px;
  border: 1px solid #E2E8F0;
  border-radius: 8px;
  font-size: 16px;
  transition: border-color 200ms ease;
}

.input:focus {
  border-color: #475569;
  outline: none;
  box-shadow: 0 0 0 3px #47556920;
}
```

### Modals

```css
.modal-overlay {
  background: rgba(0, 0, 0, 0.5);
  backdrop-filter: blur(4px);
}

.modal {
  background: white;
  border-radius: 16px;
  padding: 32px;
  box-shadow: var(--shadow-xl);
  max-width: 500px;
  width: 90%;
}
```

---

## Style Guidelines

**Style:** Minimalism & Swiss Style

**Keywords:** Clean, simple, spacious, functional, white space, high contrast, geometric, sans-serif, grid-based, essential

**Best For:** Enterprise apps, dashboards, documentation sites, SaaS platforms, professional tools

**Key Effects:** Subtle hover (200-250ms), smooth transitions, sharp shadows if any, clear type hierarchy, fast loading

### Page Pattern

**Pattern Name:** FAQ/Documentation Landing

- **Conversion Strategy:** Reduce support tickets. Track search analytics. Show related articles. Contact escalation path.
- **CTA Placement:** Search bar prominent + Contact CTA for unresolved questions
- **Section Order:** Hero with search bar > Popular categories > FAQ accordion > Contact/support CTA

---

## Motion

**Scroll Reveal** (Subtle) — Trigger: scroll (viewport enter) | Duration: 300-400ms | Easing: `power1.out`

```js
gsap.from(el, { opacity: 0, y: 12, duration: 0.35, ease: 'power1.out', scrollTrigger: { trigger: el, start: 'top 90%', toggleActions: 'play none none reverse' } });
```

**Framework notes:** Requires the ScrollTrigger plugin registered once via gsap.registerPlugin(ScrollTrigger); Use matchMedia('(prefers-reduced-motion: reduce)') to skip non-essential motion and render the final state immediately

- ✅ Keep the y offset small (8-16px) so it reads as a fade, not a slide
- ❌ Don't reveal below-the-fold content needed for SEO/crawlers as invisible-by-default without a no-JS fallback
- ⚡ toggleActions 'play none none reverse' avoids re-triggering on every scroll direction change

---

## Anti-Patterns (Do NOT Use)

- ❌ Poor navigation
- ❌ No search

### Additional Forbidden Patterns

- ❌ **Emojis as icons** — Use SVG icons (Heroicons, Lucide, Simple Icons)
- ❌ **Missing cursor:pointer** — All clickable elements must have cursor:pointer
- ❌ **Layout-shifting hovers** — Avoid scale transforms that shift layout
- ❌ **Low contrast text** — Maintain 4.5:1 minimum contrast ratio
- ❌ **Instant state changes** — Always use transitions (150-300ms)
- ❌ **Invisible focus states** — Focus states must be visible for a11y

---

## Pre-Delivery Checklist

Before delivering any UI code, verify:

- [ ] No emojis used as icons (use SVG instead)
- [ ] All icons from consistent icon set (Heroicons/Lucide)
- [ ] `cursor-pointer` on all clickable elements
- [ ] Hover states with smooth transitions (150-300ms)
- [ ] Light mode: text contrast 4.5:1 minimum
- [ ] Focus states visible for keyboard navigation
- [ ] `prefers-reduced-motion` respected
- [ ] Responsive: 375px, 768px, 1024px, 1440px
- [ ] No content hidden behind fixed navbars
- [ ] No horizontal scroll on mobile

---

## Project overrides (as implemented in `redefined_ui.py`)

The generated profile above (Minimalism & Swiss, Atkinson Hyperlegible) is the base. These project decisions override it where they differ:

- **Typography:** Atkinson Hyperlegible for interface and body; **Source Serif 4** for long-form theory reading, MCQ stems, pearls and flashcard faces; JetBrains Mono for labels, counts and metadata.
- **Accent:** clinical teal `#0F766E` (dark `#2DD4BF`) replaces the generated link-blue. Slate neutrals stay as generated.
- **Semantic colours are reserved for study feedback:** correct `#15803D`, incorrect `#B91C1C`, hard/partial `#B45309`, easy `#1D4ED8`. Don't use them for decoration.
- **Information architecture is theory first.** Study: Today, Topics, Flashcards, MCQs, Pearls. Guidelines is the third tab inside Topics (Theory, Practical, Guidelines). Reference: Saved, Trials. The mobile tab bar is capped at 5 items: Today, Topics, Cards, MCQ, Pearls.
- **Study interactions are keyboard first:** space flips a card, 1–4 rates it, A–E or 1–5 answers an MCQ, Enter goes to the next question, Ctrl/Cmd-K or `/` opens search.
- **Touch targets** are at least 44 px for primary actions. Focus rings stay visible. `prefers-reduced-motion` disables transitions.
- An earlier search suggested a "Claymorphism / Comic Neue" profile aimed at children's edtech. It was rejected as wrong for clinicians.
- **Motion (2026-12-25):** movement answers an action; nothing moves while reading, nothing loops or bounces. Screens enter 20 px from their side (220 ms), the tab highlight glides (260 ms), counts and rings run once (700 ms at most) and only when the value is new. Cards: the answer turns over in place, a rated card leaves in the direction of the answer (280 ms), the next one settles (220 ms); a dragged card follows the finger and names the result (`.swh`, tones `--ok` / `--bad`). Nothing moves while reading. Script-driven motion checks `calm()` (`prefers-reduced-motion`) first.
- **Unslop pass (polish mode):** 4px grid, sentence-case labels, weights 400-600, one accent used rarely, hairline borders, no gradients or glows, tabular figures, one easing curve `cubic-bezier(.22,1,.36,1)`, plain copy. Guideline and trial rows show full text with no clamping; the quick-fire counter sits bottom right.
- **Navigation:** the mobile hamburger opens a drawer with every section. The avatar opens a menu (Daily digest, Saved, Pending repetition, Users for admins, light/dark). Digest maps to Today and Pending to Flashcards in the nav highlight.
- **New patterns:** Today digest card (title, count, progress dots); digest grid (2 columns, 1 on phones); Saved rows with a 44px unsave button; pearl reader as a serif quote with actions; admin Users list plus a side-panel with stat tiles, 14-day activity inputs and reset chips. Destructive actions use `.btn.danger` and a confirm modal.
- **Skeuomorphism (subtle, two places only):** flashcard faces are a paper index card (`--paper`, `--card-lift`, header rule) with up to two sheets of the remaining deck behind it (`.deckstack` `s1`/`s2`; none on the last card). The Today activity strip is a monitor trace (`.monitor`, inset panel, hairline graticule, one QRS-style spike per day scaled to items done, today in the accent). Everything else stays flat; no textures or images, no glow, and `prefers-reduced-motion` disables the card landing animation.
- **Interactive HTML topics:** the topic body is a sandboxed frame (`.prose.htmlnote` holds the border/radius, `.htmlframe` is borderless, auto-height). The page inside owns its type and colours through CSS variables with its own light/dark schemes (skill `.claude/skills/hackccm-html-topic`); the portal only passes the theme in (`hcTheme`). No A−/A+ for these topics. Portal chrome (Save, Mark as read, Practise, Pearls, Related, "On this page") is unchanged.
- **Table viewer (HTML topics):** Expand button (40 px, bottom right under the table) opens `#tblView`, a full-viewport overlay (z-index 80) with a 40 px translucent, blurred close button floating over the top-right corner (no strip, so the table or figure uses the full width); landscape by orientation lock, else rotated 90°.
- **Kind switch (`.kindsw`, Topics):** the existing `.seg` control with two equal buttons, Theory | Practical, as the first element under the top bar and on every Topics screen. Full width on phones (44 px buttons), hugs its content from 900 px. Selected state is the usual `.seg` surface step. Practical shows a centred `.card.empty` (line icon, one title, one sentence), no search, no tiles.
- **Specialty tiles (`.sys` in `.sysgrid`):** Topics and Cards landing; serif name with colour dot, counts as sans labels with mono figures (`b`), thin progress bar, due badge top right; stays a tile on phones (unlike Today's `.spec` pills). **Serendipity dialog (`.sgd`):** count chips 5/10/20/30 + number box, specialty select with unread counts, seen status line, two-step Reset seen, Go disabled when nothing unread.
- **Polish pass 2026-12-08 (unslop):** pills and tile meta are sans (mono only for figures, shortcuts and the trace range); the closed reader panel carries no shadow (it bled a grey strip on the right edge of light screens, shadow only when `.reader.on`); specialty dots come from `_DISTINCT_COLORS` in `redefined_ui.py` (OKLCH L .60, C .13, hues spread by the golden angle, General grey) so no two specialties share a colour; Today's activity trace is the one bright element: it fills the rest of the hero row beside the title (wraps to full width under it on phones) and shows as many days as fit.
- **Visual rework 2026-12-22 (overrides older notes above where they differ):**
  - **One bright element:** the Today activity strip, full width, as ECG paper by day (`--strip #FFFAF8`, 7.2/36 px pink grid) and a bedside monitor in dark. Nothing else on the page is coloured to compete with it.
  - **Headings:** page titles are Source Serif 4 600 at 40 px (32 px on phones); a topic title is 44 px with its subtitle as a 20 px serif lede; section titles in notes 27 px.
  - **Reader:** section list 200 px + note, 48 px gap, at most 1130 px; no third column. Running text stops at 74ch, tables and cards use the full width. Notes sit on the page ground with no frame. Tables: plain header in muted text with one rule, no zebra. Callouts: tint + hairline, no side stripe. A card's colour is a dot before its title.
  - **Tiles:** Theory tiles list their notes with rings (`.sys.names`); Practical tiles carry a drawing (`.sysgrid.draw .art`, 120 x 90 viewBox, 1.5 stroke, tints mixed from the tile colour), two per row on phones.
  - **Progress bars** are drawn only when there is progress. **Titles** wrap, they are never cut. **Trial plots** are 180 px wide with the ratio printed under them.
