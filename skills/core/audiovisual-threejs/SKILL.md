---
id: audiovisual-threejs
version: 1.0.0
domains: [threejs, 3d, animation, audio, video, rendering]
source: local-original
---

# Audiovisual and Three.js engineering

- Define scene time in one documented unit and use a deterministic timeline for events, animation, dialogue, subtitles, and sound effects.
- Keep story data separate from rendering code. Validate character, asset, camera, action, audio, and subtitle references before rendering.
- Use glTF/GLB and documented animation clips where available; avoid representing complex characters as primitive shapes when quality requirements demand authored models.
- Manage scene graph ownership, material reuse, disposal, texture memory, and renderer lifecycle explicitly.
- Use delta-time or timeline-derived absolute time consistently; avoid frame-rate-dependent animation.
- Synchronize audio and subtitles to a shared timeline and document codec/container constraints for export.
- Test camera framing, depth ordering, transparency, lighting, animation transitions, and missing assets.
- Report export resolution, frame rate, duration, codec, browser/device constraints, and whether an actual media file was produced.
