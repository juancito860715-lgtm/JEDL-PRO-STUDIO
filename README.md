# JEDL-PRO-STUDIO

**A mobile-first audiovisual production studio with an engine-neutral narrative timeline.**

## Production modes
- **Code-first:** declarative StoryScript and procedural parameters direct scenes, cameras, animation, compositing and timing. Project JSON never executes arbitrary code.
- **Reference-first:** user-provided images persist as visual anchors for identity, wardrobe, environment, props, lighting, palette and style.
- **Hybrid:** references establish the visual bible; code directs the complete shot sequence. Preferred for repeatable continuity.

A reference image is not automatically a rigged 3D character and cannot guarantee a generative model preserves identity across clips. Reference-only subjects need approved reusable assets before they count as renderable 3D characters.

Three.js is one candidate, not the exclusive engine. PlayCanvas and Babylon.js are also being compared for 3D; PixiJS is scoped to 2D/2.5D. Polytale remains excluded. The baseline must not depend on paid APIs, subscriptions, credits or hosted GPU. Mobile authoring, preview, capture and final rendering are evaluated separately.

## Start here
- [Product architecture](docs/architecture/PRODUCT_ARCHITECTURE.md)
- [Technology inventory](docs/architecture/ENGINE_TECHNOLOGY_MATRIX.md)
- [Engine candidate audit and benchmark evidence](docs/architecture/ENGINE_CANDIDATE_AUDIT.md)
- [Adapter contract](docs/architecture/ENGINE_ADAPTER_CONTRACT.md)
- [Hito 4 prototype plan](docs/architecture/HITO4_PROTOTYPE_PLAN.md)
- [Visual Bible schema](contracts/visual-consistency/0.1.0/schema.json)
- [Visual Bible example](contracts/visual-consistency/0.1.0/example-project.json)
- [StylePackage 0.1.0 schema](contracts/style-package/0.1.0/schema.json)
- [Style family catalog plan](contracts/style-package/0.1.0/catalog-plan.json)
- [CameraTrack 0.1.0 schema](contracts/camera-track/0.1.0/schema.json)
- [Style and camera contract design](docs/architecture/HITO4_STYLE_CAMERA_CONTRACTS.md)
- [StoryScript schema](contracts/storyscript/0.1.0/schema.json)

## Governance
`skills/core` contains maintained reference guidance; `skills/pending-review` remains untrusted. Skills are not automatically executed. Every coding task follows AGENTS.md and preflight. CI is authoritative; work proceeds through PRs, never direct main writes.

## Current status
- Hito 1: architecture and StoryScript contract merged.
- Hito 2: project core, parser, semantic validator, deterministic timeline, scene graph and asset registry merged.
- Hito 3: audiovisual technology inventory and adapter contract merged.
- Hito 4: Visual Bible, StylePackage 0.1.0 and CameraTrack 0.1.0 are merged. Official PixiJS and PlayCanvas reference Skills are curated and pinned; PlayCanvas joins the 3D shortlist based on independent benchmarks. PlayCanvas and PixiJS adapter boundaries are implemented with host-injected runtimes; FFmpeg/ffprobe is a separate process-bridge adapter. Three.js and Babylon.js remain comparison-only. No engine binaries are bundled, and mobile render/export acceptance remains pending. The 22-family style catalog remains the target (7 initial references defined; 15 still to curate).

CI validates schemas, semantic references, continuity inheritance, approved overrides, syntax and tests. CI does not prove device rendering or generative identity consistency.
