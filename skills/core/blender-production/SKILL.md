---
id: blender-production
version: 1.0.0
domains: [blender, modeling, sculpting, uv, materials, rigging, rendering]
source: local-original
---
# Blender production pipeline

- Organize scenes, collections, naming, units, color management and asset links before production.
- Use non-destructive modeling where practical; apply modifiers deliberately and document topology requirements.
- Validate normals, manifold status where relevant, UV seams, texel density, texture resolution and material assignments.
- Use PBR materials with documented color space and physically meaningful parameters.
- Keep rig, mesh, actions, cameras, lights and render settings reusable and versioned.
- For animation, validate constraints, drivers, NLA strips, interpolation, frame ranges and dependency graph evaluation.
- Choose Eevee/Cycles and samples based on visual requirements, target hardware and render budget; never assume mobile can render desktop scenes.
- For automation, use version-matched bpy APIs, background-mode smoke tests and deterministic output paths.
- Export glTF/GLB with explicit options and inspect the result in a separate viewer/engine.
