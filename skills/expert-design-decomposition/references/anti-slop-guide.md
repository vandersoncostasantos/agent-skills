# Anti-Slop Guide & Concept Divergence

Use this reference in **Stage 2** (Concept Exploration) and **Stage 6** (Visual Audit) to kill generic AI defaults before they reach code.

## 1. The 6-Category AI-Slop Ban List

Unless the user brief or an established brand system explicitly requires one of these traits (explicit brief/brand rules always win), reject them on sight:

| Category | Generic AI Default (Ban) | Specific Replacement |
| --- | --- | --- |
| **Color & Surface** | Indigo/purple gradients on `#09090B`; warm-cream `#F4F1EA` + `#D97757` terracotta clone; random glassmorphism blur over busy orbs; tinted `#111` outlines on images | Ground palette in the subject's real materials (paper, clinical slate, workshop steel, botanical ink); maintain one dominant surface, one ink, one high-contrast CTA accent |
| **Layout & Composition** | Centered hero → 3 identical rounded cards → alternating 50/50 split → 3-tier pricing w/ "Most Popular" badge → gradient CTA banner | Vary rhythm across sections: asymmetric editorial lead, full-bleed product frame, structured data comparison, compact horizontal strip, or interactive demo |
| **Typography & Chrome** | Tracked-out `ALL CAPS` eyebrow above every H2; `WORD — subtitle` with spaced em-dash; `A · B · C` dot meta; trailing `→` on every button/link; `01 / 02 / 03` on non-sequential bullets; single accent-colored word inside every headline | Let scale, weight, and spacing carry hierarchy; reserve numbering strictly for real steps; use sentence case and crisp margins instead of decorative eyebrows |
| **Copy & Trust** | "Elevate your workflow", "Seamless", "Next-gen", "Unlock the power"; contrast clichés ("It's not X, it's Y"); fake testimonials ("Sarah K., CEO at TechFlow"), invented `99.9%` / `10x` stats | Name the concrete mechanism, audience, and measurable or verifiable outcome; use real user vocabulary; flag missing proof as `[NEED: ...]` |
| **Assets & Icons** | Unicode emojis (`🚀 ✨ 🔥`) as UI icons; generic Lucide icons inside pastel circles on every feature card; stock handshake photos; abstract 3D blobs with zero domain meaning | Single consistent SVG icon family (`currentColor`, weight-matched); annotated real UI, authentic photography, clean bespoke SVG diagrams, or purpose-built domain visuals |
| **Motion** | Fade-and-slide-up (`translateY(20px)`) on every section; spring bounce on routine clicks; `transition: all`; floating ambient loops competing with reading | At most 1 orchestrated entrance moment; crisp interruptible state feedback (`≤180ms`, `ease-out`); respect `prefers-reduced-motion` |

---

## 2. Divergence Rules (Stage 2)

A valid set of Stage 2 concepts must be **structurally different**, not 4 skins on the same prototype.

### Web / UI (Track A/B) — Differ across ≥ 4 of 5 axes
1. **Spatial Architecture:** e.g., asymmetric 12-col editorial grid vs. split-pane interactive workbench vs. single-column long-form manifesto vs. compact dense grid.
2. **Typographic Voice:** e.g., authoritative humanist serif + crisp sans vs. condensed technical grotesk + tabular mono vs. geometric display + neutral sans.
3. **Surface & Light Polarity:** e.g., warm architectural paper light vs. studio dark charcoal (with deliberate color temperature) vs. crisp high-contrast ink-on-white with hairline dividers.
4. **Visual Proof / Focal Bet:** e.g., live interactive mini-tool in the hero vs. annotated real UI frame vs. concrete before/after split vs. tactile product macro visual.
5. **Pacing & Information Density:** e.g., generous breathing room with 1 statement per viewport vs. information-rich technical spec sheet.

### Visual / 3D Assets (Track C) — Differ across ≥ 3 of 5 axes
1. **Silhouette & Proportion:** distinctive recognizable outline, scale rhythm, and focal exaggeration.
2. **Materiality & Lighting:** surface finish (matte ink, brushed metal, ceramic, painterly texture) and directional key/rim lighting.
3. **Palette & Value Contrast:** figure-ground separation and contrast legibility against light and dark target backdrops.
4. **Detail Density & Target-Size Legibility:** fine detail vs simplification for `16–48px` icons or target engine camera distance.
5. **Stylistic Vernacular:** hand-inked editorial, geometric vector, tactile PBR, or isometric technical.

---

## 3. Domain-Grounded Visual Archetypes (Starting Lenses, Not Templates)

Choose an archetype rooted in the user's real world, then adapt it to the specific brand:

| Domain / Subject | Natural Visual Vernacular | Characteristic Focal Bet |
| --- | --- | --- |
| **Developer Tool / API / Infra** | Crisp monospaced rhythm, real terminal/diff/trace surfaces, minimal marketing fluff, precise 1px structural rules | Live runnable snippet, request/response inspector, or crisp architecture trace |
| **B2B SaaS / Operations** | Calm clarity, high-legibility tables/workflows, unambiguous status hierarchy, grounded neutral palette | Interactive workflow preview showing real before/after operational time saved |
| **Editorial / Research / Media** | Deliberate reading measure (`60–68ch`), expressive typographic scale, generous paper-like margins, disciplined rule lines | Lead visual essay opener or pull-quote + primary source visual |
| **Healthcare / Clinics / Local Service** | Warm human trust, effortless booking/WhatsApp path, crystal-clear hours/location/credentials, high readability | Real clinic/practitioner photography or grounded care journey + instant booking card |
| **Commerce / Physical Product** | Material texture, macro product photography, tactile pricing/variant selector, calm checkout ergonomics | High-resolution product focal showcase with honest spec & variant switcher |
| **Analytics / Internal Workbench** | Compact `tabular-nums`, keyboard efficiency, dense spatial grids, unmistakable semantic status colors | High-signal KPI + live filterable data workspace above the fold |

---

## 4. The Two Litmus Tests

Run both before approving a direction in Stage 2:

1. **The Logo Swap Test:**
   Cover the brand name and logo. Ask: *"Could a completely unrelated AI startup drop their logo onto this exact layout and headline and ship it unchanged?"*
   - If **yes**, the concept failed. Identify what is specific to *this* product's mechanism, audience, material, or proof and rebuild the hero around that truth.

2. **One Hero Bet + Chanel Subtraction Rule:**
   - **One Hero Bet:** Pick **one** bold, memorable signature choice (the hero interaction, an asymmetric editorial typographic scale, a domain-specific diagram, or a dramatic material contrast). Keep everything else calm so the eye knows where to land.
   - **Chanel Subtraction:** Before finalizing the design spec, remove at least **one** decorative accessory (an eyebrow badge, a secondary gradient, a redundant pill tag, an extra border, or an unnecessary card wrapper) and confirm clarity *increases*.
