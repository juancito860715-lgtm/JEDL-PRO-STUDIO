---
id: pixijs-engine-reference
version: 1.0.0
domains: [pixijs, 2d-rendering, 2.5d, sprites, animation, webgl, performance]
source: curated-from-official-skill
---

# PixiJS v8 — JEDL reference Skill

**Use only when a PixiJS adapter is explicitly in scope.** This Skill is reference guidance, not a runtime dependency or permission to install packages. It is curated from the official PixiJS Skill, pinned at `pixijs/pixijs-skills@93784384269b1d8677fb2ae166c81d750cba4281`, MIT.

## Role boundary

- Use PixiJS for 2D sprites, cutout/puppet layers, typography, particles, masks and 2.5D compositing.
- Do not treat PixiJS 2D as a full 3D character engine. The separate `@pixi/3d` extension is a distinct candidate; its 0.1.0 benchmark entry is not sufficient evidence to make it JEDL's primary 3D runtime.
- Preserve StoryScript and CameraTrack as the canonical time source. PixiJS is an adapter that evaluates scene state at requested absolute timeline time.
- For 2.5D, explicitly define layer depth, occlusion, parallax ratios, camera limits, alpha/premultiplication and shadow composition.

## Version and initialization

- Target PixiJS v8 APIs only unless a separately reviewed compatibility adapter is approved.
- Construct `new Application()`, then `await app.init(options)`; do not rely on constructor options. Do not access renderer, canvas or screen before initialization resolves.
- Feature-detect the actual renderer and browser capabilities. The production baseline is WebGL/WebGL2. The upstream guidance currently labels WebGPU as experimental/maturing and Canvas renderer as experimental or unavailable in the stable v8 documentation; do not make either a required path.
- Pin the exact package version in a future adapter manifest. Do not use `latest` or infer API signatures from older v7 tutorials.

## Assets, sprites and animation

- Load assets through `Assets.load` before constructing sprites from cached URLs or frame aliases. A missing texture may otherwise silently render nothing or throw.
- Prefer atlases/spritesheets for repeated animation frames; validate atlas resolution metadata and frame names.
- `AnimatedSprite.animationSpeed` for texture arrays is frames per 60 Hz ticker unit: use authored FPS divided by 60 (for example, 12 fps maps to 0.2), not the raw FPS.
- For deterministic StoryScript seeking, disable implicit shared-ticker ownership where needed and set the displayed frame from absolute timeline time. Do not accumulate animation by wall-clock delta when the same frame must be reproducible after seeking.
- After swapping `textures`, explicitly restart playback if using playback mode. Validate the first, middle and final frame of each clip.

## Performance and lifecycle

- Profile before optimizing. Batch compatible sprites and graphics; avoid alternating incompatible draw types when it breaks batching.
- Use spritesheets, appropriately sized textures, culling only when the scene is GPU-bound, and explicit texture/resource disposal.
- Avoid clearing and rebuilding complex Graphics geometry every frame; animate transforms or cache stable content.
- Test texture memory, draw calls, frame-time distribution, resize, context loss and cleanup on the actual target devices. Do not extrapolate from desktop FPS.
- Keep one owner for Application lifecycle, assets, ticker callbacks and teardown; remove listeners and destroy only resources owned by the adapter.

## Required JEDL checks

- Same deterministic fixture and camera path across repeated runs.
- Correct alpha, premultiplication, depth ordering and parallax for 2.5D.
- Sprite atlas/frame lookup and all animation boundaries.
- No missing assets, console errors, stale ticker callbacks or GPU-resource leaks.
- Capture representative frames and compare against approved references; CI compilation alone is not visual QA.

## Focus references

- Official PixiJS Skill source: https://github.com/pixijs/pixijs-skills/tree/93784384269b1d8677fb2ae166c81d750cba4281/skills/pixijs
- Rendering backend guidance: https://pixijs.com/guides/components/renderers/
- Performance guidance: https://pixijs.com/8.x/guides/concepts/performance-tips
- Asset loading and spritesheets: https://pixijs.com/guides/components/assets/
- AnimatedSprite API: https://pixijs.download/release/docs/scene.AnimatedSprite.html

## Non-goals

This Skill does not add PixiJS to package.json, create a renderer, generate character assets, encode MP4, or prove iOS/Android performance.
