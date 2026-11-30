---
id: procedural-animation
version: 1.0.0
domains: [procedural-animation, motion-graphics, simulation, particles, shaders, realtime]
source: local-original
---
# Procedural animation and motion graphics

- Separate motion intent, parameters, timeline and renderer; keep reusable behaviors data-driven.
- Define deterministic time evaluation so a frame can be rendered in any order without state drift.
- Use keyframes, curves, constraints, physics or procedural systems according to the desired control and repeatability.
- Set units, coordinate systems, seeds, simulation steps and cache policies explicitly.
- Validate easing, acceleration, overlap, secondary motion and motion readability at final frame rate.
- Profile particles, shaders, geometry and post-processing on target devices; degrade quality predictably.
- Keep procedural randomness seeded and expose art-directable parameters.
