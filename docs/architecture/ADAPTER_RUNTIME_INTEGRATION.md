# Hito 5 — Render adapters and media pipeline

## Contract flow

`StoryScript 0.1.0` is parsed and semantically validated first. The adapter compiler then binds one scene and one scene-local `timeUs` to:

1. `Visual Bible 0.1.0`: global style anchor, per-shot inherited anchors, character identity anchors, environment anchors and approved overrides.
2. `StylePackage 0.1.0`: project/shot scope, visual language, palette, surface intent, continuity rules and quality gates.
3. `CameraTrack 0.1.0`: the shot that exactly matches both the Visual Bible shot and its StoryScript `camera.shot` event, with deterministic absolute-time keyframe interpolation.

The result is an immutable renderer-neutral plan. Missing anchors, restricted assets, mismatched timing, unapproved locked overrides, unsupported asset kinds and reference-only anchors that require renderable assets fail before a renderer is touched. Unverified asset rights remain visible as warnings.

## PlayCanvas 3D adapter

- Target Engine API: **PlayCanvas 2.24.2**.
- The application host creates and owns the Engine application, graphics device, canvas, render loop and component-system registration. The adapter receives the runtime module, initialized app and an offline asset resolver.
- The resolver must return an actual GLB container resource exposing `instantiateRenderEntity()`; the adapter does not create primitive stand-ins.
- Character animation requires the Anim component system and a named clip actually present in the GLB container. Clip lookup fails explicitly when the declared StoryScript clip is absent.
- Camera position/look-at/focal length and supported character transforms are evaluated from absolute scene time.
- A host StylePackage binder is mandatory. It receives the StylePackage and inherited anchors; the core does not claim that descriptive PBR intent is a rendered material until the host binds actual materials and frames are reviewed.
- The host retains ownership of loaded GLB resources. The adapter destroys only its own scene root.

Official API references:
- https://developer.playcanvas.com/user-manual/engine/standalone/
- https://developer.playcanvas.com/user-manual/animation/playing-animations/
- https://api.playcanvas.com/engine/classes/AnimComponentLayer.html

## PixiJS 2D/2.5D adapter

- Target API: **PixiJS 8.23.0**.
- The adapter creates and initializes an Application asynchronously with WebGL preference and no shared ticker. It requires an offline asset resolver and a StylePackage binder.
- Only image, texture and video assets are accepted. A 3D GLB passed to PixiJS is rejected rather than converted to a placeholder.
- Sprite depth order, position, parallax and animation frame are derived from the render plan and absolute microsecond time. A spritesheet clip must exist for an active character animation event.
- Shared textures are not destroyed during adapter teardown.

Official API references:
- https://pixijs.com/8.x/guides/components/application
- https://pixijs.com/8.x/guides/components/assets
- https://pixijs.download/v8.23.0/docs/app.Application.html

## Independent FFmpeg/ffprobe boundary

- The media adapter has no import or runtime dependency on either renderer.
- It builds an allowlisted argument array for MP4/H.264/AAC output using an explicit iOS/Android hardware encoder, rejects non-LGPL/no-GPL profiles, uses `-n` to avoid overwriting output, requires exact codec and frame-rate metadata, and performs a separate decode scan.
- The host supplies a **media-tool bridge**, not an assumed subprocess API. It receives only `ffmpeg` or `ffprobe` plus an argv array; it must never concatenate a shell command. The iOS host must implement an in-process native bridge compatible with app sandbox rules; Android must use an in-process/JNI integration. This contract does not claim either bridge is implemented.
- The reviewed target profile is LGPL 2.1+ shared/dynamic FFmpeg with GPL and nonfree components disabled, no `libx264`, and platform H.264 hardware encoders (`h264_videotoolbox` on iOS, `h264_mediacodec` on Android). AAC uses FFmpeg's native AAC encoder in this profile. Exact build flags, linked-library inventory, notices, corresponding source and binary provenance must be verified before distribution. No FFmpeg binary, WASM build, codec pack or native library is bundled.

## Runtime selection and alternatives

| Role | Engine | Status |
|---|---|---|
| 3D | PlayCanvas 2.24.2 | Selected adapter target |
| 2D/2.5D | PixiJS 8.23.0 | Selected adapter target |
| 3D comparison | Three.js | Comparison-only; not loaded |
| 3D comparison | Babylon.js | Comparison-only; not loaded |
| Media | FFmpeg/ffprobe | Independent host process bridge |

The host injects one 3D runtime into a 3D render session. Three.js and Babylon.js are not installed alongside PlayCanvas and are not loaded to render the same scene.

## Acceptance and limits

CI covers contract mapping, deterministic seeking, asset-kind rejection, fake-runtime lifecycle, argv safety, metadata checks and independent decode-scan orchestration. CI does **not** prove actual GPU output, PBR material fidelity, GLB rig quality, iPhone/Android frame rate, thermal behavior, or an MP4 produced by a real FFmpeg binary. Those require an authored licensed GLB fixture, real runtime/browser capture, target-device testing and a real output file independently reopened with ffprobe/ffmpeg.

The example StoryScript currently contains placeholder assets with unverified rights. Replace them with user-owned or appropriately licensed assets before production delivery.
