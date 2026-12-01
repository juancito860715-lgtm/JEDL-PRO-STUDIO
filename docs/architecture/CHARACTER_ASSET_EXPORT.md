# Character asset export route

**Status:** reproducible CI export path under validation; generated GLBs are workflow artifacts, not production-approved assets.

## Pinned source

- Upstream: https://github.com/kblood/CharacterCreator
- Exact source commit: \`852e48f316b90a0937234886630e4fb4cdfd1f78\`
- Upstream code license: GPL-3.0-or-later. The workflow executes this repository in an isolated temporary directory; it does not vendor its source into JEDL-PRO-STUDIO.
- Generated asset license: CC0-1.0, based on the upstream \`LICENSE-NOTES.md\`, \`output/asset_licenses.json\`, and the generated GLB's embedded credit metadata. The workflow rejects an export whose GLB metadata does not carry the CC0 statement and source credits.

## Export profile

The workflow creates two visibly distinct, fully clothed character configurations from the same pinned base:

- Character 01: short hair, navy/blue casual outfit, distinct color configuration.
- Character 02: bob hairstyle, burgundy casual outfit, distinct color configuration.

Each export includes the \`mpfb-game_engine\` deformation rig, 53 joints, skin weights, inverse bind matrices, materials and three named clips:

| Clip | Expected duration |
|---|---:|
| \`idle\` | 8.00 s |
| \`walk\` | 1.00 s |
| \`run\` | 0.71 s |

Animation sampling uses 60 fps. The browser viewer is staged locally; its Three.js import map is redirected to the pinned local Three.js 0.170.0 package so the export job does not depend on a mutable CDN resource.

## Automated acceptance

The workflow performs these checks on both exported files:

1. GLB v2 magic, declared byte length, JSON and BIN chunks.
2. One skin with 53 valid joint nodes and matching inverse bind matrices.
3. At least one skinned primitive with \`JOINTS_0\` and \`WEIGHTS_0\`; every four-weight vertex sum must be within 0.02 of 1.
4. Exact named clips \`idle\`, \`walk\` and \`run\`, with durations within 25 ms of the documented values.
5. Embedded CC0-1.0 copyright and source-credit metadata.
6. SHA-256 for each output; the two files must not be byte-identical or share the same character settings.
7. Actual loading through PlayCanvas Engine 2.24.2, at least one skinned mesh and a 53-bone skin instance, plus playback of all three named clips.
8. PlayCanvas preview screenshots and a JSON provenance/validation manifest.

The resulting GLBs, screenshots and manifests are uploaded as a GitHub Actions artifact for 14 days. Heavy generated binaries are not committed to Git.

## Limits

- A passing CI export is not a visual approval. The previews still require human review for recognizable appearance, materials, clothing fit and deformation quality.
- CI loading is not proof of performance or compatibility on the target iPhone 11 Pro Max. The real-device gate remains separate.
- This workflow does not start the 30-second audiovisual acceptance render and does not authorize merging or production approval.
