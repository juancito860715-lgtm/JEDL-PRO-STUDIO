---
id: playcanvas-engine-reference
version: 1.0.0
domains: [playcanvas, 3d-rendering, gltf, character-animation, pbr, optimization, visual-qa]
source: curated-from-official-skill
---

# PlayCanvas Engine — JEDL reference Skill

**Use only when a PlayCanvas adapter is explicitly in scope.** This is reference guidance, not a runtime dependency or permission to install packages. It is curated from the official PlayCanvas Skills repository, pinned at `playcanvas/skills@252866cbe3b0ce5061e62f8292c84e73a17c2560`, MIT.

## Role boundary and version discipline

- Treat PlayCanvas as a serious browser 3D candidate, not a selected engine. Its open-source Engine supports WebGL 2 and WebGPU and loads glTF 2.0, but target-device behavior must still be proven.
- Read the exact installed `playcanvas` package version, lockfile, declarations and examples before using any API. Never assume a Skill's current upstream API matches a future pinned package.
- Keep StoryScript, Visual Bible, StylePackage and CameraTrack engine-neutral. The adapter translates those contracts; it does not redefine them.
- Keep one owner for Application lifecycle, asset registry, scene root, update callbacks, resize and teardown.

## Coordinate, camera and model conventions

- The official Engine convention is right-handed, +Y up, with -Z forward for cameras/lookAt. Imported glTF models may face +Z; inspect and record per-model yaw rather than guessing.
- Use world transforms on semantic roots and local transforms beneath parents. Do not scale skinned bones or rigid-body roots.
- Inspect every GLB before binding it: scene hierarchy, meshes, bounds, node names, skin joints, animation clips, channel targets, morph target names and required extensions.
- A model is not accepted as an animated character merely because it loads. Verify the actual rig, clips, morphs, scale, grounding and facing.

## glTF loading and animation

- Use the installed version's documented glTF container workflow and verify that the imported hierarchy is complete before attaching animation.
- Configure Draco, Meshopt or Basis/KTX2 decoders only when the exact asset requires those extensions; pin decoder files to the same Engine release and validate their availability offline.
- Attach the animation component to or above the complete skinned hierarchy. Resolve clip names and channel target paths from the actual GLB; never guess an "Idle" or "Walk" clip.
- Retarget only when source and destination node paths and skeleton semantics are compatible. Similar joint counts are not sufficient.
- Clamp authored blend parameters to the range supported by their state graph. Sample multiple joints at multiple absolute times; an active state or increasing state time alone does not prove visible motion.

## Lighting and visual quality

- Configure ambient/environment lighting, key/fill, shadows, exposure and tone mapping intentionally; defaults may produce flat or overly dark images.
- Validate PBR base color, roughness, metalness, normal maps, color space and texture resolution against the same approved reference frames.
- CameraTrack evaluation must be driven by absolute scene time. Do not use a frame-accumulating loop for deterministic seeking.
- Inspect silhouettes, camera framing, facial expression, transparency, shadows and continuity across adjacent shots. No primitive geometry may substitute for final character assets.

## Performance

- Measure before optimizing: draw-call count, CPU frame time, GPU frame time where available, texture memory, geometry, shader compilation, startup and resize costs.
- First remove hidden/disabled content from rendering, then batch compatible static geometry and instance repeated meshes only where semantics and animation allow.
- Treat instancing bounds and culling carefully; split large spatial groups when a single bounding volume is too broad.
- Reduce render resolution/pixel ratio only as a measured fill-rate optimization, not as an undocumented quality downgrade.
- Compare before/after screenshots or deterministic pixel captures for every visual optimization.
- WebGPU is optional and must be feature-detected. Keep a WebGL 2 path for the target browser; do not infer that WebGPU is faster for every scene.

## Required JEDL checks

- Same authored GLB, textures, camera, lighting, frame time and seed as the Three.js/Babylon comparison.
- Verify skeleton deformation, at least two animation clips, blend transitions and facial morphs where present.
- Seek directly to identical timestamps in non-sequential order and compare deterministic captures.
- No console errors, missing decoder, failed asset, frozen/T-pose animation or unowned resource leak.
- Record cold start, steady-state frame-time distribution, draw calls, memory, context loss and thermal behavior on the actual iPhone/Android target.
- Reopen and independently validate every exported video; a renderer screenshot is not an MP4 export.

## Source Skill set reviewed

Selected official guidance: `build-app`, `apply-conventions`, `inspect-glb`, `load-assets`, `configure-animation`, `light-scene`, `reduce-draw-calls`, and `verify-pixels`. The official repository also contains skills for React/Web Components and other features; they are not included in this JEDL curation.

## Official references

- Pinned Skills: https://github.com/playcanvas/skills/tree/252866cbe3b0ce5061e62f8292c84e73a17c2560/plugins/playcanvas/skills
- Engine: https://github.com/playcanvas/engine
- Engine manual: https://developer.playcanvas.com/user-manual/engine/
- glTF loading: https://developer.playcanvas.com/user-manual/asset-management/asset-handlers/glb/
- Animation: https://developer.playcanvas.com/user-manual/animation/
- Graphics and WebGL/WebGPU: https://developer.playcanvas.com/user-manual/graphics/

## Non-goals

This Skill does not install the Engine, run commands, download assets, add npm dependencies, create a native iOS renderer, or prove target-device performance.
