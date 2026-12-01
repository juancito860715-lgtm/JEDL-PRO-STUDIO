# JEDL Engine Candidate Audit — 2026-11-30

## Scope and rule

This audit prioritizes established, open-source engines with public APIs, documented asset/animation pipelines, and independent performance evidence. A benchmark or successful demo is not proof of error-free operation in JEDL. No renderer is selected until the same production fixture passes contract, visual, timing, memory and target-device checks.

The baseline constraints remain: no subscription, credits, paid API, hosted GPU or mandatory external AI service; StoryScript, Visual Bible, StylePackage and CameraTrack remain engine-neutral; no arbitrary code execution from JSON; no direct writes to `main`.

## Candidate disposition

| Candidate | Appropriate JEDL role | Evidence reviewed | Current disposition |
|---|---|---|---|
| **PixiJS v8** | 2D sprites, cutout/puppet layers, 2.5D parallax, typography, particles and masks | Official PixiJS Skill and renderer/performance guidance; WebGL/WebGL2 documented as stable/recommended, WebGPU as experimental/maturing | Keep as 2D/2.5D shortlist. Do not treat PixiJS 2D as a 3D character engine. |
| **PlayCanvas Engine** | Browser 3D preview/render adapter: glTF 2.0, PBR, animation, cameras, lights, particles and asset compression | Official Engine documentation and official PlayCanvas Skills; independent WebGL2/WebGPU benchmarks | **Add to the primary 3D comparison shortlist.** Strong candidate, not yet the selected engine. |
| **Three.js** | Flexible 3D scene/runtime adapter with large ecosystem and GLTF support | Existing core Skill; official WebGLRenderer and WebGPURenderer documentation; independent benchmarks | Keep as primary 3D comparison candidate. Use WebGLRenderer/WebGL2 as the conservative target baseline; WebGPU remains optional. |
| **Babylon.js** | Full-featured 3D engine with animation, cameras, materials, audio, physics and WebGL/WebGPU | Official specifications, WebGL/WebGPU docs and scene-optimization guidance; independent benchmarks | Keep as primary 3D comparison candidate. Test bundle size, object-heavy CPU cost, startup and Safari behavior. |
| **Babylon Lite** | Specialized WebGPU-only 3D runtime | Included in the independent benchmark, where its small bundle and fast paths are offset by WebGPU-only support and specific culling limitations | Do not use as the iPhone iOS 18.4.1 baseline. Revisit only if the platform baseline changes. |
| **Motion Canvas** | Procedural 2D motion graphics, titles, diagrams and explanatory sequences | Official rendering docs; official FFmpeg exporter documentation calls the video exporter relatively new | Keep as a specialist motion-graphics candidate, not the core 3D/character engine. Its export path still needs independent validation. |
| **Blender** | Desktop DCC authoring for modeling, sculpting, rigging, animation, materials and GLB publishing | Existing approved Blender Skill and official glTF export workflow | Keep as an authoring pipeline, not a mobile runtime or assumed phone renderer. |
| **FFmpeg / ffprobe** | Independent media probe, decode, filter, encode, mux and delivery validation | Official licensing and media documentation | Keep as a replaceable delivery adapter. Exact build flags and codecs determine LGPL/GPL obligations; do not add a binary until a packaging/licensing plan is approved. |

## Independent benchmark evidence

### 1. Engine feature/performance suite

The project [endel/webgpu-webgl-benchmarks](https://github.com/endel/webgpu-webgl-benchmarks) compared three.js r187, PlayCanvas 2.24.1, Babylon.js 9.36.0, Babylon Lite 1.39.3 and PixiJS 3D 0.1.0 on an Apple M1 Pro using Chrome 155 and Safari 26. The report describes roughly 3,400 runs and three timing repeats per cell.

Relevant observations from its published results:
- PlayCanvas showed strong first-frame and lit/shadowed-scene results in that fixture.
- Three.js had the smallest mature download and broadest ecosystem in the report's interpretation.
- Babylon.js exposed the richest built-in feature set but had higher per-object/spawn/download costs in several tests.
- PixiJS 3D 0.1.0 showed strong batching in some scenarios, but the report explicitly identifies its limited feature set.
- The report warns that its measurements are from one machine; they cannot be generalized to the target iPhone.

Source: [benchmark method, results and caveats](https://github.com/endel/webgpu-webgl-benchmarks/blob/main/README.md#results).

### 2. Cross-device draw-call benchmark

The project [mvaligursky/web-engines-compare](https://github.com/mvaligursky/web-engines-compare) compared PlayCanvas 2.23.0, Three.js r186 and Babylon.js 9.29 on Apple M4 Max, Windows RTX 2070 and Android Pixel 8 Pro using Chrome 154. Its published CPU draw-call table gives PlayCanvas the lowest per-draw CPU time in the listed WebGL2 and WebGPU columns.

This isolates CPU-side submission cost with a controlled grid; it does not measure a complete cinematic scene, character animation quality, GPU-bound effects, battery, thermal stability, video export or iPhone 11 Pro Max performance.

Source: [benchmark method and results](https://github.com/mvaligursky/web-engines-compare#results).

## Why PlayCanvas is added

PlayCanvas has a first-party Engine and a separate first-party Skill collection. Its Engine documentation describes WebGL2 and WebGPU backends, glTF 2.0 loading, state-based animation, particles, PBR materials and compressed geometry/textures. The official Skills cover direct Engine lifecycle, conventions, GLB inspection, asset loading, animation binding, lighting, draw-call optimization and pixel verification.

This makes PlayCanvas a strong candidate to compare—not a proven final winner. Its official Skills are now curated and pinned under `skills/imported/playcanvas-engine/`.

## Skills decision

### Imported and approved as reference-only
- **PixiJS official Skills** — `pixijs/pixijs-skills@93784384269b1d8677fb2ae166c81d750cba4281`, MIT. Curated for PixiJS v8 2D/2.5D; no scripts, hooks, MCP server or runtime package copied.
- **PlayCanvas official Skills** — `playcanvas/skills@252866cbe3b0ce5061e62f8292c84e73a17c2560`, MIT. Curated for direct Engine, GLB/animation validation, lighting, profiling and pixel QA; no scripts, hooks, MCP server or runtime package copied.

Both source manifests include upstream SHA-256 evidence and exact pinned commits. CI checks the curated Skill file, source-manifest file, license notice and source metadata.

### Not imported
- **Babylon Toolkit agent package:** not the Babylon.js Engine itself; its published workflow introduces Unity/Blender and desktop toolchain assumptions. It is not a suitable drop-in Skill for this engine-neutral mobile-first repo.
- **Motion Canvas agent collection:** third-party collection with editor-control workflows; not required to evaluate the renderer. The exporter itself is documented as relatively new.
- **Extra Three.js community Skills:** the repository already has an approved audiovisual Three.js Skill and engine-neutral animation/rigging/QA Skills. The additional community collection would overlap; the official Three.js documentation and current local Skill are sufficient for the next comparison tranche.
- **Generic mega-catalogs:** not imported wholesale. Skills are admitted only when their exact source, license, scope and content are reviewed.

No standalone first-party Babylon.js Skill package was accepted in this audit. Babylon's official documentation remains the technical source until a suitable official Skill is verified.

## Required comparable fixture before engine selection

All 3D candidates must receive the same:
1. Authored, licensed GLB character with real skeleton, skin weights, at least two animation clips and facial morph targets where available.
2. Same environment, PBR textures, camera/lights, StylePackage, CameraTrack and fixed absolute timestamps.
3. Two interacting characters with movement, shot changes, dialogue/subtitle timing and audio cues.
4. Deterministic out-of-order frame seeking and repeatable screenshot captures.
5. Independent measurements: startup/time-to-first-frame, p50/p95 frame time, draw calls, memory, texture residency, shader warm-up, resize/context loss and teardown.
6. Export validation through a separate media pipeline; renderer screenshots do not count as MP4 proof.

PixiJS receives a separate 2D/2.5D fixture with spritesheets, puppet layers, parallax, masks, transparency and camera motion. Motion Canvas receives a motion-graphics fixture, not the 3D character benchmark.

## Device acceptance gates

The current physical targets include iPhone 11 Pro Max / iOS 18.4.1 and the previously identified Redmi Note 10 Android target. No candidate is yet proven on either device by this audit. Each target requires actual browser/app runtime captures, no console/runtime errors, successful GLB animation, stable seeking, memory/thermal observations and independent media decode checks.

**No claim of error-free operation, optimized target-device performance, or completed MP4 export is made here.** Those claims require the actual JEDL fixture, CI evidence, and physical-device results.
