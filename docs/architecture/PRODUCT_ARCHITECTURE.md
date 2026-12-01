# JEDL-PRO-STUDIO — Product architecture

**Status:** architecture proposal, milestone 1  
**Contract baseline:** StoryScript 0.1.0  
**Repository:** this repository remains the single home for product source, documentation, governance and Skills.

## 1. Product definition

JEDL-PRO-STUDIO is a mobile-first audiovisual production studio driven by a structured narrative timeline. A project describes story, scenes, characters, assets, actions, camera direction, audio, subtitles, visual effects and delivery profiles. The application validates the project, resolves assets, constructs scenes through replaceable production adapters, previews the result and renders/export packages that are independently validated.

The product is not a Three.js-only editor, not a Polytale fork and not a wrapper around a paid generation service. It must support multiple production disciplines and render technologies behind stable contracts.

## 2. Product constraints

1. **Phone-first operation:** authoring and project management must work on iPhone and Android. Preview, capture and final rendering are separate capabilities; complex final renders are not assumed to run locally on every phone.
2. **No paid dependency by default:** no subscription, paid API, credits, remote GPU or model endpoint is required for the baseline product. Optional integrations require explicit approval and cost/privacy/license review.
3. **Offline-capable core:** authoring, schema validation, asset cataloguing and supported preview/export paths should work offline after required assets are present.
4. **Engine neutrality:** StoryScript and project data are independent of Three.js, Blender, Godot, Unity, Unreal, Remotion, Motion Canvas and FFmpeg.
5. **Reproducibility:** stable IDs, integer timeline units, pinned tool versions, asset hashes, deterministic seeds and explicit export settings.
6. **Rights and privacy:** every imported asset has provenance and rights status. Reference media must be user-provided, public-domain or appropriately licensed. Capture of other people requires consent.
7. **No arbitrary execution:** JSON is declarative data. It never contains executable JavaScript, Python, shell commands, expressions or remote code.
8. **Reviewable delivery:** no claim of successful rendering or production readiness without a real output, independent validation, CI and device evidence.

## 3. Architectural layers

```text
Mobile / Web UI
  ├─ Dashboard, editor, galleries, timeline, preview, export
  └─ Responsive controls, accessibility, offline project cache
          |
Application orchestration
  ├─ Project lifecycle and command validation
  ├─ Task queue, progress, cancellation and recovery
  └─ Capability registry (what this device/adapter can do)
          |
Engine-neutral production core
  ├─ StoryScript parser + JSON Schema + semantic validator
  ├─ Scene graph and deterministic timeline scheduler
  ├─ Character / rig / animation / continuity model
  ├─ Asset registry, provenance, rights and dependency graph
  ├─ Camera / shot / transition model
  ├─ Audio / dialogue / subtitle / viseme clock
  ├─ Compositing / VFX graph
  └─ Render plan, QA rules and delivery manifest
          |
Adapter interfaces
  ├─ 2D / 2.5D renderer
  ├─ Real-time 3D renderer(s)
  ├─ DCC / offline scene adapter
  ├─ Motion-capture and retargeting adapter
  ├─ Audio and video processing adapter
  ├─ Compositing / VFX adapter
  └─ Optional AI provider adapter (disabled by default)
          |
Execution backends
  ├─ On-device browser/native runtime
  ├─ Local media pipeline where platform APIs permit
  └─ Optional remote runner only after explicit approval
```

The UI never talks directly to renderer-private scene objects. It sends typed commands to the application layer. Adapters consume normalized, validated production plans and return previews, artifacts and structured diagnostics.

## 4. Module boundaries

| Module | Responsibility | Owns | Must not own |
|---|---|---|---|
| Project core | Lifecycle, IDs, versions, migrations | project metadata and settings | renderer-specific state |
| Narrative & StoryScript | Story beats, scenes, event schedule | schema, parser, semantic validation | arbitrary code execution |
| Scene system | Scene composition, entities, transforms, camera rigs | scene graph, references, layer order | final video encoding |
| Direction & reference analysis | shot plans, evidence, visual grammar, continuity notes | shot metadata, confidence, timecodes | copying protected footage |
| Asset registry | identity, import, hashes, rights, dependencies | manifests, proxies, thumbnails | large binary blobs in Git by default |
| Visual production | 2D, 2.5D, 3D, procedural visuals | adapter-neutral visual descriptions | project narrative authority |
| Character system | characters, rigs, clips, facial controls | rig profiles, retarget maps, appearance presets | engine-specific mutation in core |
| Motion capture | capture, landmarks, cleanup, retargeting | takes, calibration, confidence, provenance | silent source-take overwrite |
| Timeline & editing | tracks, timing, cuts, transitions, continuity | integer-time schedule, edit decisions | implicit frame-rate assumptions |
| Audio & dialogue | voice, music, SFX, mixing, subtitles, visemes | cues, stems, timing and rights | separate unsynchronized clocks |
| Compositing & VFX | layers, mattes, tracking, effects, color | graph and dependencies | hidden nondeterministic settings |
| Render & delivery | render jobs, encoding, mux, QA, profiles | job manifest, output checksums | success claims without output |
| Device runtime | capability discovery and resource budgets | measured GPU/memory/storage/thermal limits | identical performance promises |
| Optional AI connectors | model/provider jobs | provider adapter and approvals | mandatory dependency or silent upload |

## 5. Scene and timeline model

A project contains ordered scenes. Each scene contains declared entities, cameras and typed events. Events are declarative: at a specific time they change a transform, trigger an animation clip, select a camera shot, play an audio cue, show a subtitle, trigger an effect or transition between scenes.

- Canonical time is **integer microseconds** (atUs and durationUs). Floating-point seconds are not accepted in the interchange contract.
- The project declares a rational frame rate (numerator / denominator). A renderer maps microseconds to frame indices with a documented rounding policy; it does not accumulate floating-point delta time.
- Audio remains on the same master clock and maps to integer sample positions using the declared sample rate.
- Event order is deterministic: atUs, then stable id. Events at the same timestamp are allowed; conflicting writes to the same property must be rejected or resolved by a documented priority rule.
- Scene boundaries, crossfades and transitions are explicit. A scene cannot silently extend beyond its declared duration.
- The schema checks shape and types. A semantic validator must additionally resolve every asset, character, camera, scene and clip reference; check time ranges; detect duplicate IDs; and report overlaps/conflicts.
- Rendering a frame at time T must be seekable and reproducible without depending on previously rendered frames.

The first version is a small stable contract, not a complete screenplay language. It will grow through versioned migrations and compatibility fixtures.

## 6. Engine adapter boundary

Every engine or external media tool is an adapter, never the source of truth. An adapter declares supported asset/scene/event types, platforms and tested versions, preview and offline-render capabilities separately, animation/camera/audio/subtitle support, formats, resource limits, license, redistribution terms, determinism and known gaps.

The adapter receives a validated normalized scene package and returns either a preview handle or an artifact manifest plus structured diagnostics. Missing capabilities must fail explicitly or use a documented fallback; events may not be silently dropped.

## 7. Asset and continuity system

Assets use stable IDs, not filenames or hard-coded absolute paths. Each record includes kind, URI, source, rights status, license/attribution where known, content hash, version and dependency links. Characters, rigs, environments, props, textures, audio, shots, proxies and renders are independently versioned.

A visual bible stores approved character appearance, wardrobe, proportions, palette, environment, lighting and camera conventions. Scenes reference canonical character/environment IDs; engine-specific derivatives link back to canonical sources and versions.

Large media, render caches and model weights are not committed to Git by default. Git stores code, schemas, compact fixtures, metadata and small licensed samples. Heavy artifacts use a replaceable storage interface.

## 8. Mobile runtime model

The app distinguishes four capability tiers:

1. **Authoring:** project editing, asset metadata, schema checks and shot planning.
2. **Preview:** interactive proxy playback at a measured quality tier.
3. **Capture/inference:** camera, audio and supported landmark capture with permissions and consent.
4. **Final render:** full-resolution offline rendering, compositing and encoding.

A device profile measures supported APIs, memory, GPU, storage, hardware codecs, frame rate, thermal throttling and battery impact. The app chooses a quality tier or explains why a job must be simplified. It never silently uploads a project or media to a cloud runner.

## 9. Security, licensing and AI policy

- Imported Skills are references; they are not installed or executed automatically.
- Third-party packages and engines are evaluated for license, maintenance, security, device support, offline behavior and redistribution.
- AI model adapters are optional and disabled by default. Model weights, base model, LoRA, datasets, service terms and output rights are checked independently.
- No API keys or provider secrets are placed in client bundles, project JSON, logs or fixtures.
- Before remote processing, the user sees provider, data sent, privacy implications and cost/quota. No paid action occurs without explicit approval.
- Reference analysis records observations and uncertainty, then creates an original plan; it does not reproduce protected expression or bypass access controls.

## 10. Acceptance gates before implementation

- Module ownership and adapter boundaries reviewed.
- StoryScript schema and example validated by a Draft 2020-12 validator.
- Semantic validation rules specified with positive and negative fixtures.
- Engine inventory has an evidence-backed scorecard and license/runtime checks.
- Target-device capability tests defined for iPhone and Android.
- CI checks schema, fixtures, preflight and documentation.
- Next implementation milestone has bounded scope and measurable acceptance criteria.

This is a design baseline, not evidence that a renderer, editor or export feature has already been implemented.
