---
description: "Use when: selecting open-source 3D, scroll, motion, and post-processing tooling for frontend work"
applyTo: "**/*.{html,css,js,jsx,ts,tsx,md,mdx,vue,svelte}"
---

# Open Source 3D and Motion Stack

Use this as the default reference when choosing open-source tooling for modern frontend motion, 3D scenes, and scroll effects.

## Preferred default stack

- `three` via `@react-three/fiber`
- `@react-three/drei`
- `lenis`
- `motion`
- `postprocessing`
- `14islands/r3f-scroll-rig` when DOM-scroll-to-canvas sync is required

## Core repos to prefer

- `mrdoob/three.js`
- `pmndrs/react-three-fiber`
- `pmndrs/drei`
- `pmndrs/postprocessing`
- `darkroomengineering/lenis`
- `motiondivision/motion`
- `14islands/r3f-scroll-rig`
- `pmndrs/uikit`

## Engine alternatives (use only when needed)

- `BabylonJS/Babylon.js`
- `playcanvas/engine`

## Selection rules

- Prefer the smallest tool that solves the problem.
- Do not add a full 3D engine if shader planes or DOM motion are enough.
- Keep first paint fast: lazy-load heavy 3D, reserve canvas space, provide static fallbacks.
- Respect `prefers-reduced-motion` and always provide non-motion paths.
- Prefer `transform` and `opacity` animation over layout-triggering properties.
- Validate keyboard, focus, touch target, and contrast behavior before shipping.
- Use MIT/compatible licenses unless user explicitly accepts stricter terms.

## Recommendation output format

When recommending tools, provide:

1. Project context and constraints
2. Shortlist compared by fit
3. Chosen stack and why
4. Risks and caveats (performance, a11y, maintenance, license)
