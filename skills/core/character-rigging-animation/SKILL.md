---
id: character-rigging-animation
version: 1.0.0
domains: [character, rigging, skinning, ik, animation, blendshapes, gltf]
source: local-original
---
# Character rigging and animation

- Establish character scale, forward/up axes, naming convention, rest pose and deformation requirements before rigging.
- Build a deformation skeleton with sensible joint placement, parent hierarchy and stable joint orientations.
- Validate skin weights for volume preservation, smooth bends and no unexpected collapse at shoulders, hips, elbows and knees.
- Use IK for feet and hands where contact matters; define pole vectors, reach limits and contact targets.
- Separate body motion, facial performance, props and secondary motion into reusable layers or clips.
- Define animation state transitions, blend durations, root-motion ownership and interruption behavior.
- Use blendshapes/morph targets for facial expressions and visemes; keep naming consistent across model and dialogue systems.
- Export a minimal test asset to glTF/GLB and validate skeleton, inverse bind matrices, clips, morph targets, materials and scale.
- Review animation from multiple camera angles and at target playback frame rates.
