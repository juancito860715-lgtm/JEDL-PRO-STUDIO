---
id: video-engineering
version: 1.0.0
domains: [video, ffmpeg, encoding, transcoding, rendering, export]
source: local-original
---
# General video engineering

- Design an engine-independent pipeline: ingest, probe, decode, transform, compose, encode, mux, validate and package.
- Use FFmpeg/ffprobe concepts for media inspection and processing; pin versions and record build configuration.
- Keep timeline timebase explicit: rational frame rate, integer frame indices, sample rate and timecode policy. Avoid floating-point drift.
- Preserve source aspect ratio unless a deliberate crop/reframe is specified; document safe areas and output profiles.
- Select codecs/containers based on target compatibility, quality, alpha, licensing and device decode support.
- Synchronize audio/video with explicit timestamps; inspect variable-frame-rate inputs and normalize only when needed.
- Validate output by reopening it, checking streams/duration/frame count, scanning decode errors and sampling frames/audio.
- Use deterministic rendering where possible; record seed, renderer, fonts, assets, color management and export settings.
- Plan memory, disk, thermal and battery budgets for mobile devices; distinguish on-device capture from heavy offline rendering.
- Never claim MP4 export succeeded unless an actual output was produced and validated.
