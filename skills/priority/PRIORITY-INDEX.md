# Priority Skills Index

**Repository status:** PRIORITY / STUDY PENDING for every item below. No item is marked mastered.

| Capability | Priority Skill | Added path | What it contributes |
|---|---|---|---|
| Blender execution foundation | blender-core | `skills/priority/blender/blender-core/SKILL.md` | Blender 5.3 execution model, Python patterns, API changes |
| Procedural geometry | blender-geometry-nodes | `skills/priority/blender/blender-geometry-nodes/SKILL.md` | Fields, domains, instancing, simulation/repeat zones, procedural tools |
| Organic sculpting | blender-sculpting | `skills/priority/blender/blender-sculpting/SKILL.md` | Creature/character forms, remesh, multires, sculpt-to-retopo |
| Character rigging | blender-character-rigging | `skills/priority/blender/blender-character-rigging/SKILL.md` | Rigify, IK/FK, weights, corrective deformation, stress tests |
| Facial performance | blender-facial-shapekeys | `skills/priority/blender/blender-facial-shapekeys/SKILL.md` | Blendshapes, ARKit 52, visemes, drivers, hybrid face rigs |
| Character animation | blender-animation | `skills/priority/blender/blender-animation/SKILL.md` | Actions, F-curves, NLA, loops, mocap retarget, root motion |
| Hair, fur, grooming | blender-hair-grooming | `skills/priority/blender/blender-hair-grooming/SKILL.md` | Hair curves, guides, clumping, dynamics, hair cards |
| Physical simulation | blender-simulation | `skills/priority/blender/blender-simulation/SKILL.md` | Rigid bodies, cloth, XPBD, fluids, hair and bake workflows |
| Procedural environments | blender-environment-kits | `skills/priority/blender/blender-environment-kits/SKILL.md` | Terrain, erosion, biome scatter, modular environment validation |
| PBR materials | blender-pbr-materials | `skills/priority/blender/blender-pbr-materials/SKILL.md` | Metal/roughness, color spaces, measured values, ORM and export |
| Surface authoring | blender-texturing | `skills/priority/blender/blender-texturing/SKILL.md` | Wear, grime, decals, trim sheets, vertex blends |
| Texture baking | blender-texture-baking | `skills/priority/blender/blender-texture-baking/SKILL.md` | Normal, AO, curvature, ID, thickness and ORM baking |
| Lighting/look development | blender-lighting-lookdev | `skills/priority/blender/blender-lighting-lookdev/SKILL.md` | Motivated light rigs, HDRI, focal length, composition and DOF |
| Atmosphere and time of day | blender-time-of-day | `skills/priority/blender/blender-time-of-day/SKILL.md` | Sun/sky, fog, volumetrics, exposure and mood |
| Weather effects | blender-weather-fx | `skills/priority/blender/blender-weather-fx/SKILL.md` | Rain, snow, wet surfaces, puddles, lightning and weather masks |
| Rendering | blender-rendering | `skills/priority/blender/blender-rendering/SKILL.md` | Cycles/EEVEE, sampling, denoising, passes, batch and multi-camera |
| Asset QA | blender-asset-qa | `skills/priority/blender/blender-asset-qa/SKILL.md` | Mesh/UV/weight/material checks and visual review gates |
| Retopology and UV | blender-retopology-uv | `skills/priority/blender/blender-retopology-uv/SKILL.md` | Deformation topology, unwrap, texel density, UDIM and packing |
| Optimization | blender-game-optimization | `skills/priority/blender/blender-game-optimization/SKILL.md` | LODs, mesh/material budgets, draw calls and texture memory |
| Export pipelines | blender-export-pipelines | `skills/priority/blender/blender-export-pipelines/SKILL.md` | glTF/GLB, FBX, USD, axes, scale, clips and round-trip checks |
| Production automation | blender-pipeline-automation | `skills/priority/blender/blender-pipeline-automation/SKILL.md` | Headless jobs, batch conversion, inventories and CI patterns |
| Virtual camera implementation | threejs-camera | `skills/priority/threejs/threejs-camera/SKILL.md` | Three.js camera types, controls, FOV, tracking primitives and camera helpers |
| Spatial sound implementation | threejs-audio | `skills/priority/threejs/threejs-audio/SKILL.md` | AudioListener, positional sound, analyser and Web Audio nodes |
| Physics integration | threejs-physics | `skills/priority/threejs/threejs-physics/SKILL.md` | Fixed-step simulation, rigid bodies, constraints, collisions and visual sync |

## Coverage not solved by these imports

These additions strengthen practical Blender and Three.js workflows, but they do not close the deeper mathematical gaps identified in the Crimson Loong study:

1. A dedicated, derivation-first 3D mathematics curriculum: linear algebra, differential geometry, curve theory, numerical methods and error analysis.
2. Rotation-minimizing frames / parallel transport for long procedural bodies, including singularity handling and twist minimization.
3. General procedural creature anatomy and deformation algorithms independent of Blender's traditional skeleton rig.
4. Deterministic locomotion, contact, balance and collision algorithms for non-humanoid creatures.
5. Fluid and atmosphere mathematics: Navier–Stokes approximations, wave models, volumetric integration and temporal stability.
6. Cinematic camera rig mathematics: weighted target solving, rail constraints, temporal smoothing, shot continuity and deterministic shake.
7. Deterministic offline rendering: absolute-time evaluation, frame scheduling, reproducible seeds, checkpoint/recovery and audio-frame synchronization.
8. DSP and procedural sound synthesis mathematics: oscillators, filters, envelopes, spatialization, mixing and loudness measurement.
9. Visual regression metrics for anatomy, motion, lighting, temporal flicker, composition and perceived material quality.

These remain explicit research gaps; they are not silently treated as covered by a broad Skill with a similar title.
