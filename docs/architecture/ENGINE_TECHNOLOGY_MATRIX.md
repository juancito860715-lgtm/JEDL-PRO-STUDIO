# Engine and technology inventory — Hito 3 / Hito 5 decision

**Review date:** 2026-11-30  
**Detailed audit:** [Engine candidate audit and benchmark evidence](ENGINE_CANDIDATE_AUDIT.md)  
**Status:** Decision recorded in Hito 5: PlayCanvas 2.24.2 is the selected 3D runtime target; PixiJS 8.23.0 is the selected 2D/2.5D runtime target; FFmpeg/ffprobe is an independent media boundary. Three.js and Babylon.js are comparison-only. Runtime modules remain host-injected; target-device validation is pending. See [ENGINE_DECISION_RECORD.md](ENGINE_DECISION_RECORD.md).  
**Policy:** baseline must work without subscriptions, paid APIs, credits or hosted GPU services. A free source license does not prove that every codec, model, asset, exporter or commercial use is free.

## 1. Decision summary

JEDL keeps renderer-neutral StoryScript and render-plan contracts, with explicit role-specific runtime choices. No single engine covers all disciplines; the following decisions are final for the current implementation milestone:

1. **2D / layered motion — selected:** PixiJS 8.23.0 is the production adapter target; Canvas/SVG remain simple fallbacks.
2. **3D runtime — selected:** PlayCanvas Engine 2.24.2. The first proof must use authored, licensed, genuinely rigged GLB characters, named animation clips and a real scene; primitive placeholders do not qualify. Three.js and Babylon.js remain comparison-only and are not runtime dependencies.
3. **3D authoring:** Blender is a desktop content-authoring/DCC candidate, not a phone renderer.
4. **Procedural graphics:** Motion Canvas is a focused candidate for diagrams, typography and motion design; its FFmpeg exporter adds a separate dependency and its actual iPhone workflow is unproven.
5. **Native multi-discipline alternative:** Godot remains an optional candidate, not the default. iOS export requires macOS and Xcode; this does not provide an iPhone-native editor workflow.
6. **Timeline interchange:** OpenTimelineIO may be used as an interchange adapter, not as the project runtime or renderer.
7. **Motion capture:** MediaPipe is a candidate for landmark extraction; retargeting, cleanup and facial performance remain separate systems.
8. **Final export:** use a replaceable encoding adapter. WebCodecs cannot be assumed on the user's iOS 18.4.1 Safari target; native platform encoders need a real prototype.

**Selection status:** the Hito 5 architecture decision is complete. The next milestone is a real PlayCanvas device fixture and measured output; do not reopen engine selection or add another adapter unless a measured blocker is documented and explicitly approved.

## 2. Evaluation rules

Every candidate is judged on:
- **Role fit:** which production stages it actually performs, not just what its demos show.
- **Visual ceiling:** authored character quality, rigging, materials, camera, lighting, compositing and continuity.
- **Time model:** deterministic absolute-time evaluation, seeking and frame-accurate scheduling.
- **Media:** dialogue, music, effects, subtitles, alpha, codecs, muxing and output validation.
- **Mobile:** authoring, preview, capture/inference and final rendering assessed separately.
- **Offline/free:** license, dependencies, model/asset terms, network requirements and hidden metering.
- **Engineering:** maturity, maintenance, integration effort, package size, memory/GPU/thermal use and testability.

A candidate cannot pass because it runs on a desktop browser or because a repository contains a sample scene. It must run the same JEDL fixture and produce measurable output on the target class of device.

## 3. Technology comparison

| Production area | Candidate | What it is good for | License / cost evidence | Main limits and decision |
|---|---|---|---|---|
| 2D renderer | **PixiJS** | GPU-accelerated sprites, layered scenes, masks, particles and 2D motion | MIT in upstream repository | WebGL/WebGL2 is the production path; WebGPU is still marked experimental in its renderer guidance. Prototype mobile texture/memory use. **Selected 2D/2.5D target.** |
| 2D primitives | Canvas 2D / SVG | UI-like animation, diagrams, typography, simple compositing and fallbacks | Browser APIs; no engine package license | Not a replacement for a full puppet/character authoring tool. Use as a low-dependency fallback. |
| 2D/2.5D native engine | **Godot** | 2D animation, scene composition, camera and 3D/2D hybrid scenes | MIT | Can export iOS/Android apps, but exporting to iOS requires a Mac with Xcode. Web export is constrained to WebGL 2 Compatibility; not an assumed iPhone authoring solution. **Keep as optional candidate only.** |
| 2.5D | PixiJS layers, Three.js planes, Godot scene layers | Parallax, depth cards, cutout characters, shadows, camera moves and layered effects | Inherits each selected renderer's license | 2.5D is a composition technique, not a standalone engine. Requires explicit depth, occlusion, camera bounds and transparency tests. |
| Browser 3D | **PlayCanvas** | Full web 3D runtime, glTF 2.0, PBR, cameras, animation, particles, physics and compressed asset loading | MIT in upstream Engine | WebGL 2 is the compatibility baseline; WebGPU is optional. Official Skills cover GLB inspection, animation, lighting, draw-call reduction and pixel verification. Independent benchmarks show strong CPU/render submission results, but no iPhone 11 Pro Max proof exists. **Selected 3D target (device proof pending).** |
| Browser 3D | **Three.js** | Custom scene graph, cameras, materials, GLB playback, procedural animation and visual effects | MIT in upstream project | WebGLRenderer uses WebGL 2 and remains the recommended choice for pure WebGL 2; WebGPURenderer is still described as experimental and has non-interchangeable material/post-processing paths. **Comparison-only; not a runtime dependency.** |
| Browser 3D | **Babylon.js** | Full-featured 3D runtime, glTF, cameras, materials, animation and WebGL/WebGPU | Apache-2.0 in upstream repository | Maintains WebGL and WebGPU side by side. Larger framework surface than a minimal renderer; test bundle size, memory and mobile parity. **Comparison-only; not a runtime dependency.** |
| 3D authoring / DCC | **Blender** | Modeling, sculpting, retopology, UV, PBR, rigging, animation, scene layout and offline production | GPL project | Excellent source-authoring role; desktop-class DCC and render workloads are not assumed to run on iPhone. Export reusable GLB assets and validate in a separate runtime. **Specialist tool, not mobile core.** |
| Procedural motion | **Motion Canvas** | Code-driven 2D motion graphics, diagrams, explanatory sequences, timing and frame rendering | License must be checked at pinned upstream revision before adoption | Official renderer exports image sequences; FFmpeg video exporter is described as relatively new and adds FFmpeg/dependency setup. iPhone authoring/export not proven. **Prototype candidate.** |
| Programmatic video | **Remotion** | React-based compositions and automated video rendering | Free license for individuals and eligible small organizations; separate company/automator licensing and usage pricing apply | The Automators offer lists $0.01/render and $100/month minimum for applicable company usage. Do not embed it in JEDL or treat it as universally free. **Conditional; not baseline.** |
| Timeline interchange | **OpenTimelineIO** | Editorial timeline interchange and adapters to editorial formats | Apache-2.0 | It is an API/interchange format, not a renderer, editor UI, encoder or full StoryScript replacement. **Optional interchange adapter.** |
| Character rigging | Blender rig + glTF/GLB, runtime-specific animation systems | Authored skeletons, skinning, animation clips, morph targets and reusable characters | Blender GPL; glTF is a format; each model/texture has its own rights | No universal rigging tool is selected. Define canonical axes, rest pose, joint map, root motion, clips, facial morphs and validation fixtures. |
| Motion capture | **MediaPipe Tasks** | Pose, hand and face landmarks from camera/video input | Apache-2.0 repository license; task model files and model terms must also be recorded | Landmarks are not finished animation. Need calibration, timestamps, confidence, occlusion handling, cleanup, retargeting and consent. Measure latency, battery and thermal load. **Capture candidate only.** |
| Audio preview / processing | Web Audio API; native iOS/Android audio APIs | Timeline playback, cue scheduling, gain, mixing preview and synchronization | Browser/native platform APIs | Web Audio availability does not prove low-latency multitrack mixing, mastering or MP4 mux. Build a shared sample clock and test real devices. |
| Editing interchange | OpenTimelineIO plus JEDL timeline | Cuts, tracks, transitions and editorial handoff | Apache-2.0 for OTIO | JEDL StoryScript remains canonical. OTIO is an optional translation layer; round-trip loss must be reported. |
| Compositing / VFX | Blender compositor; renderer-native passes/shaders; dedicated desktop compositors | Keying, masks, tracking, particles, depth, color and layered integration | Per-tool licensing differs; Blender GPL | No single phone-ready compositor has been proven. Start with explicit render layers/passes and deterministic effects; profile mobile memory. |
| Video encoding | **FFmpeg / ffprobe** | Probe, decode, filter, encode, mux, inspect and validate media | LGPL 2.1+ baseline; optional GPL components change obligations | Build configuration and linked codecs determine actual license. Binary size, hardware acceleration, iOS packaging and codec rights need separate review. **Selected independent media boundary; build and device integration remain unimplemented.** |
| Browser encoding | **WebCodecs** | Low-level audio/video encode/decode when browser and codec support exist | Web platform API | Safari on iOS 16.4–18.7 is listed as partial; iOS 18.4.1 is therefore not a safe baseline. Must feature-detect codec support and have a non-WebCodecs route. |
| AI generation | Local model runtimes; optional remote providers | Optional image/video/audio generation | Every model, weights file, dataset, runtime and service has separate terms/costs | No verified offline, high-quality text/image-to-video runtime for iPhone is established here. Hosted GPU/API paths violate the default no-paid-service requirement and stay disabled. |

## 4. Independent benchmark evidence (not device acceptance)

Two independent benchmark projects now provide useful evidence for candidate prioritization:

- [endel/webgpu-webgl-benchmarks](https://github.com/endel/webgpu-webgl-benchmarks): three.js r187, PlayCanvas 2.24.1, Babylon.js 9.36.0, Babylon Lite 1.39.3 and PixiJS 3D 0.1.0 were compared on an Apple M1 Pro using Chrome 155 and Safari 26, with roughly 3,400 runs and three timing repeats per cell. PlayCanvas performed strongly in first-frame and lit/shadowed scene tests; the benchmark itself warns that results come from one machine. The report's own conclusion distinguishes PlayCanvas, Three.js, Babylon.js and the limited PixiJS 3D 0.1 feature set. [Method and results](https://github.com/endel/webgpu-webgl-benchmarks/blob/main/README.md#results).
- [mvaligursky/web-engines-compare](https://github.com/mvaligursky/web-engines-compare): PlayCanvas 2.23.0, Three.js r186 and Babylon.js 9.29 were compared on M4 Max, Windows RTX 2070 and Android Pixel 8 Pro using Chrome 154. In the published CPU draw-call test, PlayCanvas has the lowest per-draw CPU time in the listed WebGL2/WebGPU columns. This is a CPU submission test, not a full cinematic or GPU/thermal benchmark. [Method and results](https://github.com/mvaligursky/web-engines-compare#results).

These benchmark results were part of the pre-decision evidence considered before Hito 5. The formal Hito 5 decision now selects PlayCanvas for 3D and PixiJS for 2D/2.5D. Neither benchmark proves the user's iPhone 11 Pro Max / iOS 18.4.1 performance, JEDL's complete StoryScript, the 22-style catalog, lipsync or final MP4 export; those are covered by the next device acceptance fixture.

## 5. Mobile runtime assessment

The user's known test target is **iPhone 11 Pro Max, iOS 18.4.1**. This is a target for validation, not proof that the app has already been tested there.

| Capability | iPhone 11 Pro Max / iOS 18.4.1 assessment | Engineering consequence |
|---|---|---|
| WebGL 2 | Candidate browser graphics path; still requires an actual scene test in Safari/WebView | Use conservative WebGL2 baseline for first browser prototype; test texture formats, context loss, transparency and GPU memory. |
| WebGPU | Can I use lists Safari 17.4–18.7 as disabled by default; support appears in Safari 26+ | Do not make WebGPU mandatory for this iOS 18 device/software target. |
| WebCodecs | Safari iOS 16.4–18.7 is partial | Treat browser MP4 encoding as unavailable until exact codec configuration passes on device. |
| Web Audio | Broad Safari iOS support is listed | Useful for playback/preview, but multitrack performance, background behavior, latency and final mux still require testing. |
| Native iOS export | Godot's iOS export documentation requires macOS + Xcode | A GitHub Actions Linux job cannot replace the complete iOS signing/build/deploy workflow. |
| Android | Browser, OS, GPU and codec combinations vary by manufacturer | Build a device capability matrix; do not generalize from one Android device. |

### Four separate mobile budgets

1. **Authoring:** JSON editing, metadata, shot planning, asset browsing and save/recovery.
2. **Preview:** interactive low/medium quality scene playback with proxy assets and predictable fallbacks.
3. **Capture/inference:** camera permission, capture frame rate, inference latency, thermal/battery use and consent.
4. **Final render/export:** full resolution, frame count, compositing, audio mux, disk space, codec support and independent file validation.

The application must never infer that a phone capable of preview can also render a complete 1080p/4K project. Quality tiers, cancellation, proxy workflows and safe failure are mandatory.

## 6. Selected adapter roles and first device proof

| Adapter boundary | Selected role / next proof | Acceptance fixture |
|---|---|---|
| 2D / 2.5D | PixiJS 8.23.0; Canvas/SVG fallback only | Cutout character, multiple depth layers, parallax, masks, alpha and camera move |
| 3D runtime | PlayCanvas Engine 2.24.2 only; Three.js/Babylon.js comparison-only | Same authored GLB, two characters, environment, camera cut, materials, animation and facial morph |
| DCC import | Blender → GLB | Verify skeleton, clips, morph targets, textures, units, orientation and license manifest before PlayCanvas device fixture |
| Procedural graphics | Motion Canvas | Timed typography/diagram, deterministic frame seek, image sequence and audio offset; verify FFmpeg exporter separately |
| Mocap | MediaPipe Tasks + normalized retarget contract | Consented capture with timestamps, occlusion flags, calibrated skeleton and reviewable retarget result |
| Audio | Web Audio preview + platform audio adapter | Dialogue/music/SFX/subtitles on a common clock; measure drift, interruption and output mux |
| Video delivery | FFmpeg/ffprobe independent media boundary plus host-native in-process bridge | Produce a real MP4, reopen independently, verify codecs, duration, frame count, audio/subtitle sync and checksum |
| Editing interchange | OTIO translation | Import/export a small timeline and report every unsupported or lossy feature |

## 7. Device proof and regression evidence protocol

The next PlayCanvas device proof and subsequent regression runs must use the same fixture and report:
- source commit/version and dependency lock;
- exact license files, notices, model/asset terms and codec configuration;
- installed runtime/package size and peak resident memory;
- scene load time, preview frame rate, dropped frames and context loss;
- seek determinism at arbitrary frame indices;
- supported cameras, materials, transparency, rig clips, morph targets and audio cues;
- offline behavior with network disabled;
- output file, metadata, decode scan, audio/subtitle synchronization and SHA-256;
- exact device, OS, browser/WebView, thermal state and test procedure;
- known failures and unsupported features.

A CI pass proves reproducible code checks on the runner; it does not prove phone performance or successful export on a physical device.

## 8. Explicit exclusions

- Polytale remains excluded; no source, UI, dependency or workflow from it is reintroduced.
- No runtime engine package or binary is installed or bundled by this corrective PR; the next milestone exercises the already selected PlayCanvas adapter with an explicitly provisioned test host.
- No AI model, API provider, hosted GPU, paid trial, subscription or credit path is enabled.
- No model/asset/codec license is cleared by the engine's own license.
- No claim is made that iPhone 11 Pro Max can perform desktop-class 3D rendering, AI video generation or unrestricted MP4 encoding.
- Imported Skills remain reference material only.

## 8. Evidence sources

Official or primary sources reviewed on 2026-11-30:

- [Godot license](https://godotengine.org/license/) — MIT.
- [Godot platform support](https://docs.godotengine.org/en/latest/about/list_of_features.html) and [iOS export requirements](https://docs.godotengine.org/en/latest/tutorials/export/exporting_for_ios.html).
- [Three.js upstream license](https://github.com/mrdoob/three.js/blob/dev/LICENSE), [WebGLRenderer](https://threejs.org/docs/pages/WebGLRenderer.html) and [WebGPURenderer status/fallback](https://threejs.org/manual/pages/webgpurenderer).
- [Babylon.js upstream license](https://github.com/BabylonJS/Babylon.js/blob/master/license.md) and [WebGPU support guidance](https://doc.babylonjs.com/setup/support/webGPU).
- [PixiJS upstream license](https://github.com/pixijs/pixijs) and [renderer guidance](https://pixijs.com/guides/components/renderers/).
- [Blender project and GPL statement](https://www.blender.org/about/).
- [Motion Canvas rendering](https://motioncanvas.io/docs/rendering/) and [FFmpeg video exporter](https://motioncanvas.io/docs/rendering/video/).
- [Remotion license/pricing](https://www.remotion.dev/docs/license/pricing) and [terms](https://www.remotion.dev/docs/terms).
- [OpenTimelineIO upstream](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) and [Apache-2.0 license](https://github.com/AcademySoftwareFoundation/OpenTimelineIO/blob/main/LICENSE.txt).
- [MediaPipe upstream license](https://github.com/google-ai-edge/mediapipe/blob/master/LICENSE) and [official vision tasks](https://ai.google.dev/edge/mediapipe/solutions/vision).
- [FFmpeg legal/licensing guidance](https://ffmpeg.org/legal.html).
- [WebCodecs browser support](https://caniuse.com/webcodecs), [WebGPU browser support](https://caniuse.com/webgpu) and [Web Audio browser support](https://caniuse.com/audio-api).

**Evidence limitation:** this is a documentation and licensing review, not a benchmark. License claims must be rechecked against pinned revisions before dependencies are added; physical-device spikes are still required.


## 8. Engine-specific Skills imported

- [PixiJS v8 reference Skill](../../skills/imported/pixijs/SKILL.md): official PixiJS agent Skill, curated for 2D/2.5D only; upstream commit and MIT license are pinned in its source manifest.
- [PlayCanvas Engine reference Skill](../../skills/imported/playcanvas-engine/SKILL.md): selected official Engine Skills curated for direct Engine integration, GLB inspection, animation, lighting, performance and pixel QA; upstream commit and MIT license are pinned.
- Existing core Skills remain authoritative for engine-neutral video engineering, rigging, audio, cinematography, asset rights and delivery QA.
- No Babylon-specific third-party Skill was installed: the discovered Babylon Toolkit package is not the Babylon.js Engine Skill and brings Unity/Blender assumptions. Babylon remains supported by its official documentation and the existing core Skills until a suitable first-party Skill is verified.


## 9. Adapter integration boundary — Hito 5

- **PlayCanvas 2.24.2** is the selected 3D adapter target. The host owns the single Engine application and supplies its runtime module, registered component systems (camera, render, anim, container) and offline GLB asset resolver. The adapter binds actual container resources and named animation tracks; missing rigs/clips fail explicitly.
- **PixiJS 8.23.0** is the 2D/2.5D adapter target. The host supplies the runtime and image/texture resolver. WebGL is the requested baseline; WebGPU is not required. Depth order, parallax and sprite frame selection use scene data and absolute microsecond time.
- **Three.js and Babylon.js** remain comparison-only adapter candidates. They are not installed, imported or loaded concurrently. A future comparison must use the same render plan and authored assets.
- **FFmpeg/ffprobe** is an independent media-processing and validation adapter. It accepts generated argument arrays through a host process bridge; it has no dependency on PlayCanvas/PixiJS and never evaluates project-provided shell commands. The actual FFmpeg build and LGPL/GPL configuration must be audited before distribution.
- Runtime versions are pinned as host integration targets: PlayCanvas 2.24.2 and PixiJS 8.23.0. No engine is bundled by this core package; the host injects the single runtime it owns.
- CI validates translation, lifecycle contracts and fake-runtime behavior. It does not prove real WebGL output, mobile performance, thermal stability, real ffmpeg availability or a valid exported MP4. Those remain device/integration gates.
