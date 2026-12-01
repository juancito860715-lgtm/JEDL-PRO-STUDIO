# Formal engine and media decision record — Hito 5

**Status:** Accepted architecture decision; implementation remains host-injected and device acceptance is pending.  
**Decision date:** 2026-12-01  
**Supersedes:** the provisional multi-engine shortlist language in the Hito 3 technology inventory.

## Decisions

| Production role | Decision | Scope |
|---|---|---|
| 3D scene runtime | **PlayCanvas Engine 2.24.2** | Sole selected 3D runtime target for the next implementation milestone. Use authored GLB assets, actual rigs and named clips. |
| 2D / 2.5D runtime | **PixiJS 8.23.0** | Selected for sprites, layered composition, depth ordering and parallax. |
| Media processing | **FFmpeg / ffprobe** | Independent media-tool boundary; not a renderer and not bundled in this milestone. |
| Alternatives | Three.js and Babylon.js | Comparison-only; not installed or loaded in parallel. No new engine-selection round is planned. |

StoryScript, Visual Bible, StylePackage and CameraTrack remain renderer-neutral contracts. The selected runtimes are injected by the application host; this record does not authorize adding runtime packages or binaries.

## FFmpeg licensing and platform profile

The target distribution profile is FFmpeg LGPL 2.1-or-later shared/dynamic libraries, built with GPL and nonfree components disabled. Do not enable GPL-only libraries or use `libx264`. For H.264, the adapter selects the platform hardware wrapper: `h264_videotoolbox` on iOS and `h264_mediacodec` on Android. AAC uses FFmpeg's native `aac` encoder in this target profile.

Indicative configure policy (not a build command or proof of an actual build):

- `--enable-shared --disable-static --disable-gpl --disable-nonfree`
- No `--enable-gpl`, `--enable-nonfree`, `libx264` or other GPL-only external library.
- Audit every enabled external library and wrapper against the exact pinned FFmpeg release and target platform.
- Preserve license texts and notices, provide corresponding source and build configuration where required, and record source tag/commit, configure flags, compiler, linked libraries, binary checksums and provenance.
- A BSD license on a codec library does not by itself settle patent, distribution or platform-store obligations. Obtain a release-specific legal review before shipping binaries.

Official references reviewed:
- FFmpeg legal/compliance guidance: https://www.ffmpeg.org/legal.html
- FFmpeg license and external-library compatibility (including the GPL status of libx264): https://github.com/FFmpeg/FFmpeg/blob/master/LICENSE.md
- FFmpeg codec registry declarations for the H.264 MediaCodec and VideoToolbox encoder implementations: https://github.com/FFmpeg/FFmpeg/blob/master/libavcodec/allcodecs.c

Platform configure requirements remain **pending verification**, because this repository has not pinned an FFmpeg release or source commit. The following are candidate requirements to verify against that exact source revision, not confirmed build instructions:

- iOS VideoToolbox candidate: `--enable-videotoolbox`.
- Android MediaCodec candidate: `--enable-jni --enable-mediacodec`.

Before declaring either platform supported, pin the FFmpeg tag/commit, inspect that revision's `configure --help` and configure probes, build with the candidate flags, inspect the resulting configuration, confirm the encoder appears in `ffmpeg -encoders`, and run an actual encode/decode fixture on the target OS. If a flag is absent, renamed, or requires additional SDK/toolchain options, update the profile from that build evidence. Until then, the adapter's encoder names are requested targets only; platform compatibility is not established.

This is a target profile only. No FFmpeg build, codec pack, native library or WASM artifact is included or claimed as tested.

## Host integration boundary

The adapter accepts a host-provided `runTool(tool, argv)` bridge. The bridge is not permission to spawn an arbitrary subprocess. iOS requires an in-process native integration compatible with the app sandbox and VideoToolbox; Android requires an in-process/JNI integration compatible with MediaCodec. Neither native bridge is implemented or device-verified by this PR.

## Rationale

- One selected 3D runtime prevents duplicate engine payloads and splits implementation effort.
- PixiJS addresses 2D/2.5D rather than competing for the 3D role.
- Encoding and media validation remain independent of scene rendering.
- The previous adapter contract and CI fixtures do not establish GPU output, real MP4 creation, audio/subtitle composition or device performance; the next milestone must prove those directly.

## Change control

Do not reopen engine selection or add another renderer adapter in the next milestone. A measured blocker must be documented against the acceptance fixture and explicitly approved before changing this decision.
