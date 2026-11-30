---
id: compositing-vfx
version: 1.0.0
domains: [compositing, vfx, keying, rotoscoping, tracking, particles, color]
source: local-original
---
# Compositing and visual effects

- Define plate, foreground, matte, camera and color-space assumptions before compositing.
- Use camera/object tracking and planar tracking only after checking track stability and drift.
- For keying, inspect screen uniformity, spill, edge detail, motion blur and hair; preserve natural edge softness.
- Rotoscope only where needed; use temporal consistency checks to avoid matte chatter.
- Match exposure, white balance, contrast, grain, lens distortion, perspective and motion blur between layers.
- Integrate shadows, reflections, atmospheric perspective and contact cues so inserted elements sit in the scene.
- Use particles, simulations and procedural effects with deterministic seeds when repeatable renders matter.
- Work in linear light for compositing where appropriate; document transforms and final delivery color space.
- Validate alpha edges, premultiplication, banding, flicker, frame-to-frame continuity and output codec support.
