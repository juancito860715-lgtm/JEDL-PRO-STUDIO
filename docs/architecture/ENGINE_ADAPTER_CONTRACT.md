# Engine adapter contract

## Adapter kinds
`2d-renderer`, `2.5d-compositor`, `3d-renderer`, `procedural-motion`, `dcc-authoring`, `character-rigging`, `mocap-capture`, `retargeting`, `audio-preview`, `audio-processing`, `editing-interchange`, `compositing-vfx`, `video-encode`, `delivery-validation`, optional `ai-generation`.

## Required manifest
Each adapter declares stable ID/version, pinned source, supported StoryScript versions/events/assets, tested platforms, authoring/preview/capture/render/export separately, formats/codecs, rig/morph support, resource budgets, license scope, model/asset/codec terms, offline/network behavior, privacy, deterministic seeking, fallbacks and unsupported features.

## Visual-reference and continuity contract
A versioned Visual Bible supports `code` (declarative StoryScript and bounded procedural parameters), `reference-images` (user image assets with IDs/provenance/rights), and `hybrid` (references establish design; code directs shots/motion).

Anchors cover character identity, wardrobe, environment, props, style, lighting, camera and palette. Every shot declares inherited anchors. Global style persists across shots; each visible character and environment has a matching anchor. Locked changes require a reason and approval.

A reference image does not promise automatic 3D reconstruction or model conditioning. A reference-only character is not renderable as a rigged 3D character until a model/rig is bound and validated. One image does not establish unseen views. Generative adapters declare actual support for character references, scene references and multi-shot continuity; no capability is inferred from a generic renderer.

## Requests, results and determinism
Requests include project/version, StoryScript and Visual Bible versions, scene/time range, resolved asset IDs/hashes, rational frame rate, microsecond timebase, output profile, quality tier, seed and resource budget. Results include artifact hashes, dimensions, duration, frame count, codecs/streams, warnings, fallbacks, toolchain and validation. Partial output is never labeled complete.

Frames evaluate from absolute time; randomness is seeded; unsupported features cause explicit diagnostics. Capture requires consent and records timestamps/confidence/calibration. Remote adapters remain disabled until provider, data transfer, retention and cost are approved. Code, codecs, fonts, models, weights and assets have separate licenses.
