---
id: mocap-retargeting
version: 1.0.0
domains: [motion-capture, retargeting, skeleton, rigging, animation, keyframes]
source: local-original
---
# Motion capture cleanup and retargeting

- Normalize source and target skeleton naming, hierarchy, axes, units, rest pose and joint orientation before retargeting.
- Map joints explicitly; distinguish required, optional and unmapped joints.
- Calibrate scale and root translation; preserve center-of-mass behavior and foot contact.
- Convert rotations through a consistent quaternion convention; avoid Euler discontinuities and gimbal artifacts.
- Filter noise conservatively, fill only short gaps with documented interpolation, and mark long occlusions for manual correction.
- Detect foot sliding, limb stretching, joint flips, floor penetration and impossible accelerations.
- Bake a reproducible animation clip with frame rate, start/end, root-motion settings and metadata.
- Compare source and target skeletons with overlays and quantitative error measures where meaningful.
- Store original capture and cleaned output separately; never overwrite source takes.
