# Implementation roadmap

## Hito 1 — Architecture and contracts
Product architecture, engine-neutral boundaries, StoryScript schema and mobile risk model. **Merged.**

## Hito 2 — Project core and scene system
Project lifecycle, migrations, asset registry, strict parser, deterministic timeline and scene graph. **Merged.**

## Hito 3 — Technology inventory
Compare 2D/2.5D/3D, procedural motion, DCC, rigging, mocap, audio, editing, VFX, encoding, mobile and optional AI; record license/cost/offline constraints. **Merged.**

## Hito 4 — Capability spikes and visual consistency (in progress)
- Support code-first, reference-image-first and hybrid authoring.
- Maintain a project Visual Bible with persistent identity/style/environment anchors, image provenance and per-shot inheritance.
- Require approved overrides for locked visual changes.
- Compare PixiJS 2D, PlayCanvas vs Three.js vs Babylon.js 3D and Motion Canvas using role-appropriate, identical fixtures. Official PixiJS and PlayCanvas reference Skills are pinned in `skills/imported/`; they do not install runtime packages.
- Use the same authored GLB, textures, camera, light, timebase and seed for renderer comparisons.
- Distinguish reference images from actual rigged/renderable assets.
- Test reference-to-video only when model-specific multi-shot/reference support, rights, cost, privacy and hardware are documented.
- Measure deterministic seeking, visual continuity, mobile preview, memory and thermal effects.

**Exit:** Visual Bible tests pass; same authored character fixture compared across at least two renderers; physical-device evidence recorded before engine selection or mobile capability claims. This PR is the contract/fixture tranche only.

## Hito 5 — Character, animation and continuity
Canonical visual profiles, rigs, clips, IK, facial controls, visemes, mocap cleanup/retargeting and continuity checks.

## Hito 6 — Direction, timeline, audio and subtitles
Shot planning, cameras, transitions, dialogue/music/SFX tracks, subtitle timing, lip sync and audio QA.

## Hito 7 — Compositing, render and delivery
VFX/layers, render queue, quality tiers, recovery, encoders, social formats and independent file validation.

## Hito 8 — Mobile application and performance
Editor, galleries, timeline, preview, offline storage, device profiles and measured resource budgets.

## Hito 9 — End-to-end production validation
An original complete short, regression fixtures, asset/license manifest, CI and real-device playback/export proof.

Use one milestone branch and PR at a time. No direct main writes, force-pushes or history rewrites. Skills remain reference-only; no engine/model/service is integrated without explicit approval and license/cost/privacy review.


## Hito 5 — Render adapters and independent media pipeline
- Compile a renderer-neutral scene plan from StoryScript 0.1.0, Visual Bible 0.1.0, StylePackage 0.1.0 and CameraTrack 0.1.0.
- Implement PlayCanvas 3D and PixiJS 2D/2.5D adapters with injected host runtimes, offline asset resolvers, absolute-time seeking and explicit teardown ownership.
- Keep FFmpeg/ffprobe behind an independent argv-based process bridge and output validation contract.
- Keep Three.js and Babylon.js comparison-only; do not bundle duplicate 3D runtimes.
- Exit requires CI tests plus real GLB/frame capture and mobile device evidence before performance/visual acceptance. FFmpeg output acceptance requires a real file reopened and decode-scanned by ffprobe/ffmpeg.
