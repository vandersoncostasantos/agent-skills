# UX, Interaction, Accessibility & Visual Craft Floor

Load this reference during **Stage 4** (Design Contract) and **Stage 5** (Faithful Implementation). Every interface shipped with this skill must clear this floor without needing to announce it.

## 1. The 6 Mandatory Interactive & Data States

Every interactive flow, widget, list, or form must intentionally handle all applicable states:

| State | Requirement |
| --- | --- |
| **Default** | Clean hierarchy, legible labels, clear primary action, realistic representative content |
| **Hover & Focus-Visible** | Unmistakable `:hover` feedback and high-contrast `:focus-visible` ring (`≥2px`, never stripped with `outline: none` without replacement) |
| **Active / Pressed** | Tactile feedback (`scale(0.96)` on buttons — never below `0.95` — or clear pressed surface shift) |
| **Loading** | Reserve exact layout dimensions (`aspect-ratio` / skeleton height) so CLS stays `< 0.1`; disable duplicate destructive submissions with clear status text |
| **Empty** | Turn empty screens into an invitation to act: explain what belongs here and offer the direct primary action to create or import the first item |
| **Error** | Inline, plain-language explanation of what failed and how to recover right near the affected field or control; never apologize vaguely or blame the user |

---

## 2. Information Architecture & Ergonomics

- **User mental model first:** Name navigation items, tabs, and CTAs after what the person is trying to accomplish, not internal database tables or system mechanics.
- **Cohesive action vocabulary:** If a button says `"Publish"`, the confirmation dialog says `"Publish"`, and the toast says `"Published"`.
- **Single-purpose navigation:** Keep primary top nav compact (typically `≤5–6` top-level items; mobile bottom nav `≤5`); avoid mystery-meat icon-only buttons without tooltips/accessible labels.
- **Never hide critical controls on hover only:** Touch and keyboard users cannot hover; keep essential actions accessible or unambiguously discoverable.

---

## 3. Responsive Reflow Contract

Test and verify across four breakpoints (`390×844` mobile, `768×1024` tablet, `1280×800` laptop, `1440×900` desktop):

- **Zero horizontal overflow:** `document.documentElement.scrollWidth <= window.innerWidth` at every breakpoint.
- **Readable typography:** Body text `≥16px` on mobile (prevents iOS zoom on input focus too); prose line length `≤75ch` (`45–70ch` ideal); comfortable line height (`1.45–1.65` sans, slightly higher for serif).
- **Safe hit targets:** Minimum `44×44px` interactive tap targets on mobile/touch (`≥40×40px` in dense desktop UI) with `≥8px` separation between adjacent interactive controls; extend small visual controls via pseudo-elements when needed.
- **Image & media safety:** Explicit `width`/`height` or `aspect-ratio`, `object-cover` discipline, graceful fallback on broken images.

---

## 4. Accessibility Floor (WCAG 2.2 AA)

- **Color contrast (Light & Dark):** Normal text `≥4.5:1`; large text (`≥18pt` or `≥14pt` bold), icons, and input/focus borders `≥3:1`. Never rely on color alone for status — pair with an icon, badge text, or structural marker.
- **Semantic HTML & Landmarks:** Proper `<header>`, `<nav>`, `<main>`, `<footer>`, sequential headings (`<h1>` → `<h2>` → `<h3>` with no skipped levels), native `<button>` for actions and `<a href>` for navigation.
- **Keyboard & Dialog Discipline:** Full Tab/Shift+Tab/Escape operability; for modal dialogs/drawers, move initial focus inside the dialog, trap keyboard focus while open so Tab never escapes to background controls, and restore focus to the trigger (or a logical fallback if the trigger was removed) on close — verify that full loop in keyboard testing; keep sticky headers/banners from obscuring focused controls (`scroll-margin-top`).
- **Motion safety:** Wrap non-essential transitions and entrances in `@media (prefers-reduced-motion: reduce)`.

---

## 5. Visual & Micro-Craft Details

Small compounding details separate studio-grade UI from slop:

1. **Concentric Border Radius:** `outerRadius = innerRadius + padding`. Nested cards, inputs, and buttons sharing identical radii look optically pinched.
2. **Optical Alignment:** Optically nudge asymmetric icons (play triangles, right arrows inside pills, icon+text buttons) so they look balanced, not just mathematically centered.
3. **Elevation vs. Structure:** Use layered transparent `box-shadow` for floating elevation; reserve `1px` borders for structural separators, tables, inputs, and selected/focus states.
4. **Pure-Neutral Image Outlines:** Give photos/thumbnails a crisp `1px` edge (`oklch(0 0 0 / 0.1)` in light mode, `oklch(1 0 0 / 0.1)` in dark mode) — never tinted slate/zinc outlines that read as muddy edges.
5. **Typographic Polish:** `text-wrap: balance` on headings, `text-wrap: pretty` on paragraphs to avoid single-word orphans, `font-variant-numeric: tabular-nums` on prices, metrics, timers, and tables, and `-webkit-font-smoothing: antialiased` where appropriate.
6. **Icon Discipline:** One icon library per surface; match stroke weight optically to adjacent text (`1.5px` next to 400 weight, `2px` next to 600 weight); single SVG colored via `currentColor` rather than duplicate assets per state.
7. **Explicit Interruptible Transitions:** Never write `transition: all`. Specify exact composited properties (`transition-property: transform, opacity, background-color, border-color`) with crisp `ease-out` timing (`120–220ms` for interactive states).

---

## 6. Real-Data & Localization Stress Test

Before declaring Stage 5 complete, stress-test components with messy reality:
- **Text expansion (+25–35%):** Test Portuguese/Spanish/German labels inside buttons, tabs, nav links, and pricing cards — verify no clipping, ugly wrapping, or broken alignment.
- **Boundary counts:** Test `0` items, `1` item, and `20+` items in lists/grids.
- **Long names & extreme numbers:** Test long user/company names, 6-digit prices, missing avatars, and slow/failed requests.
