# Implementation roadmap

This roadmap sequences the complete audiovisual product into reviewable milestones. It does not promise that every production mode can render locally on every phone; capability must be measured.

## Hito 1 — Product architecture and contracts
- Product architecture and module ownership.
- Engine-neutral scene and adapter boundaries.
- StoryScript 0.1.0 JSON Schema and example.
- Mobile capability model and risk register.

**Exit:** architecture reviewed; schema/fixtures validated; no engine lock-in without evidence.

## Hito 2 — Project core and scene system
- Project create/open/save/version and migrations.
- Asset registry with IDs, hashes, provenance and rights.
- Strict StoryScript parser and semantic validator.
- Deterministic event scheduler and scene graph.
- Positive/negative contract fixtures and diagnostics.

**Exit:** valid project loads deterministically; invalid IDs, references, time ranges and event conflicts are rejected with actionable errors.

## Hito 3 — Technology inventory and architecture decision preparation
- Compare candidates across 2D, 2.5D, 3D, procedural animation, DCC, character rigging, mocap, audio, editing, compositing, video encoding, mobile and optional AI.
- Record exact license scope and separate code, model, asset, codec and service terms.
- Distinguish authoring, preview, capture/inference and final rendering.
- Define shared proof fixtures and measurable acceptance criteria.

**Exit:** evidence-backed candidate matrix and adapter contract merged; no engine selected by assumption. This is the current milestone.

## Hito 4 — Capability spikes and first adapter selection
- Run the same visual and timeline fixtures through the shortlisted candidates.
- Compare PixiJS for 2D; Three.js and Babylon.js for 3D; Motion Canvas for procedural motion; evaluate Godot only as an optional native alternative.
- Test authored GLB characters, not primitive stand-ins.
- Measure mobile preview, deterministic seeking, offline behavior, package size, memory and thermal effects.
- Select only the first adapter whose output, license and target-device evidence meet the acceptance gate.

**Exit:** reproducible CI proof plus physical-device test report; unsupported candidates and reasons recorded.

## Hito 5 — Character, animation and continuity
- Canonical character profile, visual bible and saved appearance.
- Rig profiles, skeleton conventions, clips, IK and animation blending.
- Facial controls and visemes.
- MediaPipe capture, mocap cleanup and retargeting as separately tested modules.
- Continuity checks for character, wardrobe, props, environment and screen direction.

**Exit:** real rigged asset survives interchange; clips/facial controls work in a selected adapter; mocap has calibrated, consented test evidence.

## Hito 6 — Direction, timeline, audio and subtitles
- Narrative beats to shot lists, cameras, lens intent and transitions.
- Multi-track timeline with dialogue, music, SFX, ambience and subtitle cues.
- Word/phoneme timing and lip-sync alignment.
- Reference-video analysis and original shot-plan workflow.
- Audio mix, loudness, clipping and sync validation.

**Exit:** multi-shot animatic has stable timing, camera continuity, readable subtitles and synchronized audio.

## Hito 7 — Compositing, render and delivery
- Compositing/VFX graph and layer ordering.
- Render queue, quality tiers, cancellation and recovery.
- Encode/mux adapters and landscape, portrait and square profiles.
- MP4 support only where platform/toolchain is verified.
- Independent stream, frame, audio, subtitle and checksum validation.

**Exit:** complete sample render is produced, reopened and validated on a declared target runtime; reports include tool versions and limitations.

## Hito 8 — Mobile application and performance
- Responsive editor, galleries, timeline, preview and export screens.
- Offline project authoring and local asset management.
- iPhone and Android capability profiles and quality tiers.
- Memory, storage, thermal, battery and app-size measurements.
- Graceful proxy/fallback paths when a device cannot perform a requested render.

**Exit:** physical-device test records exist for supported device classes; unsupported jobs fail safely and explain why.

## Hito 9 — End-to-end production validation
- A complete original short production using multiple modules.
- Regression fixtures for scene, character, audio, subtitles and export.
- Asset/license manifest and reproducible project package.
- CI plus real-device playback/export proof.
- Production-readiness review; unresolved constraints remain visible.

**Exit:** no readiness claim until mandatory tests and target-device evidence exist.

## Branch and release discipline

Use one milestone branch and PR at a time. Do not write directly to main, force-push or rewrite history. Keep each PR scoped, run GitHub Actions, review the diff and merge only after checks and review. Hito 3 changes architecture and governance documentation only; it does not add an engine, application UI or runtime dependency.
