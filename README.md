# JEDL-PRO-STUDIO

**A mobile-first audiovisual production studio with an engine-neutral narrative timeline.**

## Production modes
- **Code-first:** declarative StoryScript and procedural parameters direct scenes, cameras, animation, compositing and timing. Project JSON never executes arbitrary code.
- **Reference-first:** user-provided images persist as visual anchors for identity, wardrobe, environment, props, lighting, palette and style.
- **Hybrid:** references establish the visual bible; code directs the complete shot sequence. Preferred for repeatable continuity.

A reference image is not automatically a rigged 3D character and cannot guarantee a generative model preserves identity across clips. Reference-only subjects need approved reusable assets before they count as renderable 3D characters.

**Renderer decision (Hito 5):** PlayCanvas Engine 2.24.2 is the selected 3D runtime target; PixiJS 8.23.0 is the selected 2D/2.5D runtime target. FFmpeg/ffprobe is an independent media-processing boundary, not a renderer. Three.js and Babylon.js are comparison-only and are not installed or loaded alongside PlayCanvas. Polytale remains excluded. This is an architecture selection, not proof of device rendering or export. The baseline must not depend on paid APIs, subscriptions, credits or hosted GPU. See [formal engine decision](docs/architecture/ENGINE_DECISION_RECORD.md) and [first device acceptance fixture](docs/architecture/AUDIOVISUAL_ACCEPTANCE.md).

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
- [H-SC academic research charter](docs/research/HSC_ACADEMIC_RESEARCH_CHARTER_v1.0.0.md)

## Governance
`skills/core` contains maintained reference guidance; `skills/pending-review` remains untrusted. Skills are not automatically executed. Every coding task follows AGENTS.md and preflight. CI is authoritative; work proceeds through PRs, never direct main writes. H-SC agents must read its academic research charter and current archive index before any H-SC task, as required by AGENTS.md.

## Current status
- Hito 1: architecture and StoryScript contract merged.
- Hito 2: project core, parser, semantic validator, deterministic timeline, scene graph and asset registry merged.
- Hito 3: audiovisual technology inventory and adapter contract merged.
- Hito 4: Visual Bible, StylePackage 0.1.0 and CameraTrack 0.1.0 are merged. Official PixiJS and PlayCanvas reference Skills are curated and pinned; PlayCanvas joins the 3D shortlist based on independent benchmarks. PlayCanvas and PixiJS adapter boundaries are implemented with host-injected runtimes; FFmpeg/ffprobe is a separate process-bridge adapter. Three.js and Babylon.js remain comparison-only. No engine binaries are bundled, and mobile render/export acceptance remains pending. The 22-family style catalog remains the target (7 initial references defined; 15 still to curate).

CI validates schemas, semantic references, continuity inheritance, approved overrides, syntax and tests. CI does not prove device rendering or generative identity consistency.
