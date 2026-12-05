---
name: expert-design-decomposition
description: "Anti-AI-slop design production pipeline for coding agents. Decomposes visual and UX work into structured stages—scope triage, design brief, genuinely divergent concepts, visual intermediate artifacts (image gen, rendered HTML style tiles, or token+wireframe specs), design contract, faithful implementation, and closed-loop visual critique—for distinctive aesthetics, strong UX, and high-converting landing pages. Use when creating or redesigning websites, landing pages, marketing pages, product screens, brand surfaces, notable UI components, or visual/3D assets, or when a one-shot design looks generic. Do NOT use for functional/non-visual bugfixes, copy-only tweaks, backend/API work, throwaway internal utilities, or routine edits that preserve an established design system."
---

# Expert Design Decomposition

One-shotting visual work from a prompt to code almost always produces generic "AI slop." The model is rarely the bottleneck — skipping intermediate design deliverables is. High-craft work follows a staged production pipeline where each stage produces a concrete, steerable artifact before production implementation begins, and weak parts are decomposed recursively (fractal loop).

## Stage 0: Workspace Audit & Track Triage

Before exploring concepts or writing UI code, inspect the project root for an existing design system (`tailwind.config.*`, CSS variables, `design-system/`, component library, brand assets, fonts, existing routes).

Select **one** execution track:

| Track | When to Use | Required Pipeline |
| --- | --- | --- |
| **Skip (Pass-through)** | Functional/non-visual bugfixes, label/copy tweaks, backend/API, internal throwaway scripts, or routine edits that preserve an established design system | Do not run this pipeline; preserve existing tokens and patterns |
| **Track A — Light** | Isolated UI component, single modal/flow, chart, or visual refresh of an existing screen | Brief (5 lines) → 2–3 layout/interaction bets → Stage 3 visual artifact (Tier 1/2, or Tier 3 when no renderer exists) → implement → Stage 6 critique |
| **Track B — Full** | Landing pages, marketing sites, new products/apps, full redesigns, brand surfaces, or recovering from generic one-shot output | Full Stages 1 → 6 with references loaded on demand |
| **Track C — Visual / 3D Asset** | Illustrations, icons, brand marks, game characters, 3D meshes, hero art | Brief → 3–5 asset-axis concept directions → visual turnaround/style frame → specialized asset tool (e.g., `image-generator`, SVG authoring, 3D mesh pipeline) → Stage 6 target-surface/renderer verify |

**Refusal rule:** For Track B and Track C work, do **not** jump straight from user prompt to production code.

## Stage 1: Upstream Intent, Constraints & Conversion Brief

Extract only decisions the prompt left ambiguous and that materially change layout, tone, or conversion. Never stall on trivia you can propose cleanly.

Capture in a compact **Brief** (see [artifacts-and-rubrics.md](references/artifacts-and-rubrics.md)):
1. **Job & Primary Outcome:** What the user or visitor must understand and do (one primary action).
2. **Audience & Context:** Who arrives, what traffic/situation brings them, and their top objection or anxiety.
3. **Brand Personality & Emotional Target:** 3 concrete adjectives (never "modern, clean, sleek") and the visual vernacular of the domain.
4. **Hard Constraints:** Existing stack/styling system, brand rules, language/locale expansion (e.g., PT-BR), accessibility floor, performance/poly budget.
5. **Available Proof Inventory:** Only verifiable facts, testimonials, logos, or metrics supplied by the user or codebase.

> **Landing / Marketing Pages:** Load [landing-page-conversion.md](references/landing-page-conversion.md) now. Apply the 5-Second Above-the-Fold Test, traffic-temperature message match, conversion narrative arc, and **Strict Proof Honesty** (never invent metrics, logos, or testimonials; mark missing proof as `[NEED: ...]`).

## Stage 2: Divergent Concept Exploration

Load [anti-slop-guide.md](references/anti-slop-guide.md) before proposing directions.

Generate **3–5 orthogonal concepts** (3 for Track A, 4–5 for Track B/C) — never color swaps of the same layout:
- **Web/UI (Track A/B) — differ across ≥ 4 of 5 dimensions:**
  1. **Spatial Architecture & Grid** (editorial asymmetry, split workbench, vertical narrative, structured bento, open canvas)
  2. **Typographic Voice** (editorial serif + neutral sans, geometric grotesk, technical mono pairing, expressive display scale)
  3. **Surface & Light System** (warm paper light, crisp architectural light, tactile dark studio, high-contrast ink)
  4. **Visual Proof / Focal Bet** (live interactive widget, annotated product frame, before/after comparison, bespoke illustration/photo)
  5. **Pacing & Density** (high-whitespace narrative vs high-density precision tool)
- **Visual / 3D Assets (Track C) — differ across ≥ 3 of 5 asset dimensions:**
  1. **Silhouette & Proportion** (readable outline, stance/scale rhythm, focal exaggeration)
  2. **Materiality & Lighting** (surface finish, specular vs matte behavior, directional key/rim light)
  3. **Palette & Value Contrast** (figure-ground separation, accent restraint, dark/light backdrop contrast)
  4. **Detail Density & Target-Size Legibility** (micro-detail budget vs clarity at `16–48px` icon or game camera distance)
  5. **Stylistic Vernacular** (hand-inked editorial, geometric vector, tactile PBR, isometric technical)

For the leading 1–2 directions, run the **Anti-Slop Gate**:
- **AI-Slop Ban Check:** Reject default clichés (purple-blue hero glows, identical 3-card SaaS rows, eyebrow-dash-arrow chrome, generic copy) **unless explicitly required by the user brief or established brand tokens** — explicit brief/brand requirements always take precedence.
- **Logo Swap Test:** If replacing the logo and name still fits a generic SaaS template, discard or re-ground in the real subject matter.
- **One Hero Bet + Chanel Subtraction:** Pick one memorable focal element; keep surrounding chrome quiet and cut one unnecessary ornament.

### User Steering Checkpoint (High-Leverage Gate)
- **Interactive session (default):** Present the Divergent Concept Matrix + recommended pick (and Tier 1/2 visual exploration when cheap) once here, so the user steers **before** full implementation.
- **Autonomous / explicit "just build it" request:** State your chosen direction and rationale briefly, then proceed directly through the applicable stages for the chosen track (Stages 3–6 for UI/Web; turnaround/asset production and target-renderer verification for Track C).

## Stage 3: Visual Intermediate Artifacts

Establish a **visual source of truth** before writing production UI code using the highest tier available in your current environment:

- **Tier 1 — Image Generation / Design Canvas:** When an image tool (`image-generator` subagent, MCP image generator, or `superdesign`) is available, generate hero mockups, moodboards, style frames, or character turnaround sheets (front/side/back) using concrete layout, lighting, and material specs (template in [artifacts-and-rubrics.md](references/artifacts-and-rubrics.md)).
- **Tier 2 — Live HTML/CSS Style Tile + Hero Frame (Universal Coding-Agent Fallback):** When image generation is unavailable or when designing web UI directly, build a self-contained throwaway HTML/CSS artifact containing (a) a compact **Style Tile** (type hierarchy, palette contrast chips, surface/radius/border samples, primary/secondary buttons, input + error state) and (b) the **Above-the-Fold Hero Frame** at desktop (`1440×900`) and mobile (`390×844`). Render it in a real browser (`agent-browser`, Playwright, or preview tool) and inspect the PNG screenshots yourself.
- **Tier 3 — No Browser, No Image Gen:** Produce an explicit **Design Token Contract** plus Desktop & Mobile **ASCII Structural Wireframes** and a **State Matrix**. These artifacts become the Stage 5 visual source of truth, and Stage 6 must record verification as `PARTIAL` with unrendered checks listed explicitly.

Never treat pure prose ("clean modern hero with soft gradient") as a visual intermediate artifact.

## Stage 4: Design Contract & Specialized Production

Lock a concise **Design Contract** (template in [artifacts-and-rubrics.md](references/artifacts-and-rubrics.md)) before production coding:
- **Semantic Color Tokens** with verified WCAG AA foreground/background pairs
- **Type Scale & Measure** (`clamp()` display scale, body `≥16px`, max line length `≤75ch`)
- **Spacing, Grid, Radii & Elevation** (concentric `outer = inner + padding`, shadow vs structural border rules)
- **Motion Grammar** (max 1 orchestrated page-load moment or purposeful interaction feedback; explicit CSS transitions)
- **Specialized Asset Routing:** Generate bespoke illustrations, diagrams, product visuals, or 3D meshes (`MeshyAI` or project asset tools within target poly/size limits) **before** wiring final views — never ship placeholder gray boxes or emoji icons.

## Stage 5: Faithful Implementation

Load [ux-and-visual-craft.md](references/ux-and-visual-craft.md) and implement **faithfully** against the approved handoff packet (**Brief + Locked Design Contract + Stage 3 Visual Source of Truth [Tier 1/2 image/render, or Tier 3 token contract + ASCII wireframes + state matrix when no renderer exists] + Host Codebase Tokens**). Do not invent a new visual language or revert to generic defaults mid-build.

1. **Respect the Host Codebase:** Use the project's existing styling system (Tailwind, CSS Modules, vanilla CSS, tokens). Never introduce a second styling paradigm unless requested.
2. **No Silent Drift:** Keep the agreed typography, spacing rhythm, focal proof element, and layout geometry intact.
3. **Mandatory 6 UI States:** Implement Default, Hover/Focus-visible, Active (`scale(0.96)` where appropriate), Loading (CLS-safe skeleton/reserved space), Actionable Empty, and Constructive Error.
4. **Responsive & Accessibility Floor:** Support `390×844` mobile, `768×1024` tablet, and `1440×900` desktop with zero horizontal overflow, `≥44×44px` mobile hit targets, semantic landmarks, full keyboard focus, and `prefers-reduced-motion`.
5. **Real-Data & Locale Stress Test:** Test realistic long titles, PT-BR/expanded labels (+20–35% length), `tabular-nums`, and missing/slow image fallbacks.

## Stage 6: Closed-Loop Visual Verification & Fractal Polish

Never declare visual work finished by reading JSX or CSS alone.

1. **Capture Real Evidence:**
   - **Web / UI (Track A/B):** Render the built UI in a headless/real browser at desktop (`1440×900`) and mobile (`390×844`), plus key interactive states (menu/modal open with keyboard loop, form error, empty/loading if applicable), and inspect every screenshot visually. Check browser console/network errors and horizontal overflow (`scrollWidth <= innerWidth`).
   - **Visual / 3D Assets (Track C):** Inspect rendered outputs in the target surface or renderer—icon legibility at target display sizes on light/dark backgrounds, turnaround silhouette consistency, and target engine poly/rig/file-size constraints—marking web-only axes `N/A`.
2. **Score on the 5-Axis Critique Scorecard** ([artifacts-and-rubrics.md](references/artifacts-and-rubrics.md)):
   - Brand & Visual Distinctiveness (1–5)
   - Hierarchy & 5-Second Clarity / Conversion (1–5)
   - UX Ergonomics, States & Accessibility (1–5)
   - Layout, Responsive Reflow & Micro-Craft (1–5)
   - Cohesion & Anti-Slop Restraint (1–5)
3. **Fractal Loop (Target Only What Fails):**
   - **Pass gate (`PASS`):** **all applicable axes ≥ 4/5** and **zero `Critical` or `Major` defects**.
   - If any applicable axis scores `< 4` or any `Critical` or `Major` defect appears, mark `ITERATE`, decompose **only that failing section or component** back through Stages 2–5, fix, and re-verify.
   - Cap autonomous polish loops at **2–3 iterations**. If the cap is reached with any `Critical` or `Major` defect still open, mark **`BLOCKED`** and list the remaining open defects (never mark `PASS`). If the target browser/renderer is unavailable (including Tier 3 runs), mark **`PARTIAL`** and state every unverified check honestly.

## Companion Skill Routing

When installed in the environment, compose specialist skills by role instead of duplicating them:

| Concern | Companion Skill (if available) | Boundary |
| --- | --- | --- |
| Headline, offer framing & anti-AI-tell copy | `copywriting` | Handles conversion copy; this skill owns visual/UX structure |
| External canvas / multi-model variants | `superdesign` | Optional Tier 1 canvas & asset tool inside Stages 2–4 |
| Style/palette/font database lookup | `ui-ux-pro-max` | Optional inspiration data for Stage 2; never blindly override the brief |
| Modern HTML/CSS/DOM platform APIs | `modern-web-guidance` | Mandatory pre-check for native dialogs, popovers, forms, CWV, anchor/view transitions |
| Fine micro-interaction & surface polish | `make-interfaces-feel-better` | Deep polish checklist & review rubric aligned with Stage 5/6 |
| Aesthetics & studio-grade visual restraint | `frontend-design` | Reinforces subject-matter grounding & anti-cliché principles |
| URL-sourced web accessibility/UX audit | `web-design-guidelines` | Optional external guideline audit after implementation |
| Browser rendering & screenshot capture | `agent-browser` | Preferred CLI for Stage 3 Tier 2 and Stage 6 screenshot verification |

## Quick Pipeline Examples

- **Landing Page (Track B):** Audit repo → Conversion Brief → 4 divergent layouts + focal proof bets → HTML Style Tile + Desktop/Mobile Hero PNGs (steer once) → Design Contract → full build → `1440px` + `390px` screenshot critique.
- **Complex Component (Track A):** Brief (5 lines) → 3 interaction/visual bets → Stage 3 visual artifact (Tier 1/2, or Tier 3 fallback) → implement 6 states + a11y → screenshot & keyboard critique (or `PARTIAL` if no renderer).
- **3D / Character Asset (Track C):** Audience + style Brief → 4 visual directions → front/side/back turnaround sheet (`image-generator`) → 3D mesh/rig tool within engine poly budget → inspect turnaround fidelity.

## Non-Negotiable Rules & Workspace Hygiene

- **Truthful proof only:** Never fabricate statistics, review counts, client logos, or testimonials. Use `[NEED: ...]` placeholders or real codebase data.
- **Keep git clean:** Store throwaway Stage 2/3 HTML style tiles, exploration PNGs, or critique screenshots in `.design/<slug>/` (gitignored or removed before commit) unless the user asks to keep design artifacts in the repo.
- **No unrequested redesigns:** When modifying an existing app with a healthy design system, apply Track A or Skip — never rewrite unrelated brand tokens.
