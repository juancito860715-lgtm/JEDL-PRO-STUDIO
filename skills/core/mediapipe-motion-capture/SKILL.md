---
id: mediapipe-motion-capture
version: 1.0.0
domains: [mediapipe, pose, hand-tracking, face-landmarks, motion-capture, computer-vision]
source: local-original
---
# MediaPipe and markerless motion capture

- Select the task model deliberately: Pose Landmarker, Hand Landmarker, Face Landmarker or holistic combinations; record model/version and license.
- Define input camera orientation, mirror state, crop, resolution, frame rate and timestamp origin before processing.
- Use VIDEO or LIVE_STREAM modes with monotonically increasing timestamps; handle asynchronous callbacks and dropped frames.
- Calibrate coordinate conventions, handedness, world vs normalized landmarks, units and camera intrinsics where available.
- Smooth jitter without erasing fast gestures; document filters, latency and confidence thresholds.
- Detect occlusion, missing landmarks, identity switches and implausible joint lengths; flag uncertain intervals instead of fabricating motion.
- Convert landmarks into a documented skeleton, then retarget to a target rig using joint mapping, rest pose, scale calibration and root-motion policy.
- Validate with overlays, skeleton playback, foot-contact checks and side-by-side source/retarget review.
- On mobile, separate capture/inference feasibility from high-quality offline refinement; measure latency, memory, battery and thermal limits.
- Keep face/pose data private, minimize retention, and obtain consent for recordings of other people.
- Use official documentation: https://ai.google.dev/edge/mediapipe/solutions/vision
