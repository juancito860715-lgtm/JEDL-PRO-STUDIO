# First audiovisual device acceptance fixture

**Purpose:** the next milestone is a real PlayCanvas run on the target device, not another adapter or engine comparison.  
**Target device:** iPhone 11 Pro Max, iOS 18.4.1.  
**Status:** proposed measurable gate; none of these results has yet been measured.

## Required production fixture

- One 30-second scene rendered at **1280×720, constant 30 fps**.
- MP4 container, H.264 video and AAC audio.
- Two distinct, authored and appropriately licensed GLB characters with verified skeletons and named animation clips; no primitive stand-ins.
- One authored environment with real materials and lighting.
- At least three camera shots and one explicit transition.
- Timed dialogue, music, sound effects and synchronized subtitles.
- Reproducible absolute-time seeking: render the same frame after arbitrary seek order and compare captured output.
- Record the asset provenance, license, hashes, rig/clip inventory, renderer version and device/browser build.

## Pass thresholds

| Metric | Pass condition |
|---|---|
| Export duration | Complete 30-second output in **10 minutes or less** on the target device |
| Resolution / cadence | Exactly 1280×720; constant 30 fps; 900 video frames |
| Memory | Peak resident memory **≤ 1,024 MiB** |
| Audio/subtitle sync | Dialogue-to-subtitle and audio/video alignment error **≤ 80 ms** |
| Frame integrity | No unintended black frames, frozen frames, missing assets, or decode errors |
| Visual/animation | Both GLB characters visibly render with their authored materials and execute the declared named clips; no placeholder geometry |
| Media validation | Independent ffprobe metadata inspection and full decode scan pass; video is H.264 and required audio is AAC |
| Repeatability | Fixed-seed scene and deterministic frame seeking produce matching sampled frames for the same timestamps |

## Evidence package

Attach the source StoryScript, Visual Bible and CameraTrack; asset manifest and licenses; device and OS identifiers; renderer and host-bridge versions; start/end timestamps; peak-memory measurement; frame-time sample or capture; audio-sync measurement method/results; exported MP4 checksum; ffprobe JSON; full decode-scan result; and representative frames with shot IDs/timecodes.

## Failure policy

Any missed threshold is a failed gate, not a soft pass. Report the exact metric, raw evidence, reproduction steps and limiting subsystem. Do not substitute a desktop benchmark, fake runtime, synthetic GLB, mock encoder or CI unit test for device proof. Do not claim MP4 export, audio mixing, subtitle composition or mobile readiness until the real output and evidence package exist.

## Scope boundary

This gate tests the already selected PlayCanvas 3D runtime and existing PixiJS/FFmpeg boundaries. It does not authorize new adapters, additional engine selection, paid APIs, subscriptions, hosted GPU services, runtime dependency installation or bundled codec binaries.
