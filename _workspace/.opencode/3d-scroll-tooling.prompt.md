---
description: "Research and choose open-source 3D, WebGL, WebGPU, scroll, motion, shader, postprocessing, or GLTF tooling without ranking by stars"
---

# 3D, Scroll, Motion Tooling Research

Use this prompt when the user asks for the best 3D, scroll, motion, shader, postprocessing, GLTF, WebXR, or React Three Fiber tooling.

## Task

Research and recommend open-source tooling for: `${input:tooling_goal:What 3D, scroll, motion, or shader tooling do you need?}`

Target context: `${input:target_context:General research, or describe the project/stack}`

## Rules

1. Say whether this is general research or project-specific research before recommending anything.
2. Do not judge by stars, repo names, screenshots, or popularity alone.
3. Read README/docs content for every final recommendation.
4. Reject demo-only, portfolio-only, or abandoned repositories as primary dependencies.
5. Include license and maintenance caveats.
6. Prefer the existing framework and project architecture when the target context names a project.
7. If asked for "5, 5", return five fit-based picks per relevant category and explain the category boundaries.

## Evaluation Dimensions

- Correctness: Does the tool solve the actual need?
- Production readiness: Does it have docs, examples, releases, and maintenance?
- Fit: Does it match the project stack and expected user experience?
- Performance: Does it respect frame budget, bundle size, asset size, and mobile behavior?
- Accessibility: Does it preserve keyboard navigation, reduced motion, and native scroll where possible?
- Risk: License, WIP status, archived status, API churn, and ecosystem lock-in.

## Known Toolkit Baseline

- Core 3D: `mrdoob/three.js`, `BabylonJS/Babylon.js`, `playcanvas/engine`, `oframe/ogl`, `pixijs/pixijs`.
- React/R3F: `pmndrs/react-three-fiber`, `pmndrs/drei`, `pmndrs/react-three-rapier`, `pmndrs/react-postprocessing`, `pmndrs/gltfjsx`, `pmndrs/xr`.
- Scroll/motion: `darkroomengineering/lenis`, `greensock/GSAP`, `motiondivision/motion`, `locomotivemtl/locomotive-scroll`, `juliangarnier/anime`, `pmndrs/react-spring`, `pmndrs/use-gesture`.
- Asset/effects/workflow: `pmndrs/postprocessing`, `donmccurdy/glTF-Transform`, `martinlaxenaire/gpu-curtains`, `pmndrs/triplex`, `theatre-js/theatre`.
- Vue/Svelte alternatives: `Tresjs/tres`, `threlte/threlte`.

## Output Format

Return:

1. Scope: general or project-specific.
2. Short verdict.
3. Fit-based ranked list by category.
4. Evidence notes from README/docs.
5. Rejected or caveated tools.
6. Final stack recommendation.

If the user asks for instructions, prompts, or skills for each listed tool, use the local Tool Map plus authoritative upstream README/docs. No local `tool-profiles.md` is installed on this PC, so do not reference old-PC paths.
