# Pipeline Artifacts, Visual Prompts & Critique Rubrics

Keep every intermediate artifact **compact and decision-dense**. High-signal bullets beat multi-page essays.

---

## 1. Stage 1 Template — Design & Conversion Brief (≤ 25 lines)

```markdown
## Design Brief: <Project / Feature Name>
- **Track:** Light (A) | Full (B) | Visual/3D Asset (C)
- **Primary Job & Action:** <What visitor/user does + exact CTA>
- **Audience & Traffic State:** <Who + Cold/Problem-Aware/Warm + top objection>
- **Brand Personality (3 words):** <e.g., Grounded, Tactile, Unhurried>
- **Visual Vernacular:** <Real-world materials/domain references>
- **Hard Constraints:** <Framework/CSS system, locale, a11y, perf/poly budget>
- **Verified Proof Available:** <Only real facts/quotes/ratings, or `[NEED: ...]` gaps>
```

---

## 2. Stage 2 Template — Divergent Concept Matrix

For **Web/UI (Track A/B)**, propose 3–5 directions diverging across ≥4 of the 5 web dimensions. For **Visual/3D Assets (Track C)**, replace the web columns with asset axes (`Silhouette & Proportion | Materiality & Lighting | Palette & Value | Target-Size Legibility | Stylistic Vernacular`) diverging across ≥3 axes:

```markdown
| Direction | Spatial Grid & Rhythm | Type Voice | Surface / Light | Focal Proof Bet | Density |
| --- | --- | --- | --- | --- | --- |
| **A. <Name>** | ... | ... | ... | ... | ... |
| **B. <Name>** | ... | ... | ... | ... | ... |
| **C. <Name>** | ... | ... | ... | ... | ... |

- **Recommended Direction:** <Letter + 2-sentence rationale tied to the Brief>
- **One Hero Bet:** <Single memorable visual/interactive focal choice>
- **Logo Swap Test:** <Pass/Fail — why a generic startup could NOT reuse this unchanged>
- **Chanel Subtraction:** <One ornament intentionally removed before building>
```

---

## 3. Stage 3 Templates — Visual Intermediate Protocols

### Protocol A (Tier 1): Image-Gen Prompt Pattern
When generating a UI concept, hero art, moodboard, or character turnaround sheet:

```text
Subject & Deliverable: <desktop SaaS hero mockup | editorial landing frame | 3-view character turnaround (front, side, back) on neutral studio background>
Domain & Purpose: <exact product/character and user job from Brief>
Composition & Hierarchy: <grid structure, focal visual weight, whitespace ratio, explicit placement of headline/proof/CTA>
Palette & Materiality: <3–5 exact colors + surface textures, lighting direction, contrast mood>
Typography & Content: <type personality, realistic domain copy, zero lorem ipsum>
Constraints & Exclusions: <no purple neon gradients, no generic 3-card grid, no floating meaningless orbs, crisp readable UI proportions>
```

### Protocol B (Tier 2): Live HTML Style Tile + Desktop/Mobile Hero Frame
When generating a self-contained HTML/CSS visual exploration in `.design/<slug>/style-tile.html`:
- **Section 1 (Style Tile Strip):** Palette swatches with computed contrast ratios against background/surface; H1/H2/Body/Mono type scale; Primary CTA + Secondary CTA + Input (Default/Focus/Error); Card/Surface sample showing concentric radii and border/shadow tokens.
- **Section 2 (Hero Frame Mockup):** Real copy (zero lorem ipsum), chosen grid geometry, focal proof element, and single primary CTA rendered cleanly at `1440×900` and `390×844` screenshots for inspection before production code.

---

## 4. Stage 4 Template — Locked Design Contract

```markdown
## Design Contract: <Selected Direction>
- **Palette & Verified Pairs:**
  - `--bg`: `#...` | `--surface`: `#...` | `--ink`: `#...` (ratio `>=4.5:1`)
  - `--muted-ink`: `#...` (ratio `>=4.5:1`) | `--accent`: `#...` + `--accent-ink`: `#...` (ratio `>=4.5:1`)
  - `--border`: `...` | `--danger`: `#...` | `--success`: `#...`
- **Typography:** Display `<Font>` (`clamp(...)`, `tracking`, `balance`) + Body `<Font>` (`>=16px`, `lh 1.55`, `max-w 68ch`) + Mono/Tabular (`tabular-nums` on numbers)
- **Layout & Spacing:** Max container `...px`, grid columns, base spacing scale, concentric radii (`outer = inner + padding`)
- **Motion Grammar:** `<1 orchestrated entrance or none>`, interaction transitions `property 160ms ease-out`, reduced-motion fallback
- **Component State Matrix:** Default / Hover / Focus-visible / Active (`scale(0.96)`) / Loading / Empty / Error rules
```

---

## 5. Stage 6 Template — 5-Axis Critique Scorecard & Fractal Gate

For **Web/UI (Track A/B)**, inspect actual rendered screenshots at `1440×900` and `390×844` (plus interactive/keyboard states) before scoring. For **Visual/3D Assets (Track C)**, inspect rendered outputs in the target surface/renderer and mark web-only axes `N/A`:

| Axis | 1 (Slop / Broken) | 3 (Acceptable / Generic) | 5 (Expert / Distinctive) |
| --- | --- | --- | --- |
| **1. Distinctiveness** | Looks like a default AI SaaS template | Clean, pleasant, swap-test risky | Unmistakably tailored to this domain & brief |
| **2. Hierarchy & 5s Clarity** | Unclear offer, competing focal points, weak CTA | Offer understood, proof is weak or generic | Clear value prop, strong visual proof, unmistakable CTA in <5s |
| **3. UX, States & A11y** | Missing states, contrast failures, keyboard traps | Basic responsiveness, minor state/a11y gaps | All 6 states polished, WCAG AA verified, smooth keyboard & mobile ergonomics |
| **4. Layout & Micro-Craft** | Overflow, cramped spacing, mismatched radii | Solid grid, minor optical or wrapping flaws | Tight rhythm, concentric radii, zero overflow, crisp typography & icons |
| **5. Cohesion & Restraint** | Over-decorated, conflicting styles, noisy motion | Consistent tokens, slight visual clutter | Bold in one focal place, disciplined restraint everywhere else |

```markdown
## Visual Critique (Pass <N>)
- **Evidence Inspected:** `<desktop-1440.png>`, `<mobile-390.png>`, `<states tested>`, console errors: `<count>`, overflow: `<0px>`
- **Scores:** Distinctiveness `_/5` | Clarity/Conversion `_/5` | UX/A11y `_/5` | Craft/Reflow `_/5` | Cohesion `_/5`
- **Defects Found:**
  | Severity | Viewport / Target | Defect | Targeted Fractal Action |
  | --- | --- | --- | --- |
  | ... | ... | ... | ... |
- **Gate Decision:** `PASS` (all applicable axes >= 4 and 0 Critical/Major) | `ITERATE` (decompose only failing targets; loop <= 3) | `BLOCKED` (cap reached with open Critical/Major defects — list them) | `PARTIAL` (target renderer unavailable — list unverified checks)
```
