---
id: render-qa-delivery
version: 1.0.0
domains: [render-qa, quality-assurance, delivery, validation, playback, regression]
source: local-original
---
# Render quality assurance and delivery

- Define acceptance checks before rendering: resolution, aspect ratio, frame rate, duration, codec, audio layout, subtitles and alpha requirements.
- Run preflight checks for missing media, invalid references, unsupported codecs, fonts, color transforms and frame ranges.
- Render representative frames and contact sheets before full-resolution output.
- Inspect black/frozen frames, flicker, temporal discontinuity, clipping, audio drift, subtitle overlap and unintended borders.
- Reopen the final file with independent media tools and verify streams, metadata, frame count and decode integrity.
- Keep review notes linked to shot IDs and timecodes; do not overwrite approved masters silently.
- Produce delivery manifests with checksums, tool versions, settings and known limitations.
