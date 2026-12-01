# Engine adapter contract

## Purpose

The adapter boundary lets JEDL-PRO-STUDIO use different renderers and production tools without changing StoryScript or the canonical project model.

## Required adapter manifest

Each adapter publishes a machine-readable manifest with:
- stable adapter ID and semantic version;
- adapter kind (2D, 2.5D, 3D, DCC, audio, video, compositing, mocap, delivery or AI);
- supported input contract versions and scene/entity/event/asset types;
- supported platforms and exact tested runtime versions;
- preview, playback, capture, offline render and export capabilities separately;
- frame rates, color spaces, codecs, containers, alpha and audio layouts;
- resource estimates and hard limits;
- license, source, redistribution and commercial-use notes;
- deterministic-render support, frame seeking and known unsupported features.

## Normalized request

The core sends an immutable validated render request containing project ID/version, StoryScript version, scene IDs and time range, normalized scene graph, resolved asset references, rational frame rate, integer-microsecond timebase, output profile, quality tier, asset hashes, deterministic seed, renderer configuration, cancellation token and resource budget.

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

Adapters declare memory, GPU, storage, thermal and platform requirements. Mobile adapters support cancellation and release GPU/media resources. Capture and remote-processing adapters declare permissions, data retention, network behavior and consent requirements. Remote execution remains disabled unless the user explicitly authorizes provider and data transfer.

## Versioning

Adapter manifests and request/result contracts are versioned. Breaking changes require a new major contract version or explicit migration. Engine-specific objects never leak into the engine-neutral project schema.
