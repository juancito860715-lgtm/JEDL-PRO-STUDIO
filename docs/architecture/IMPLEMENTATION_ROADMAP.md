# Implementation roadmap

This roadmap sequences the requested areas into reviewable milestones. It does not promise that every production mode can render locally on every phone; capability must be measured.

## Milestone 1 — Architecture and contracts (current)
- Product architecture and module ownership.
- Engine-neutral scene and adapter boundaries.
- StoryScript 0.1.0 JSON Schema and example.
- Technology inventory and proof-of-capability plan.
- Mobile capability model and risk register.

**Exit:** architecture reviewed; schema/fixtures validated; CI checks pass; no engine lock-in without evidence.

## Milestone 2 — Project core and scene system
- Project create/open/save/version and migrations.
- Asset registry with IDs, hashes, provenance and rights.
- Strict StoryScript parser and semantic validator.
- Deterministic event scheduler and scene graph.
- Positive/negative contract fixtures and diagnostics.

**Exit:** valid project loads deterministically; invalid IDs, references, time ranges and event conflicts are rejected with actionable errors.

## Milestone 3 — Engine capability spikes and 2D/2.5D/3D adapters
- Compare visual candidates using the same production brief.
- Select the first preview adapter only after evidence and license review.
- Support authored assets and real character models; primitive placeholders do not prove final character quality.
- Verify scene depth, transparency, camera, materials and animation.

**Exit:** selected adapters pass the same fixture and target-device preview checks; rejected candidates and reasons are recorded.

## Milestone 4 — Characters, animation and continuity
- Canonical character profile, visual bible and saved appearance.
- Rig profiles, skeleton conventions, clips, IK and animation blending.
- Facial controls and visemes.
- MediaPipe capture, mocap cleanup and retargeting as separately tested modules.
- Continuity checks for character, wardrobe, props, environment and screen direction.

**Exit:** a real rigged asset survives interchange; clips/facial controls work in a selected adapter; mocap has calibrated, consented test evidence.

## Milestone 5 — Direction, timeline, audio and subtitles
- Narrative beats to shot lists, cameras, lens intent and transitions.
- Multi-track timeline with dialogue, music, SFX, ambience and subtitle cues.
- Word/phoneme timing and lip-sync alignment.
- Reference-video analysis and original shot-plan workflow.
- Audio mix, loudness, clipping and sync validation.

**Exit:** a multi-shot animatic has stable timing, camera continuity, readable subtitles and synchronized audio.

## Milestone 6 — Compositing, render and delivery
- Compositing/VFX graph and layer ordering.
- Render queue, quality tiers, cancellation and recovery.
- Encode/mux adapters and landscape, portrait and square profiles.
- MP4 support only where the platform/toolchain is verified.
- Independent stream, frame, audio, subtitle and checksum validation.

**Exit:** a complete sample render is produced, reopened and validated on a declared target runtime; reports include tool versions and limitations.

## Milestone 7 — Mobile application and performance
- Responsive editor, galleries, timeline, preview and export screens.
- Offline project authoring and local asset management.
- iPhone and Android capability profiles and quality tiers.
- Memory, storage, thermal, battery and app-size measurements.
- Graceful proxy/fallback paths when a device cannot perform a requested render.

**Exit:** physical-device test records exist for supported device classes; unsupported jobs fail safely and explain why.

## Milestone 8 — End-to-end production validation
- A complete original short production using multiple modules.
- Regression fixtures for scene, character, audio, subtitles and export.
- Asset/license manifest and reproducible project package.
- CI plus real-device playback/export proof.
- Production-readiness review; unresolved constraints remain visible.

**Exit:** no readiness claim until mandatory tests and target-device evidence exist.

## Branch and release discipline

Use one milestone branch and PR at a time. Do not write directly to main, force-push or rewrite history. Keep each PR scoped, run GitHub Actions, review the diff and merge only after checks and review. This PR contains architecture and contract artifacts only; it does not introduce a runtime engine or install dependencies.
