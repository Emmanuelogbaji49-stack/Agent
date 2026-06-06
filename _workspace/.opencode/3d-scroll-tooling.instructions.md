---
description: "Use when: choosing, researching, reviewing, or implementing 3D, WebGL, WebGPU, scroll effects, motion design, shaders, postprocessing, GLTF assets, React Three Fiber, Three.js, Babylon.js, Lenis, GSAP, Motion, Theatre.js, Triplex, or WebXR tooling"
applyTo: "**/*.{js,jsx,ts,tsx,html,css,md,mdx,vue,svelte}"
---

# 3D, Scroll, Motion Tooling

This guidance is general tooling guidance. Do not treat it as SnehFit-specific unless the active project explicitly asks for SnehFit or LevelFit work.

## Selection Rules

- Do not rank tools by stars, names, screenshots, or hype. Read the README, docs, examples, license notes, maintenance signals, and stated limitations before recommending a tool.
- Prefer the current project stack before adding a new renderer or animation framework. If the app already uses React, prefer the Three.js and React Three Fiber ecosystem. If the app uses Vue or Svelte, consider TresJS or Threlte instead of forcing React.
- Separate production libraries from portfolios, demos, starter experiments, and one-off landing pages. Demos can inspire implementation, but they are not primary dependencies.
- Choose the smallest tool that fully solves the problem. Do not add a full 3D engine when a shader plane, postprocessing pass, or DOM animation library is enough.
- Check accessibility and performance before shipping scroll effects: keyboard navigation, native scroll behavior where possible, reduced motion, resize behavior, mobile touch behavior, frame budget, and asset size.
- Treat licenses as part of the technical decision. Call out non-MIT or split-license tooling before recommending it.

## Tool Map

### Core Renderers and Engines

- `mrdoob/three.js`: default low-level 3D foundation for WebGL/WebGPU ecosystem work.
- `BabylonJS/Babylon.js`: full 3D engine for games, WebXR, visualizers, tools, and app-scale scenes.
- `playcanvas/engine`: real-time 3D/game engine option with editor-oriented ecosystem fit.
- `oframe/ogl`: minimal WebGL library for custom shader work and lower-level learning.
- `pixijs/pixijs`: 2D WebGL/WebGPU renderer for sprites, filters, masks, games, and interactive canvas UI.

### React and React Three Fiber

- `pmndrs/react-three-fiber`: React renderer for Three.js. Use as the base for React 3D scenes.
- `pmndrs/drei`: practical helper library for controls, loaders, environments, text, abstractions, and performance helpers.
- `pmndrs/react-three-rapier`: Rapier physics for R3F, including colliders, sensors, joints, events, and snapshots.
- `pmndrs/react-postprocessing`: postprocessing effects for R3F, powered by `pmndrs/postprocessing`.
- `pmndrs/gltfjsx`: GLTF-to-JSX workflow with transforms, compression, type generation, and auto-instancing.
- `pmndrs/xr`: WebXR integration for React Three Fiber.

### Scroll and Motion

- `darkroomengineering/lenis`: default smooth-scroll foundation when custom scroll is genuinely needed.
- `greensock/GSAP`: advanced animation and scroll choreography with ScrollTrigger and ScrollSmoother. Check GreenSock license terms.
- `motiondivision/motion`: best default for React component and layout motion.
- `locomotivemtl/locomotive-scroll`: higher-level scroll/parallax library built on Lenis v5.
- `juliangarnier/anime`: lightweight general JavaScript animation engine for CSS, SVG, DOM attributes, and JS objects.
- `pmndrs/react-spring`: spring-physics animation for React, React Native, React Three Fiber, Konva, and Zdog.
- `pmndrs/use-gesture`: mouse, touch, drag, pinch, wheel, hover, and scroll gesture binding.

### Effects, Assets, and Workflow

- `pmndrs/postprocessing`: high-performance postprocessing foundation for Three.js.
- `donmccurdy/glTF-Transform`: serious GLTF optimization and transformation pipeline for CLI and scripts.
- `martinlaxenaire/gpu-curtains`: WebGPU DOM-to-plane shader/media effects. Treat as WIP and check limitations.
- `pmndrs/triplex`: visual workspace for React and Three Fiber scenes, including VS Code workflow.
- `theatre-js/theatre`: timeline and motion-design editor for web/3D/SVG/microinteractions. Check public repo status and license split.

### Framework-Specific Alternatives

- `Tresjs/tres`: declarative Three.js for Vue.
- `threlte/threlte`: declarative, type-safe, reactive Three.js framework for Svelte, with Rapier, Theatre.js, XR, and GLTF packages.

## Cautions

- `pmndrs/lamina` is archived. Its README warns that the implementation is unreliable, unpredictable, slow, and needs a rewrite. Use it only as a reference for layered shader-material ideas, not as a current production default.
- `gpu-curtains` is promising for WebGPU DOM/media shader work, but its README marks it WIP and recommends Three.js or Babylon.js for more robust 3D engine needs.
- `theatre-js/theatre` is powerful, but the public repo notes 1.0 development moved private temporarily. Also check the Apache core and AGPL studio split.

## Recommendation Pattern

When asked for the best tooling, produce a fit-based recommendation with:

1. The project context and constraints.
2. The categories being compared.
3. The docs or README evidence used for each recommendation.
4. The chosen stack and why it beats the alternatives.
5. Caveats: license, maintenance, limitations, accessibility, performance, and bundle/runtime cost.

## Per-Tool Components

When asked to create instructions, prompts, or skills for the tools in this catalog, use this local Tool Map plus authoritative upstream README/docs. No local `tool-profiles.md` is installed on this PC, so do not reference old-PC paths.
