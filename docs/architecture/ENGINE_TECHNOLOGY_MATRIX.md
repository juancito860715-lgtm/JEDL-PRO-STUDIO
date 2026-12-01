# Engine and technology inventory

**Status:** candidates for evaluation, not adopted dependencies. Select tools by production task and measured capability, not popularity or by forcing every workflow into one engine.

## Evaluation criteria

Score every candidate on: visual quality for required styles; rigging/facial/camera capabilities; deterministic timeline and seeking; audio/subtitles/compositing/export; iOS/Android authoring, preview and rendering separately; offline operation; license/commercial use/redistribution/codecs; maintenance and memory/GPU use; interchange formats; reproducible prototype, CI run, device test and validated output.

A README claim alone is not selection evidence. Record exact version, license source, tested device/browser, supported and unsupported features, and proof.

## Candidate matrix

| Area | Candidates | Role | Mobile/offline considerations | Decision |
|---|---|---|---|---|
| 2D animation | Canvas 2D, SVG, WebGL 2D renderers, Godot 2D, OpenToonz/Krita pipelines | frame-by-frame, cutout rigs, sprites, masks, typography | browser preview may be phone-friendly; DCC may require desktop | keep options open |
| 2.5D | layered Canvas/WebGL, Godot hybrid, Blender multiplane | parallax, depth cards, occlusion, camera moves | profile browser and compositor memory | keep options open |
| Browser 3D | Three.js, Babylon.js | interactive preview, camera, materials, glTF, procedural animation | WebGL/WebGPU support varies; thermal/GPU budgets required | evaluate both; Three.js not exclusive |
| DCC 3D | Blender | modeling, sculpting, UV, PBR, rigging, animation, offline rendering | desktop-class workloads; not assumed phone-native | specialist adapter |
| Game-engine 3D | Godot, Unity, Unreal Engine | realtime scene composition and character animation | licenses, mobile builds, export size and GPU need verification | compare by target |
| Procedural motion | Motion Canvas, Remotion, GSAP, custom deterministic timeline | typography, diagrams, charts, procedural shots | browser preview possible; render target and licensing require tests | focused adapters |
| Timeline interchange | OpenTimelineIO, EDL/AAF/XML where applicable | edit decisions and editorial transfer | interchange is not a renderer; round-trip coverage must be tested | interchange only |
| Video processing | FFmpeg / ffprobe | probe, decode, transform, encode, mux, validation | binary/codec availability and size vary by platform | required capability; platform choice pending |
| Compositing / VFX | Blender compositor, Natron, Fusion, engine-native compositors | keying, rotoscoping, tracking, particles, color | desktop tools not phone-native; browser compositor needs profiling | evaluate by effect class |
| Character assets | glTF/GLB, VRM where useful, engine-specific rigs | portable meshes, materials, skeletons, clips, morphs | mobile budgets need LOD/texture limits and real tests | interchange candidate |
| Motion capture | MediaPipe Pose/Hands/Face Landmarker; reviewed alternatives | phone capture and landmarks | model/device support, privacy and latency measured | evaluate with consent |
| Retargeting | normalized skeleton maps, Blender and engine retargeters | convert capture to rigs, clean keys and contacts | offline refinement may require desktop | build normalized rig contract |
| Audio | Web Audio API, native audio APIs, FFmpeg, DAW interchange | playback, mixing, stems, timing, waveform and mux | browser/mobile latency and codecs require tests | separate adapter and master clock |
| Subtitles / speech | WebVTT, SRT, ASS, word/phoneme timing; local speech tools after review | captions, localization, visemes | subtitles lightweight; speech models may exceed phone budget | timed captions core; ASR optional |
| AI image/video/audio | local models, ComfyUI workflows, Spaces, hosted APIs | optional generation, not required to render projects | models may exceed phone hardware; remote paths need approval | disabled by default |
| Delivery and QA | ffprobe, decode tests, frame sampling, checksums, device playback | validate streams, frames, sync, subtitles, profiles | real target-device tests required | mandatory |

## Proof-of-capability spikes

- **2D/2.5D:** short scene with layered artwork, parallax, cutout character, camera move and alpha export.
- **Browser 3D:** authored GLB character (not primitive stand-ins), environment, rigged animation, camera, materials and mobile preview.
- **DCC bridge:** export the same character/scene through GLB; verify skeleton, clips, morphs, materials and scale in a second viewer.
- **Timeline/video:** deterministic 10–15 second sequence with two shots, audio, subtitles and validated MP4 on a declared target.
- **Mocap:** consented test take with timestamp/calibration, retargeting and foot-contact/occlusion review.
- **Audio/post:** dialogue, music, SFX and subtitles on one clock; verify final mux.
- **Mobile:** authoring, preview and export measured separately on actual iPhone and Android devices.

## Exclusions and guardrails

- Polytale is excluded.
- No tool is installed merely because a Skill mentions it.
- No hosted API, GPU job, credits, paid trial or subscription is part of the default build.
- No engine is described as mobile-ready until a target-device test exists.
- Engine, model, codec and redistribution licenses are separate checks.
- Three.js is one browser 3D candidate, not the whole studio.
