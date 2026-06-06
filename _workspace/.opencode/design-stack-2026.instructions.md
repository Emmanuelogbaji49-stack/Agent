---
description: "Canonical modern UI / design-system stack for 2026."
applyTo: "**/*.{tsx,jsx,ts,js,vue,svelte,html,css,scss}"
---

# Modern UI / Design-System Stack — 2026 Canon

When the user asks for "modern", "2026", "trendy", "award-winning", "clean", or high-quality
UI/UX work, design agents MUST pick from this list. Do NOT invent libraries or default to
outdated stacks (Bootstrap, jQuery UI, Ant Design v4, classic MUI v4, etc.).

**Default stack unless user specifies otherwise:** Next.js 15 + shadcn-ui/ui + Tailwind v4.

### Override clause
These are intelligent defaults, not laws. Agents MAY deviate when:
- The user requests a different stack.
- The existing codebase already uses something else (don't force-rewrite).
- The platform is outside this canon (SwiftUI, Compose, Svelte, Vue, native mobile, game UI, embedded).
- Project is a prototype/spike (≤ 1 week lifetime) and a simpler stack fits.

When deviating, state which default is being overridden and why in one sentence.

---

## React / Next.js Component Libraries (high-star, 2026-relevant)

| Repo | Use For |
|---|---|
| `shadcn-ui/ui` | **DEFAULT.** Copy-paste, Tailwind + Radix. Owns your code. |
| `magicuidesign/magicui` | Animated shadcn-style components, marketing pages. |
| `aceternity/ui` | Motion-heavy landing components, eye candy. |
| `heroui-inc/heroui` (formerly nextui) | Tailwind-based, dark-mode-first. |
| `radix-ui/themes` | Clean, accessible, neutral aesthetic. |
| `mui/material-ui` v6 | Material 3 Expressive (2026 redesign). Enterprise. |
| `chakra-ui/chakra-ui` v3 | Built on Ark UI. |
| `tailwindlabs/tailwindcss` v4 | Foundation of modern UI in 2026. |

## Headless Primitives
- `radix-ui/primitives`
- `tailwindlabs/headlessui`
- `chakra-ui/ark` (framework-agnostic)
- `ariakit/ariakit`

## Animation & Motion (huge 2025-2026 trend)
- `framer/motion` (Motion v11) — **DEFAULT** for React animation.
- `pmndrs/react-spring`
- `gsap` (MIT) — award-style sites.
- `studio-freight/lenis` — **DEFAULT** smooth-scroll for 2026 landing pages.

## 3D / WebGL UI
- `pmndrs/react-three-fiber` + `pmndrs/drei`

## Dashboards / Charts / Starters
- `tremorlabs/tremor` — dashboards & charts.
- `shadcn-ui/taxonomy` — Next.js 15 reference app.
- `vercel/geist-ui` — Vercel design language.

## Mobile / Cross-Platform
- `tamagui/tamagui` — **DEFAULT** for cross-platform RN+web.
- `nativewind/nativewind` — Tailwind in React Native.
- `gorhom/react-native-bottom-sheet`

---

## Figma → Code & Design Tokens (2026)

Modern 2026 design workflow is **token-first**: design tokens are the single source of truth, authored in Figma (or JSON), validated against the W3C Design Tokens Community Group spec, and compiled to Tailwind v4 / CSS variables / iOS / Android.

### Token format & spec
- **W3C Design Tokens spec (DTCG)** — `design-tokens/community-group`. The canonical JSON format. Use it. Don't invent your own.
- File extension: `.tokens.json` or `.tokens`. Top-level groups for `color`, `spacing`, `typography`, `radius`, `shadow`, `motion`.
- Reference syntax: `{color.brand.500}`. Type with `$type`. Value with `$value`.

### Token tooling (high-star, 2026-relevant)
| Tool | Use For |
|---|---|
| `style-dictionary/style-dictionary` v4 | **DEFAULT** token compiler. JSON → CSS vars / Tailwind / iOS / Android / Compose. |
| `tokens-studio/figma-plugin` (Tokens Studio) | **DEFAULT** Figma plugin for authoring/syncing tokens to Git. |
| `terrazzo-app/terrazzo` (formerly cobalt-ui) | Modern DTCG-native compiler, faster than Style Dictionary for some cases. |
| `lukasoppermann/design-tokens` | Figma plugin export (lighter weight). |
| `theo` (Salesforce) | Legacy — only if already in use; prefer Style Dictionary. |

### Figma → Code bridges
- **Figma Variables (native, 2024+)** — primary surface for color/spacing/typography modes (light/dark/brand). Sync via Tokens Studio or REST API.
- `figma/code-connect` — official Figma → component code mapping (shadcn, MUI, etc.). Use for design-to-component handoff.
- **Figma Dev Mode + MCP** — agents should consume Figma via Dev Mode REST or the Figma MCP server, not screenshots.
- `builder.io/figma-html` / Visual Copilot — Figma frame → React/Tailwind code (use for prototyping, not production primitives).

### Token → Tailwind v4 pipeline (canonical)
1. Authoring: **Figma Variables** + **Tokens Studio** plugin.
2. Source of truth: `tokens/*.tokens.json` committed to Git (DTCG format).
3. Build: **Style Dictionary v4** transforms → outputs:
   - `tokens.css` (CSS custom properties for `:root` and `[data-theme="dark"]`)
   - Tailwind v4 `@theme` block (Tailwind v4 reads CSS vars natively — no JS config).
   - `tokens.swift` / `tokens.kt` for native apps.
4. Consumption: shadcn components reference `var(--color-*)`, never hardcoded hex.

### Rules for design agents
1. **Never hardcode color/spacing values.** Always reference a token (`var(--color-brand-500)` or Tailwind class backed by a token).
2. **Light + dark mode tokens are mandatory.** Define both from day one.
3. **Use Figma Variables, not deprecated Figma Styles**, for any new design system.
4. **Tokens are DTCG JSON.** Don't invent custom schemas.
5. **Tailwind v4 = CSS-first.** Configure tokens via `@theme` in CSS, not `tailwind.config.js`.
6. **Three-tier token model**: `primitive` (raw colors) → `semantic` (role: `brand`, `surface`, `text`) → `component` (e.g. `button-bg`). Components reference semantic only.
7. **Motion is a token too.** `duration.fast`, `easing.standard`. Don't bake durations into components.

---

## Stack Recommendations by Goal

| Goal | Stack |
|---|---|
| SaaS dashboard (2026 standard) | Next.js 15 + `shadcn-ui/ui` + Tailwind v4 + `tremor` + `framer/motion` |
| Award/landing site | `magicui` + `gsap` + `lenis` + `react-three-fiber` |
| Enterprise / Material | `mui` v6 (Material 3 Expressive) |
| Cross-platform | `tamagui` |
| Accessibility-first | shadcn-ui or `radix-ui/themes` |

---

## Rules for Design Agents

1. **Never invent component libraries.** Pick from this list.
2. **Always pair with Tailwind v4** unless the library is opinionated (MUI, Chakra).
3. **For landing pages, motion is expected, not optional** — include `framer/motion` + `lenis` by default.
4. **For accessibility, prefer Radix-based stacks** (`shadcn-ui`, `radix-ui/themes`).
5. **Dark mode first** — every modern 2026 site supports it out of the box.
6. **No deprecated libs** — do not suggest Bootstrap, jQuery UI, Material UI v4, Ant Design v4, or anything pre-2024 unless explicitly requested.
7. **Cite the repo** (e.g. `shadcn-ui/ui`) when recommending, so the user can verify.
