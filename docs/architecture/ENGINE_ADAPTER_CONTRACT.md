# Engine adapter contract

## Purpose

The adapter boundary lets JEDL-PRO-STUDIO use different renderers and production tools without changing StoryScript or the canonical project model. Hito 3 compares candidates only; no adapter is approved for integration yet.

## Adapter kinds

The manifest supports these independent disciplines:
- `2d-renderer`, `2.5d-compositor`, `3d-renderer`, `procedural-motion`;
- `dcc-authoring`, `character-rigging`, `mocap-capture`, `retargeting`;
- `audio-preview`, `audio-processing`, `editing-interchange`, `compositing-vfx`;
- `video-encode`, `delivery-validation`, and optional `ai-generation`.

An adapter may implement more than one kind, but it must declare each capability separately. A 3D renderer is not automatically an editor, audio mixer, compositor or MP4 exporter.

## Required adapter manifest

Each adapter publishes a machine-readable manifest with:
- stable adapter ID, semantic version, source repository and pinned release/commit;
- adapter kind and supported StoryScript contract versions;
- supported scene/entity/event/asset types;
- tested operating systems, browsers, WebViews, devices and exact runtime versions;
- authoring, preview, playback, capture/inference, offline render and export capabilities separately;
- frame rates, timebase, color spaces, codecs, containers, alpha and audio layouts;
- character formats, skeleton conventions, animation clips, morph targets and retargeting support;
- memory/GPU/storage/thermal estimates, hard limits and graceful fallback behavior;
- license for code, plus separate licenses/notices for codecs, model weights, assets and fonts;
- offline/network behavior, data sent, permissions, retention and consent requirements;
- deterministic-render support, arbitrary frame seeking, seeded randomness and known unsupported features.

## Normalized request

The core sends an immutable validated request containing project ID/version, StoryScript version, scene IDs and time range, normalized scene graph, resolved asset references, rational frame rate, integer-microsecond timebase, output profile, quality tier, asset hashes, deterministic seed, adapter configuration, cancellation token and resource budget.

The adapter must not read secrets from project files or execute arbitrary project-supplied code.

## Result and diagnostics

A successful response includes adapter/version, artifact references and SHA-256 checksums, dimensions, duration, frame count, frame rate, codec/container, audio/subtitle streams, warnings, fallbacks, toolchain versions, reproducibility data and validation report.

A failed response includes stable error code, explanation, affected scene/event/asset IDs, retryability and cleanup status. Partial outputs are marked partial and are never presented as completed exports.

## Determinism and time

- The same scene at the same absolute time must not depend on prior frame evaluation.
- Frame index derives from the declared rational frame rate and absolute timeline time.
- Audio sample positions derive from the same master timebase and sample rate.
- Random effects use explicit seeds.
- Non-seekable or nondeterministic adapters declare the limitation; sequential rendering is permitted only when documented.

## Capability negotiation

Before execution, the scheduler compares requested features with the adapter manifest. Unsupported features produce a blocking diagnostic or an explicit, user-visible fallback. Silent omission is prohibited.

## Resource and privacy boundaries

Adapters declare memory, GPU, storage, thermal, battery and platform requirements. Mobile adapters support cancellation and release GPU/media resources. Capture adapters document camera orientation, timestamps, confidence, missing landmarks, calibration and consent. Remote adapters remain disabled unless provider, data transfer, retention and cost are explicitly approved.

## License and supply-chain gates

- A source license does not automatically cover third-party codecs, fonts, models, sample assets or generated media.
- Record canonical upstream, pinned commit/release, license file path/hash, notices, build flags and transitive dependencies.
- FFmpeg builds must record whether GPL components are enabled and which codec libraries are linked.
- AI adapters must record model weights, base model, dataset/LoRA terms, runtime and service terms separately.
- No paid, hosted, subscription or credit-based adapter is enabled by default.

## Versioning

Adapter manifests and request/result contracts are versioned. Breaking changes require a new major contract version or explicit migration. Engine-specific objects never leak into the engine-neutral project schema.
