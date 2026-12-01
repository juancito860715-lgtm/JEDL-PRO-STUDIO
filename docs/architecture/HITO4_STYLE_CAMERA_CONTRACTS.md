# Hito 4 — StylePackage and CameraTrack 0.1.0

## Purpose
This tranche turns visual direction and cinematography guidance into versioned, machine-validatable data contracts. Both contracts are renderer-independent and contain declarative data only; neither executes code or selects an engine.

## StylePackage
A StylePackage binds a named visual family to a project, character, environment, prop or shot. It references the Visual Bible style anchor and its reference images, and records shape language, surface model, palette, material/lighting/texture intent, detail, motion language, compositing and continuity locks.

The catalog target remains **22 visual style families**. The current catalog plan names only the seven broad reference families already established in the art-direction guidance; fifteen families remain explicitly uncurated. This is deliberate: no unsupported taxonomy is invented and the seven references do not reduce the product target. A profile marked `renderer-verified` must include representative frame evidence; a schema-valid reference profile is not proof of a rendered result.

## CameraTrack
A CameraTrack describes shots, camera IDs, shot size, angle, lens and sensor intent, framing targets, screen direction, motivated movement, easing, focus, aperture, keyframes and transitions. All times are integer microseconds measured from the start of the StoryScript scene. Keyframes are evaluated from the requested absolute scene time, never by accumulating frame-to-frame state; therefore seeking and out-of-order frame rendering are deterministic.

Each camera shot links to:
- its StoryScript `camera.shot` event, whose ID, camera, start and duration must match exactly;
- its Visual Bible shot, whose scene and time range must match exactly;
- an existing StoryScript camera and framing entities.

The example adds an explicit second camera event to the river dialogue shot so the three systems share the same time ranges. Dialogue, audio and subtitles remain on StoryScript's same microsecond clock.

## Boundaries
- This is contract, validation and test coverage—not a renderer, camera runtime, shader/material implementation, animation clip, editor or export pipeline.
- The seven current style families are reference categories, not seven final production presets.
- No renderer is selected; Three.js remains one candidate among several.
- Mobile performance, physical device rendering and final visual quality are not claimed by JSON validation.
- No paid API, model, MCP service or runtime dependency is introduced.

## Validation
GitHub Actions validates Draft 2020-12 schemas, semantic cross-references, time boundaries, keyframe ordering and coverage, non-overlapping shots, family-count accounting, and positive/negative tests. Renderer verification requires later rendered-frame review and independent QA.
