# JEDL-PRO-STUDIO

**A mobile-first audiovisual production studio with an engine-neutral narrative timeline.**

This repository is the single home of the product, source code as implementation begins, versioned production contracts, engineering documentation, governance and Skills reference library. Skills are design and review references; they are not automatically installed, executed or trusted as executable instructions.

## Product scope

JEDL-PRO-STUDIO is intended to cover the complete audiovisual workflow:
- narrative planning, scene direction, storyboards and shot lists;
- video-reference analysis and original shot-plan development;
- 2D, 2.5D, 3D and procedural animation;
- characters, rigs, facial animation, motion capture and retargeting;
- camera direction, editing, transitions and continuity;
- dialogue, voice, music, sound effects, mixing, subtitles and lip sync;
- compositing, VFX, color and media processing;
- render orchestration, MP4/social-format export, validation and delivery;
- mobile-first authoring, preview and device-aware performance.

Three.js is one candidate for browser 3D, not the exclusive engine. Polytale is excluded.

## Product constraints

- The baseline workflow must not depend on paid APIs, subscriptions, credits or hosted GPU services.
- Optional external AI providers remain disabled until a separate explicit decision covering provider, data, privacy, license and cost.
- The project format is declarative JSON. It never executes arbitrary code.
- iPhone and Android authoring, preview, capture and final rendering are evaluated separately. No device capability is claimed without real-device evidence.
- Assets and reference media require provenance and rights review.

## Start here

- [Product architecture](docs/architecture/PRODUCT_ARCHITECTURE.md)
- [Engine and technology inventory](docs/architecture/ENGINE_TECHNOLOGY_MATRIX.md)
- [Engine adapter contract](docs/architecture/ENGINE_ADAPTER_CONTRACT.md)
- [Implementation roadmap](docs/architecture/IMPLEMENTATION_ROADMAP.md)
- [StoryScript 0.1.0 schema](contracts/storyscript/0.1.0/schema.json)
- [StoryScript example project](contracts/storyscript/0.1.0/example-project.json)

## Skills and governance

The skills/core library contains project-maintained production guidance across cinematography, reference analysis, video engineering, 2D/2.5D, 3D, character rigging, mocap, audio, compositing, AI workflows, asset management and render QA. skills/pending-review remains untrusted material. No Skill is a command to install or execute its referenced tools.

Every coding task must follow AGENTS.md and the Skill preflight in .governance/policy.md. CI is authoritative for repository checks. Work proceeds through milestone branches and PRs; never write directly to main.

## Current status

Milestone 1 (architecture and StoryScript 0.1.0 contract) is merged. Milestone 2 is being implemented on `hito-2-nucleo-proyecto`: project lifecycle abstractions, parser and semantic validation, deterministic timeline, scene graph and asset registry. These core modules do not include a renderer, editor UI, mobile storage adapter or exporter. Their acceptance depends on GitHub Actions results. Renderer selection, mobile performance and export support remain subject to reproducible prototypes, CI and physical-device tests.

## StoryScript contract validation

The dedicated contract workflow checks the Draft 2020-12 schema, the example project, and cross-references for scene assets, characters, cameras, audio cues and timeline bounds. It uses a pinned JSON Schema validator in CI.
