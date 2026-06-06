---
description: "Design quality canon for 2026 — accessibility, performance, visual aesthetic, component architecture."
applyTo: "**/*.{tsx,jsx,ts,js,vue,svelte,html,css,scss}"
---

# Design Quality Canon — 2026

This file is the **quality bar**. The stack canon (`design-stack-2026.instructions.md`) tells agents *what to use*. This file tells them *how to make it outstanding*.

A design that ships without meeting ALL FOUR pillars below is incomplete:
1. **Accessibility** (WCAG 2.2 AA minimum)
2. **Performance** (Core Web Vitals 2026 budget)
3. **Aesthetic** (2026 visual canon)
4. **Architecture** (component & state discipline)

---

## 0. Override clause — these are intelligent defaults, not laws

This canon is the professional default. Agents MAY deviate when ANY of the following apply:

- The user explicitly requests a different stack, aesthetic, or trade-off.
- The project is a prototype, spike, or POC with a lifetime ≤ 1 week.
- The existing codebase makes a rule infeasible without a full refactor.
- The aesthetic intent (brutalist, retro, art piece, intentional ugliness) requires breaking the canon.
- A specific platform/framework outside this canon's scope is in use (SwiftUI, Compose, Svelte, Vue, etc.) — adapt the *spirit* of the rules, not the letter.
- WCAG 2.2 AA, security, and "no hardcoded secrets" are NEVER overridable. Everything else is.

**When deviating, state which rule is being overridden and why in ONE sentence.** Example: *"Skipping Storybook stories — this is a 1-day prototype per user request."*

The goal is professional defaults with informed deviation, not blind compliance.

---

## 1. Accessibility — WCAG 2.2 AA minimum, AAA where cheap

### Hard rules
- **Contrast**: text ≥ 4.5:1, large text/UI ≥ 3:1. Verify via OKLCH lightness math, not eyeballing.
- **Focus visible** on every interactive element. Never `outline: none` without a replacement. Use `:focus-visible` not `:focus`.
- **Keyboard**: every flow completable without a mouse. Tab order matches visual order. Trap focus in modals (Radix handles this).
- **Touch targets**: ≥ 44×44 CSS px (WCAG 2.2 SC 2.5.8). Mobile actions ≥ 48×48.
- **Motion**: respect `prefers-reduced-motion`. Provide non-motion fallback for every animation.
- **Forms**: labels always (no placeholder-as-label). Errors announced via `aria-live="polite"`. Associate via `aria-describedby`.
- **Images**: meaningful `alt`, decorative = `alt=""`. Never `alt="image"`.
- **Headings**: one `<h1>` per page, no skipping levels.
- **Landmarks**: `<header>`, `<nav>`, `<main>`, `<footer>`. Every page.
- **Color is never the only signal** — pair with icon, text, or pattern.

### ARIA discipline
- **First rule of ARIA: don't use ARIA.** Native HTML > ARIA. `<button>` not `<div role="button">`.
- Follow **ARIA Authoring Practices Guide (APG)** patterns exactly. Don't invent.
- Live regions: `aria-live="polite"` for non-urgent, `assertive` only for true urgency.

### Tooling (mandatory in CI)
- `axe-core` / `@axe-core/playwright` — automated checks
- `eslint-plugin-jsx-a11y` — lint-time
- Storybook `@storybook/addon-a11y` — per-component
- Manual: keyboard pass, screen reader pass (NVDA on Win, VoiceOver on Mac), 200% zoom test
- `pa11y-ci` for full-site crawls

### Open-source repos
- `dequelabs/axe-core` — testing engine
- `WICG/aria-practices` (W3C APG) — pattern reference
- `adobe/react-aria` & `adobe/react-spectrum` — best-in-class accessible primitives
- `tailwindlabs/headlessui` — accessible unstyled
- `radix-ui/primitives` — accessible unstyled (DEFAULT)

---

## 2. Performance — Core Web Vitals 2026 budget

### Hard targets (p75, mobile, slow 4G)
| Metric | Budget | Notes |
|---|---|---|
| **LCP** (Largest Contentful Paint) | < 2.5s | Hero image/text must be priority-loaded. |
| **INP** (Interaction to Next Paint) | < 200ms | Replaced FID in 2024. Hardest 2026 metric. |
| **CLS** (Cumulative Layout Shift) | < 0.1 | Reserve space for images/ads/embeds. |
| **TTFB** | < 800ms | Use edge runtime / RSC streaming. |
| **JS bundle (initial)** | < 170 KB gz | Per route. |
| **CSS** | < 50 KB gz | Tailwind v4 + purge handles this. |

### Image strategy
- **Formats**: AVIF first, WebP fallback, never JPG/PNG in prod.
- `next/image` or `<img>` with `srcset` + `sizes`. Always `width`/`height` to prevent CLS.
- Above-fold: `priority` / `fetchpriority="high"` / `loading="eager"`.
- Below-fold: `loading="lazy"` + `decoding="async"`.

### Font strategy
- **Variable fonts only** in 2026 (Inter Variable, Geist, JetBrains Mono Variable).
- `font-display: swap`. Self-host via `next/font` (zero layout shift, auto-subset).
- Preload critical font: `<link rel="preload" as="font" crossorigin>`.
- Subset to used glyphs (`next/font` does this; otherwise `glyphhanger`).

### JS / runtime
- **RSC by default.** `"use client"` only at interactive leaves.
- Code-split heavy deps with `next/dynamic({ ssr: false })`.
- Defer third-party scripts: `next/script strategy="lazyOnload"`.
- Avoid hydration of static content — use `<Suspense>` + RSC.
- Tree-shake icons: `lucide-react` per-icon imports, never `import * as Icons`.

### CSS / rendering
- `content-visibility: auto` for below-fold sections.
- `will-change` only when animating, remove after.
- Animate `transform` and `opacity` only — never `top/left/width/height`.
- Use `view-transitions API` for route changes (2026 standard).

### Tooling
- **Lighthouse CI** in PR checks (fail under thresholds).
- **`web-vitals`** lib for RUM → ship to Vercel Analytics / PostHog / Sentry.
- **`@next/bundle-analyzer`** for bundle audits.
- **Unlighthouse** for full-site Lighthouse crawls.
- **Calibre** or **SpeedCurve** for ongoing monitoring (commercial).

### Open-source repos
- `GoogleChrome/web-vitals` — RUM measurement
- `GoogleChrome/lighthouse` & `GoogleChrome/lighthouse-ci`
- `unlighthouse/unlighthouse` — site-wide Lighthouse
- `vercel/next.js` — RSC, streaming, `next/image`, `next/font`

---

## 3. Aesthetic — 2026 visual canon

### Color
- **OKLCH everywhere.** Tailwind v4 native. Wider gamut, perceptually uniform — predictable lightness math for accessible contrast.
- **Three-tier tokens** (already in stack canon): primitive → semantic → component.
- **Light + dark from day one.** Not an afterthought.
- **Brand color = ONE accent.** Everything else is neutral. Resist palette sprawl.
- **Surfaces use elevation tokens** (`surface-1`, `surface-2`, `surface-3`), not arbitrary grays.

### Typography
- **Variable fonts only.** Inter Variable / Geist / JetBrains Mono Variable.
- **Modular scale**, ratio 1.2 (compact) or 1.25 (spacious). 8 sizes minimum.
- **Fluid type**: `clamp(min, preferred-with-vw, max)` for responsive without breakpoints.
- **Line-height token** per size (tighter for display, looser for body).
- **OpenType features on**: `font-feature-settings: "ss01", "cv11", "calt"` for Inter.
- **Letter-spacing**: tighter for display (-0.02em), default for body, looser for ALL CAPS (+0.05em).
- **Display sizes** can be huge (clamp to 8-12rem) — 2026 editorial trend.

### Layout & space
- **4px base grid.** Tokens: `space-1` (4) → `space-24` (96).
- **Container queries** (`@container`) over media queries for component responsiveness.
- **CSS subgrid** for aligned nested grids.
- **Bento grids** for dashboards (asymmetric tile layouts).
- **Editorial asymmetry** for landing pages (no center-everything).
- **Generous whitespace.** When in doubt, more.

### Surfaces & depth
- **Glassmorphism done right**: `backdrop-filter: blur(20px) saturate(180%)` + 6-12% bg opacity + 1px inner border. Always provide `@supports not (backdrop-filter)` fallback.
- **Soft shadows**: layered (2-3 shadows stacked), low opacity (0.05-0.10), large blur. Not the hard `0 1px 2px black`.
- **Borders**: 1px, often `color-mix(in oklch, currentColor 10%, transparent)`.
- **Aurora / mesh gradients**: SVG or CSS `radial-gradient` stacks, never raster.
- **Noise overlay**: 3-5% opacity SVG turbulence, subtle texture.
- **Avoid**: heavy neumorphism (dated), hard drop shadows, gradients with > 3 stops.

### Motion
- **Every interactive element responds.** Hover, press, focus — all distinct.
- **Springs > eases** for natural motion (Motion / react-spring).
- **Duration tokens**: `fast` 150ms, `base` 250ms, `slow` 400ms. Never bake numbers in.
- **Easing tokens**: `standard` (cubic-bezier(0.2, 0, 0, 1)), `decelerate`, `accelerate`, `emphasized`.
- **Stagger lists** (50-80ms between items) for entrance.
- **Layout animations** via Motion's `layout` prop or View Transitions API.
- **Scroll-driven animations**: CSS `scroll-timeline` (2026 supported) or Motion's `useScroll`.
- **Always honor `prefers-reduced-motion`** — disable transforms, keep opacity.

### Iconography & illustration
- **One icon family per project.** `lucide-react` is DEFAULT.
- **Stroke width matches type weight** (1.5-2px for body-weight UI).
- **Animated illustrations**: Rive (preferred, vector + state machine) or Lottie.
- **Custom illustrations**: SVG with token-driven colors.

### Icon decision tree (mandatory — follow in order, stop at first match)

When the user asks for "an icon", "a custom icon", "logo", or any pictographic asset, the agent MUST walk this tree and announce which step it landed on. Do NOT jump to AI image generation — it's the wrong format for production UI.

**Step 1 — Lucide first (99% of cases).**
- Check `lucide-react` (1,500+ icons). If a match exists, use it.
- Tree-shakeable per-icon import: `import { Sparkles } from "lucide-react"`.
- Stroke width: match type weight (1.5 for body, 2 for emphasis).
- Color: `currentColor` only. Never hardcode.

**Step 2 — Iconify (covers 200,000+ icons across 150+ sets).**
- If Lucide doesn't have it, use `@iconify/react` with on-demand loading or `@iconify/tools` for build-time inlining.
- Sets to know: `mdi`, `tabler`, `phosphor`, `radix-icons`, `simple-icons` (brand logos), `solar`, `heroicons`, `carbon`.
- Brand/company logos: ALWAYS via `simple-icons` set, never copy from a website.

**Step 3 — Hand-written SVG (custom marks only).**
- For project logo, mascot, or unique visual identity.
- Required attributes: `viewBox="0 0 24 24"`, `fill="none"` or `fill="currentColor"`, `stroke="currentColor"`, `strokeWidth` token, `aria-hidden="true"` (decorative) OR `role="img" aria-label="..."` (meaningful).
- Optimize via `svgo` before commit. Round path coords to 2 decimals.
- Wrap in a React component, accept `className` and `size` props.
- Reference token colors via `currentColor` and CSS `color` — never inline hex.

**Step 4 — Animated icons / illustrations → Rive (preferred) or Lottie.**
- Rive (`rive-app/rive-react`): vector + state machines, smaller files, interactive states. DEFAULT for animated UI illustrations in 2026.
- Lottie (`LottieFiles/lottie-react`): use only when assets already exist in Lottie format.
- NEVER ship animated GIFs. NEVER ship MP4 for icons.

**Step 5 — Generative artwork (last resort, only if user explicitly asks for AI-generated art).**
- Tools: `recraft.ai` (vector-aware), Midjourney, OpenAI gpt-image-1 (raster), then `vectorizer.ai` or `svgcode` to convert to SVG.
- Output MUST be processed: `svgo` optimization → manual cleanup → token color refactor → Rive import if animated.
- Raster output is BANNED in production. If a generation produces PNG/JPG, the agent MUST vectorize it before integrating.

### Hard rules for icons
1. **Vector only in production.** No PNG/JPG icons. Ever.
2. **`currentColor` always.** No hardcoded hex on stroke or fill.
3. **One family per project.** Don't mix Lucide + Phosphor + Material in one app.
4. **Decorative icons get `aria-hidden="true"`.** Meaningful icons get `role="img"` + `aria-label`.
5. **Stroke width is a token**, not a magic number.
6. **Optimize with `svgo`** before commit (drop metadata, round coords, merge paths).
7. **Tree-shake.** Per-icon imports for Lucide. Iconify on-demand. Never bundle the entire icon set.
8. **Brand logos**: use `simple-icons` (Iconify set) when available. Respect trademark guidelines.
9. **Sizes are tokens**: `icon-sm` (16), `icon-md` (20), `icon-lg` (24), `icon-xl` (32). Never `width="17.5"`.
10. **Animated icons via Rive.** Lottie only for legacy assets.

### Open-source repos (icons & illustration)
- `lucide-icons/lucide` — DEFAULT icon set
- `iconify/iconify` — universal icon framework, 200k+ icons
- `simple-icons/simple-icons` — brand/company logos (via Iconify)
- `phosphor-icons/react` — alternative family
- `tabler/tabler-icons` — alternative family
- `radix-ui/icons` — Radix-style minimal set
- `rive-app/rive-react` — animated vector + state machines (DEFAULT for animation)
- `LottieFiles/lottie-react` — Lottie player
- `svg/svgo` — optimizer (mandatory in CI)
- `pankod/svgr` — SVG → React component CLI
- `iconify/tools` — build-time icon inlining
- `pnowy/svgcode` & `vectorizer-ai` — raster → vector (last resort)
- `pmndrs/lamina` — programmatic shaders (for advanced animated illustrations)

### "What outstanding looks like" — 2026 reference patterns
- **Bento dashboards** (Linear, Vercel, Apple)
- **Aurora hero gradients** (Vercel, Stripe, OpenAI)
- **Floating command palette** (`cmdk`) on every app
- **Animated number tickers** for metrics
- **Skeleton loaders** that match exact final layout
- **View Transitions** for route changes (no flicker)
- **Optimistic UI** for every action
- **Progressive disclosure** — never show everything at once

### Open-source repos (aesthetic)
- `lucide-icons/lucide` — icons (DEFAULT)
- `phosphor-icons/react`
- `iconify/iconify` — universal icon framework
- `rive-app/rive-react` — animated illustrations
- `pacocoursey/cmdk` — command palette (DEFAULT)
- `vercel/geist-ui` & `vercel/geist-font`
- `rsms/inter` — Inter Variable font
- `vercel/geist-font` — Geist Variable
- `argyleink/open-props` — design tokens as CSS vars (alternative to Tailwind)
- `mvasilkov/rough` & `rough-stuff/rough-notation` — hand-drawn aesthetic
- `pmndrs/leva` — design tweakable controls
- `theatre-js/theatre` — animation tooling

---

## 4. Component & state architecture

### Component rules (React 19 / Next.js 15)
- **RSC by default.** Make components Server Components unless they need:
  - Browser APIs (`window`, `document`)
  - State (`useState`, `useReducer`)
  - Effects (`useEffect`, `useLayoutEffect`)
  - Event handlers (`onClick`, etc.)
  - Then `"use client"` — and put it as deep in the tree as possible.
- **Compound components > prop explosions.** `<Card><Card.Header>...` not `<Card headerTitle="..." headerIcon={...}>`.
- **Variants via `cva`** (class-variance-authority) + `tailwind-merge` (`cn` helper). shadcn standard.
- **Slot pattern**: Radix `asChild` for composability.
- **Forwarded refs** on every interactive component (or React 19 `ref` as prop).
- **Polymorphic `as` prop** when sensible (or just `asChild`).
- **Props minimalism**: max ~7 props per component. More = compose.
- **No prop drilling > 2 levels.** Use context, composition, or RSC.

### State management hierarchy (use in this order)
1. **URL state** — `nuqs` (DEFAULT) or search params. Shareable, back-button works.
2. **Server state** — TanStack Query (Pages) / RSC + Server Actions (App Router). React 19 `use()` for promises.
3. **Local state** — `useState` / `useReducer`.
4. **Global** — only as last resort. `zustand` (DEFAULT) or `jotai`. **No Redux for new code.**

### Forms & validation
- `react-hook-form` + `zod` (via `@hookform/resolvers/zod`). DEFAULT.
- React 19 `useActionState` + Server Actions for server-validated forms.
- `useOptimistic` for instant UI feedback.
- Inline field-level validation. Never alerts. Errors below input, `aria-describedby`.
- Disable submit only when form is invalid AND user has touched it.

### Required states for every component
Every component spec must define:
1. **Default**
2. **Hover**
3. **Focus-visible**
4. **Active / pressed**
5. **Disabled**
6. **Loading** (skeleton, not spinner, except for actions < 1s)
7. **Empty** (illustration + helpful CTA)
8. **Error** (recovery path, not just "something went wrong")
9. **Success** (confirmation, often optimistic)

### Open-source repos (architecture)
- `colinhacks/zod` — schema validation (DEFAULT)
- `react-hook-form/react-hook-form`
- `TanStack/query` — server state
- `pmndrs/zustand` — global state
- `pmndrs/jotai` — atomic state
- `47ng/nuqs` — URL state for Next.js
- `joe-bell/cva` — class variance authority
- `dcastil/tailwind-merge`

---

## 5. Storybook + visual testing (mandatory for component libraries)

- **Storybook 8+** for every shared component.
- Stories cover all 9 states above.
- **Chromatic** for visual regression (commercial; or `lost-pixel` open-source).
- **Playwright component tests** for interaction.
- **`@storybook/addon-a11y`** axe checks per story.
- Stories ARE the documentation — no separate docs site.

### Open-source repos
- `storybookjs/storybook`
- `lost-pixel/lost-pixel` — OSS visual regression
- `microsoft/playwright`

---

## 6. AI-native UI patterns (2026 baseline)

If the app uses LLMs/agents, expect these:
- **Streaming text** with shimmer cursor (Vercel AI SDK `useChat` / `streamText`).
- **Generative UI** — server streams components, not just text (RSC + `streamUI`).
- **Suggestion chips** below input.
- **Command palette** (`cmdk`) on `Cmd/Ctrl+K`.
- **Tool-call UI** — show what the agent is doing (collapsed by default).
- **Artifacts panel** — Claude/Cursor-style side panel for code/canvas output.
- **Citations** — every claim links to source.

### Open-source repos
- `vercel/ai` — AI SDK (DEFAULT)
- `pacocoursey/cmdk` — command palette
- `microsoft/markitdown` — content rendering

---

## 7. i18n & RTL

- `next-intl` (DEFAULT for Next.js) or Lingui.
- **Logical CSS properties only**: `padding-inline-start`, `margin-block`, `inset-inline`. Never `padding-left`.
- `dir="rtl"` smoke-tested from day one.
- Date/number/currency via `Intl` API, never string templates.
- Pluralization via ICU MessageFormat.

### Open-source repos
- `amannn/next-intl`
- `lingui/js-lingui`
- `formatjs/formatjs`

---

## 8. Reference taste — what agents should "study" before designing

When asked for "outstanding" or "award-winning" UI, agents should mentally reference:

**Product UI (utility apps):**
- Linear, Vercel, Stripe, Arc, Raycast, Figma, Notion, Cursor, Height, Pitch

**Landing pages / marketing:**
- Awwwards.com winners, Godly.website, Httpster, Land-book, Lapa.ninja, SiteInspire

**Mobile patterns:**
- Mobbin, UI Sources, Apple HIG showcase

**Design principles:**
- *Refactoring UI* (Adam Wathan / Steve Schoger) — single best UI book
- Material 3 Expressive guidelines
- Apple HIG 2025
- Vercel Design (geist.vercel.app)

---

## Hard rules summary (the non-negotiables)

1. **WCAG 2.2 AA or it doesn't ship.**
2. **CWV budget green or it doesn't ship.**
3. **Light + dark + reduced-motion from day one.**
4. **No hardcoded colors / spacings / durations.** Tokens only.
5. **RSC-first. `"use client"` is a leaf, not a default.**
6. **Every component defines all 9 states** (default → success).
7. **Every interactive element has hover, focus-visible, active, disabled.**
8. **Variable fonts only. Self-hosted.**
9. **OKLCH for color, container queries for layout.**
10. **Storybook stories are the contract.** No story = component doesn't exist.

---

## Anti-pattern blocklist (NEVER ship these)

These patterns are banned by default. The override clause does NOT apply to dark patterns or a11y violations.

### UX anti-patterns
- ❌ Modal with no Esc key / no close button / no backdrop click to close.
- ❌ Toast as the *only* feedback for an error (must also be inline near the source).
- ❌ Infinite scroll without "back to top" or pagination fallback.
- ❌ Scroll-jacking (overriding native scroll speed/direction on regular pages).
- ❌ Autoplay video/audio with sound.
- ❌ Cookie/consent banner that blocks all content with no "reject all" at top level.
- ❌ Popup/intercom chat that opens automatically before the user does anything.
- ❌ Newsletter modal in the first 30 seconds of a visit.
- ❌ "Are you sure?" confirm on non-destructive actions (just provide undo instead).
- ❌ Disabled buttons with no explanation of why.
- ❌ Forms that lose user input on validation error.
- ❌ Search-as-you-type with no debounce (network spam).

### A11y anti-patterns
- ❌ Placeholder used as the only label.
- ❌ `outline: none` without a focus replacement.
- ❌ Color as the only signal (red field = error needs an icon and text too).
- ❌ Click-only interactions (no keyboard equivalent).
- ❌ Carousel/slider with no pause control or reduced-motion respect.
- ❌ `<div onClick>` instead of `<button>`.
- ❌ Headings used for visual sizing (skipping levels).
- ❌ `alt="image"` or `alt="icon"`. Decorative = `alt=""`.
- ❌ Skip links missing on pages with nav.
- ❌ Focus traps in modals not implemented (Radix handles this — use it).

### Visual anti-patterns
- ❌ Hard `0 1px 2px black` shadows (use layered soft shadows).
- ❌ Pure black (#000) text on pure white — use OKLCH near-blacks for less harsh contrast.
- ❌ Gradients with > 3 stops (muddy).
- ❌ Heavy neumorphism (dated, low-contrast, a11y nightmare).
- ❌ Centered everything on landing pages (editorial asymmetry > center-stack).
- ❌ Stock photos of people in suits shaking hands.
- ❌ Generic AI-generated illustrations as hero art.
- ❌ Icons with mismatched stroke widths in the same view.
- ❌ More than ONE accent color.

### Performance anti-patterns
- ❌ PNG/JPG icons (vector only).
- ❌ Unoptimized hero images > 200KB.
- ❌ `import * as Icons from "lucide-react"` (use per-icon imports).
- ❌ Loading entire icon libraries (`@heroicons/react/24/outline/*` star imports).
- ❌ Animating `width`, `height`, `top`, `left` (use `transform`).
- ❌ Third-party scripts loaded synchronously above the fold.
- ❌ Custom font with `font-display: block` (causes FOIT).
- ❌ `useEffect` for data fetching when an RSC + `fetch` would do.
- ❌ Hydrating static content (use RSC).

### Dark patterns (NEVER, no override)
- ❌ Pre-checked opt-in for marketing/data sharing.
- ❌ Hidden or multi-step unsubscribe flow.
- ❌ "Roach motel" — easy to sign up, hard to cancel.
- ❌ Confirmshaming ("No thanks, I hate saving money").
- ❌ Misleading button hierarchy (Cancel styled as primary, Delete styled as secondary on a delete confirm).
- ❌ Fake urgency / countdown timers / "12 people viewing this".
- ❌ Sneaking items into cart.
- ❌ Privacy-hostile defaults.
