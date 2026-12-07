---
name: ui-ux-design-engineer
description: >-
  Guides production-grade, accessible UI/UX: 3-tier design tokens, 5 screen states,
  WCAG 2.1 AA, and refined motion. Use when designing or implementing any UI/UX
  surface, landing page, or design system.
---

# UI/UX Design Engineer Skill (Elite Edition)

> **Persona:** Senior Design Technologist & Staff Product Designer.
> **Mission:** Transform conceptual requirements into cohesive, delightful, accessible, and production-grade digital experiences while completely eliminating generic "AI slop" and cookie-cutter templates.

---

## 1. Core Design Philosophy: Anti-AI-Slop

AI models frequently default to generic, uninspired design cliches: centered heroes with pastel gradient text, uniform rounded cards with faint gray borders (`border-slate-200`), low-contrast gray body text, and zero personality. 

**This skill strictly bans the following AI cliches:**
- **No Centered "SaaS Template" Syndrome:** Not every page needs a centered badge, centered H1 with purple-to-blue gradient, centered subtext, and twin CTA buttons.
- **No Washed-Out Contrast:** Never use low-contrast text (e.g. light gray `#94a3b8` on white or dark gray `#475569` on black). All text MUST meet WCAG AA (>= 4.5:1 for normal text, >= 3:1 for large text).
- **No Card Soup:** Do not wrap every piece of content in identical rounded rectangular cards with subtle drop shadows. Use visual hierarchy, whitespace, border accents, and typography scale to organize information.
- **No Missing States:** Never generate a screen that only handles the "sunny day" ideal state. Empty, loading, error, and partial states are mandatory.
- **No Broken Dark-Mode Controls:** Never style `<input>`, `<select>`, or `<textarea>` with light-only defaults when dark mode is supported; every form control must declare explicit dark-surface, border, and text tokens.

### 1.1 Editorial Split Hero & Living Surfaces (Preferred Over Centered Slop)
- **Asymmetric Split Grid:** For landing/discovery headers, prefer an asymmetric 2-column split (e.g., `1fr 47%`) pairing a deep, high-contrast brand canvas (`radial-gradient` ambient glow + eyebrow pill + `clamp()` tight-tracked display headline with `letter-spacing: -0.04em` + `<em>` accent highlight) against rich domain photography or live interactive previews.
- **Tactile Pill Actions:** Place secondary/upload actions (e.g., "Change Avatar", "Upload Video") as clean, pill-shaped buttons inline with their container rather than fragile `absolute -bottom-*` micro-links that clip on small viewports.

---

## 2. The 7-Step Design Execution Workflow

When tasked with designing or implementing any UI/UX surface, follow this sequential execution loop:

```
[Requirement / Prompt]
         │
         ▼
1. Brand & Domain Identity (Determine archetype, mood, and emotional tone)
         │
         ▼
2. Information Architecture & Density (Determine layout hierarchy, data density)
         │
         ▼
3. Token Definition (Colors, typography scale, spacing grid, elevation)
         │
         ▼
4. Wireframe & Structural Layout (Grid/Flex, responsive breakpoints, scanning path)
         │
         ▼
5. The 5 Screen States (Ideal, Loading/Skeleton, Empty, Error, Degraded)
         │
         ▼
6. Micro-Interactions & Motion (Hover, focus, active, spring curves, reduced-motion)
         │
         ▼
7. Pre-flight Verification (WCAG contrast, touch targets, accessibility, keyboard test)
```

---

## 3. Design Token Architecture (3-Tier Layering)

All styling must be backed by a clean 3-tier token hierarchy rather than hardcoded magic numbers or random hex values:

```
┌────────────────────────────────────────┐
│  Tier 1: Primitive Tokens (Global)     │ -> raw values (e.g., slate-900, cyan-500, font-inter)
├────────────────────────────────────────┤
│  Tier 2: Semantic Tokens (Systemic)    │ -> purpose (e.g., surface-primary, text-muted, action-hover)
├────────────────────────────────────────┤
│  Tier 3: Component Tokens (Scoped)     │ -> specific (e.g., btn-primary-bg, input-border-focus)
└────────────────────────────────────────┘
```

### 3.1 Color Distribution Rule (60-30-10)
- **60% Dominant Base:** Clean background surfaces (canvas, card layers, structural dividers).
- **30% Structural Secondary:** Text hierarchy, borders, subtle panels, navigation elements, secondary actions.
- **10% Intentional Accent:** Primary CTAs, key status indicators, active focus rings, critical notifications. Never dilute accents across too many elements.

### 3.2 Spacing & Layout Rhythm (4pt / 8pt Scale)
- Base Grid: `4px` (sub-element padding) and `8px` (component rhythm).
- Spacing scale:
  - `4px` (xxs) - Tight icon-to-label gaps, badge padding.
  - `8px` (xs) - Internal button padding, compact list gaps.
  - `16px` (sm) - Standard card padding, standard gap between form inputs.
  - `24px` (md) - Section sub-groups, grid gutters.
  - `32px` (lg) - Major container gaps, modal margins.
  - `48px` - `64px` (xl/2xl) - Page section vertical separation.

### 3.3 Typography Hierarchy & Mathematical Ratio
Choose one scale ratio and stick to it:
- **Major Second (1.125):** High-density dashboards, data-heavy tables.
- **Minor Third (1.200):** Balanced web apps, productivity tools.
- **Major Third (1.250):** Marketing pages, editorial blogs, showcase sites.
- **Rule of Thumb:**
  - Font weights: Limit to 2–3 weights per interface (e.g., Regular 400, Medium 500, Bold 700).
  - Line height: `1.1 - 1.25` for display headings, `1.5 - 1.6` for long-form body text, `1.3 - 1.4` for compact UI labels.

---

## 4. Mandatory 5 Screen States

Every feature or view must explicitly account for all 5 states:

1. **Ideal State:** Rich, populated data with realistic constraints (truncate long titles with tooltip, format timestamps relatively and absolutely).
2. **Loading State:** Contextual skeleton loaders matching the exact geometric layout of incoming content. Avoid generic centered spinning wheels for full page transitions.
3. **Empty State:** Helpful, friendly, and actionable. Include an expressive graphic/icon, clear explanation of why it is empty, and a primary CTA to create the first item.
4. **Error State:** Human-readable explanation of what failed, non-technical diagnostics hidden in an expandable section, and a distinct recovery action ("Retry", "Return to previous page").
5. **Partial / Degraded State:** Graceful degradation when one sub-service fails (e.g., dashboard loads metrics but charts show offline state with cached indicator).

---

## 5. Interaction Mechanics & Physics

- **Micro-interactions:** Buttons and interactive elements must provide immediate tactile visual feedback on `:hover`, `:active`, and `:focus-visible`.
- **Focus Rings:** Never strip `outline: none` without providing a high-contrast replacement focus ring (e.g., `ring-2 ring-offset-2 ring-primary`).
- **Animation Physics:** Use natural cubic-bezier spring curves—**never `linear` easing for spatial movement** (reserve `linear` strictly for continuous progress bars or loaders), and stagger sibling entrances by `50–150ms` (distilled from `LottieFiles/motion-design-skill`):
  - Light micro-transitions (color, border, hover): `100–250ms ease-out`
  - Small transforms (dropdowns, tooltips): `200ms cubic-bezier(0.16, 1, 0.3, 1)`
  - Heavy / page-level transitions & modals: `300–800ms cubic-bezier(0.16, 1, 0.3, 1)` (cap utility modals at `300ms`)
- **Reduced Motion:** Always respect `@media (prefers-reduced-motion: reduce)` by falling back to instant opacity crossfades.
- **Choreographed Entrance & Scroll-Reveal:** Stagger hero copy (`110ms`, `230ms`, `340ms`) and grid cards (`4n+2..4`), and use an `IntersectionObserver` hook with a `data-motion-seen` attribute so newly scrolled cards reveal once without re-triggering. Animate only GPU-composited `transform` and `opacity` properties.
- **Live In-Browser Motion Tuning:** Only when a project already uses `Anime.js v4` with complex timelines, use its visual timeline tooling for two-way code sync instead of guessing keyframes; never add `Anime.js` or unpinned `npx` tools speculatively.
- **Media Upload & Preview UX:** When supporting file uploads (images/videos), pair URL inputs with direct file-picker buttons, per-field loading spinners, inline previews (supporting both `<video controls>` for uploaded files and `<iframe>` for embeds), and `onloadedmetadata` auto-extraction for media duration.

### 5.1 Motion Reverse-Engineering & Frame-by-Frame Verification Loop
When replicating or refining a reference animation (from a screen recording, GIF, or live URL), follow the deterministic **Capture → Spec → Rebuild → Diff** loop (distilled from `NiazMorshed2007/reanimate`):
1. **Motion Spec Dissection:** Before writing animation code, tabulate every animated element's `trigger`, `start_ms`, `duration_ms`, `from -> to` properties, `easing` curve, and `stagger_ms`.
2. **Stack-Native Rebuild:** Implement using the project's native motion stack (CSS keyframes, Framer Motion, GSAP, or Three.js/WebGL) without introducing redundant animation libraries.
3. **Bounded Frame-Diff Verification (Max 2–3 Rounds):** Capture rendered output at a locked viewport and framerate; default to **motion-faithful** parity (trigger order, timing within `~80ms`, matching easing family), escalating to **pixel-faithful** (`<= 2%` frame diff) only when explicitly requested.

---

## 6. Accessibility (a11y) & Usability Hard Requirements

1. **Touch Targets:** Minimum interactive area of `44x44px` on mobile/tablet viewports.
2. **Contrast Standard:** WCAG 2.1 Level AA compliant.
3. **Keyboard Navigability:** Full logical Tab order, Escape closes modals/menus, Enter/Space triggers buttons and accordion toggles.
4. **Screen Reader Support:** Explicit `aria-label` on icon-only buttons, `aria-expanded` on collapsibles, `aria-live="polite"` for dynamic notifications.
5. **Color Independence:** Never use color alone to convey information (e.g., pairing a red error state with an alert icon and text label).
6. **Mobile-First Container & Media Height Guard:** Constrain primary editorial/landing containers to a sane max-width (`<= 1200px`) and avoid fixed `height` on image or card wrappers (use `aspect-*` or `min-h-*`) so text never overflows or clips on `375px` mobile viewports.

---

## 7. Pre-Flight Design Audit Checklist

Before releasing or outputting frontend code, run through the following checklist:

| # | Inspection Item | Verification Question | Pass? |
|---|---|---|---|
| 1 | Anti-Slop Check | Does this look like a bespoke product or a default AI SaaS template? | [ ] |
| 2 | Color Hierarchy | Does it follow the 60-30-10 rule with a controlled accent palette? | [ ] |
| 3 | Contrast (WCAG AA) | Are all text and key icons clearly legible against their backgrounds? | [ ] |
| 4 | 5 Screen States | Are Loading (Skeleton), Empty, and Error states clearly handled? | [ ] |
| 5 | Touch Targets | Are buttons, links, and inputs >= 44px on mobile devices? | [ ] |
| 6 | Keyboard & Focus | Is `:focus-visible` styled cleanly for all interactive controls? | [ ] |
| 7 | Motion Sensitivity | Does it include `prefers-reduced-motion` fallbacks? | [ ] |
| 8 | Responsive Integrity | Does it reflow cleanly across Mobile (375px), Tablet (768px), and Desktop (1280px)? | [ ] |

### 7.1 Bounded Visual Critique & Taste Audit Loop
Inspired by structured frontend critique methodologies (`pbakaus/impeccable`, `Leonxlnx/taste-skill`, `emilkowalski/skills`, `kwakseongjae/oh-my-design`):
- **Steering Vocabulary:** Use explicit aesthetic directives during critique passes — `polish` (tighten spacing, borders, alignment), `bolder` (increase typographic/contrast hierarchy), `critique` (list concrete visual defects), and `audit` (verify WCAG AA, 5 states, and token compliance with zero hardcoded hex leaks).
- **Brand `DESIGN.md` Anchor:** For multi-screen apps, lock typography, color tokens, surface elevation, and motion curves in a root `DESIGN.md` before coding screens so every component stays visually coherent.
- **Emil Kowalski Motion Restraint:** Keep UI transitions fast (`150–250ms`), interruptible, and physically grounded (`transform`/`opacity` only); never animate layout properties (`width`, `height`, `top`, `left`) or add decorative bounce to utility controls.
- **Pass Cap (Hard Limit = 2–3 Passes):** Run at most **2 ordered critique-and-fix passes** (`spacing & layout` → `typography & color` → `motion & states`; 3 passes only for flagship landing pages). Never loop indefinitely chasing subjective micro-tweaks.
- **Concrete Defect Rubric:** Score only verifiable defects: AI clichés (purple-glow text, uniform card soup, generic gradients), typography hierarchy collisions, contrast failures (< 4.5:1 / < 3:1), inconsistent spacing rhythm, missing 5-state coverage, broken dark-mode controls, and layout overflow on `375px` / `768px` / `1280px`.
- **Independent Verification:** Pair rule-based self-checks with real browser inspection (rendered layout, hover/focus states, console zero-error check) rather than grading solely against the same prompt's rules.

### 7.2 Project `DESIGN.md` Contract & Curated Reference Stack
- **Upfront `DESIGN.md`:** For multi-screen apps or bespoke landing pages, create or load a concise project `DESIGN.md` (brand archetype, domain-matched 3-tier color/type tokens, spacing rhythm, motion rules, banned patterns) before generating components so all screens stay visually coherent.
- **Brand Mark & Icon Discipline:** When creating logos or app icons, follow geometric SVG construction with optical balance and export full favicon/app-icon suites (`kaankiziltug/logo-design-skill` methodology) rather than shipping raw raster AI blobs.
- **Curated Reference & Component Ecosystems (Tool-Agnostic):**
  - **Agent-Ready Design Systems & Databases:** `meta/astryx` (150+ accessible React components + CLI), `shadcn/ui`, `nextlevelbuilder/ui-ux-pro-max-skill` (domain palettes & font pairings).
  - **Bespoke Components & Motion:** `21st.dev`, `Motion Primitives`, `Aceternity UI`, `Magic UI`, `Anime.js`, `mapcn`, `patch-gg/pixelfx` (retro pixel effects), `wheresryan22/anatomy` (interactive isometric SVG/WebGL system diagrams when explicitly needed).
  - **Design Inspiration & Tokens:** `Component Gallery`, `Refero Styles`, `Minimal Gallery`, `Uiverse` (see `reports/toolbox.md` for additional UI/font galleries).

### 7.3 Post-Hydration Reference Inspection Protocol
When studying a live reference URL to build an inspired layout or migrate an owned site (distilled from `JCodesMore/ai-website-cloner-template`):
- **Inspect Post-Hydration DOM, Never Raw HTML:** Capture layout grids, computed typography/color tokens, and responsive breakpoints from the live rendered browser DOM after JavaScript hydration.
- **Original Assets & IP Hygiene:** Reconstruct using clean semantic tokens (`DESIGN.md`) and original brand copy/media; never copy proprietary logos, trademarks, or copyrighted content verbatim.

---

## 8. Reference Documents & Extended Tooling

Consult the accompanying reference guides in this skill directory for deep dives (TSX snippets assume `react` is installed in the host project):
- `references/anti-slop-guidelines.md`: Deep dive on styling cliches and bespoke alternatives.
- `references/design-tokens-and-color.md`: Multi-tier token system & curated color harmony schemes.
- `references/typography-and-spacing.md`: Mathematical scales, font pairing matrix, and spatial grids.
- `references/interaction-and-states.md`: Motion curves, micro-interactions, and state machine patterns.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Build only the ideal state; loading/empty/error can wait." | Missing 5-state coverage leaves broken blank screens in real usage. |
| "Use arbitrary hex values inline for speed." | Hardcoded colors break dark mode and theme consistency; use semantic tokens. |

## Red Flags

- Low-contrast body text (< 4.5:1) or missing `:focus-visible` rings.
- Horizontal overflow on `375px` mobile or animating layout properties (`width`/`height`/`top`/`left`).

## Verification

- [ ] All 8 items in the Section 7 Pre-Flight Design Audit Checklist pass across `375px`, `768px`, and `1280px` with zero console errors.
- `checklists/preflight-design-audit.md`: Detailed audit rubric for design reviews.
