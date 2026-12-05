# High-Conversion Landing Page Architecture

Load this reference during **Stage 1** and **Stage 2** whenever designing a landing page, homepage, product launch page, pricing page, or lead-generation surface.

## 1. The 5-Second Above-the-Fold Test

In the first desktop (`1440×900`) and mobile (`390×844`) viewports, a first-time visitor must answer four questions within 5 seconds without scrolling:

1. **What is this?** Concrete category or mechanism — never a riddle or abstract slogan.
2. **Who is it for and what outcome do they get?** Specific transformation over vague adjectives.
3. **Why should I believe it?** Real visual proof (interactive demo, annotated product UI, real artifact sample, or authentic trust signal) visible immediately.
4. **What do I click next?** One unmistakable primary CTA (optionally paired with one quiet low-friction secondary path like "See live example").

---

## 2. Traffic-Temperature & Message-Match Calibration

Do not design one generic hero for every visitor state:

| Visitor Temperature | Landing Context | Hero & Page Strategy |
| --- | --- | --- |
| **Cold (Paid Social / Display)** | Low context, skeptical, scanning fast | Lead with the concrete pain/outcome they clicked on; keep copy short; prove the mechanism visually immediately; low-commitment CTA |
| **Problem-Aware (Search / Content)** | Actively comparing solutions | Match the search intent directly; show how this differs from the status quo (spreadsheets, agencies, manual ops); place comparison/objection handling early |
| **Warm / High-Intent (Referral / Direct / Pricing)** | Ready to evaluate fit and price | Fast path to interactive demo, transparent pricing/plan clarity, integration/compliance proof, and direct booking/trial CTA |

---

## 3. Visual Proof Hierarchy (Kill Abstract Hero Art)

On conversion pages, **proof beats decoration**:

1. **Best:** Interactive mini-product, live calculator, or clickable preview embedded right in the hero.
2. **Strong:** Crisp, annotated product screenshot / real output artifact showing the exact before→after mechanism at legible scale.
3. **Good:** Custom explanatory diagram illustrating how inputs become outcomes, or authentic photography of the real service/product in context.
4. **Ban:** Generic glowing gradients, abstract glass cards with fake numbers (`+420% growth`), or decorative 3D shapes unrelated to what is being sold.

---

## 4. Non-Templated Conversion Narrative Arc

Sequence the page as a persuasive argument — **one distinct job per section**, alternating visual density so the page never reads like stacked SaaS boxes:

1. **Hero (The Promise + Visual Proof):** Headline + concrete subhead + single primary CTA + visual proof + micro-reassurance.
2. **Immediate Trust Anchor (Real Only):** Verified client logos, review count + source, regulatory/security reality, or concrete sample output. *(Skip this band entirely if no real trust proof exists yet — never pad with fake badges.)*
3. **The Friction / Status Quo Diagnosis:** Name the exact costly failure mode of how they do it today in their own language.
4. **The Mechanism (How It Works, Visually):** Show 2–4 concrete steps or capabilities paired with real UI/process evidence — not abstract icon-in-circle cards.
5. **Proof Beside Claims:** Pair each major benefit claim with concrete evidence (metric, customer quote, example artifact, or live constraint/guarantee).
6. **Objection Dissolution Near Decision Points:** Answer "How long to migrate?", "What happens to my data?", "Is pricing locked?", or "Does this work for my team size?" right next to pricing or the final form — not buried only in a distant footer.
7. **Frictionless Decision Block:** Recap the core outcome, restate the CTA clearly, offer a low-friction fallback (e.g., WhatsApp / async demo / sample), and state real terms honestly.

---

## 5. Strict Proof Honesty Rule

**Never hallucinate social proof.** Fabricated numbers, fake customer names, or invented partner logos destroy user trust and create legal risk.

- Use only metrics, quotes, ratings, logos, and guarantees supplied in the user prompt, verified files, or live research.
- When conversion proof is missing during drafting/prototyping, render a clean structural slot or prompt note marked `[NEED: real testimonial / customer metric / partner logos]` instead of inventing `"10,000+ teams trust us"`.

---

## 6. CTA & Form Conversion Ergonomics

### CTA Construction
- **Formula:** `[Specific Action Verb] + [Tangible Outcome/Thing]`
  - Weak: `"Submit"`, `"Get Started"`, `"Learn More"`, `"Click Here"`
  - Strong: `"Book a 15-min Clinic Audit"`, `"Start 14-Day Free Trial"`, `"See Live Quote"`, `"Generate Your First Report"`
- **Action Consistency:** The button label, modal/page title, and confirmation state must use the exact same verb and noun.
- **Adjacent Friction Reducers:** Put 1 short honest line right beneath or beside the primary CTA resolving the top fear (e.g., `"No credit card required"`, `"Takes 2 minutes · Cancel anytime"`, `"Replies in < 10 min on WhatsApp"`).

### Forms & Mobile Conversion
- **Minimum viable fields:** Ask only what is needed to fulfill the next step. Defer optional segmentation to onboarding or step 2.
- **No placeholder-only labels:** Keep visible labels above fields and inline validation next to the offending input.
- **Mobile thumb-zone & local channels:** Ensure the primary CTA is reachable without awkward scrolling, never hidden under sticky cookie/chat widgets, and honors market expectations (e.g., direct WhatsApp or phone tap-to-call for Brazilian local businesses and services).

---

## 7. Scannability & Skim Test

Before Stage 6 sign-off, read **only the headlines, subheads, bold lead-ins, and CTAs** from top to bottom:
- Can a skimming buyer reconstruct the entire value proposition, mechanism, proof, and next action in 15 seconds?
- Does every section advance the buyer closer to confidence without repeating the previous section?
- Does the primary CTA have the clearest visual focal contrast in the viewport?
