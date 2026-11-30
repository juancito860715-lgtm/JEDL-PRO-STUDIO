---
id: video-reference-analysis
version: 1.0.0
domains: [video-analysis, reverse-video, film-analysis, shot-detection, reference-study]
source: local-original
---
# Video reference analysis and visual reverse engineering

Purpose: deconstruct a user-provided or properly licensed reference video into an original, structured production brief. This is analysis for learning and recreation of general techniques, not copying protected expression.

## Analysis workflow
- Confirm the reference is user-owned, user-provided, public-domain, or licensed for the intended analysis.
- Inspect technical metadata: container, codecs, resolution, frame rate, duration, aspect ratio, audio streams, color space and rotation metadata.
- Build a frame/contact sheet at deterministic timestamps; preserve source timecodes.
- Detect shot boundaries and classify shot scale, angle, composition, camera motion, subject motion, depth, lighting, palette and transition type.
- Estimate pacing with shot durations, cut density, beat grid and scene segmentation.
- Analyze movement qualitatively or with optical-flow summaries; distinguish camera motion from subject motion.
- Analyze audio structure separately: speech turns, pauses, music sections, transient events and ambience. Keep source time references.
- Produce a structured report and JSON shot list with confidence values, evidence frame/timecodes, inferred camera and lighting notes, and uncertainties.
- Separate measurable observations from interpretation. Never invent lens, camera or production metadata that cannot be inferred.
- Derive an original visual grammar and new shot plan; do not reproduce exact protected frames, dialogue, music, logos or distinctive character designs.
- Respect privacy: avoid identifying people, inferring sensitive traits, or publishing face/voice identity analysis.

## Deliverables
- metadata.json, shot_boundaries.json, shot_analysis.json, audio_cue_sheet.json, reference_breakdown.md, original_shot_plan.json.
- Validate all timecodes against the actual duration and frame rate.
- Record tool versions, analysis parameters and confidence limitations.

## Safety and rights
Do not bypass DRM, access controls, paywalls or private accounts. Do not remove watermarks. Do not redistribute source media or extracted copyrighted assets without permission.
