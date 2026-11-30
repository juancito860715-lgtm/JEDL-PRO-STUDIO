# JEDL-PRO-STUDIO — Skill-governed animation workspace

This repository is a durable, auditable Skill-governed engineering workspace. Every coding task must complete the Skill preflight described in [AGENTS.md](AGENTS.md) before application source inspection or implementation.

## Start a task
```bash
python scripts/skill_gate.py prepare --task-id TASK-001 --task "Analyze a reference video and plan a MediaPipe motion capture pipeline"
``
Read every suggested Skill completely. Then fill `.governance/preflight.json` with actual consultation evidence, intended files, risks and tests, and set `status` to `approved`. Only then inspect or modify application code.

Validate locally:
```bash
python scripts/skill_gate.py validate
python -m py_compile scripts/skill_gate.py scripts/vendor_skills.py
python -m json.tool skill-registry.json
``

## Animation-studio Skill library

The local Skills are engine-independent wherever possible and cover:

- **Story and direction:** cinematography, editing, storyboards, shot breakdown, timing and continuity.
- **Video reverse engineering:** reference-video metadata, cut detection, shot grammar, camera/motion analysis, pacing, audio cues and original shot-plan extraction.
- **Video engineering:** FFmpeg concepts, frame/timebase discipline, codecs, muxing, transcoding and export validation.
- **2D / 2.5D / procedural animation:** frame-by-frame, cutout rigs, sprites, parallax, motion graphics, simulations and shaders.
- **3D and characters:** Three.js, Blender, rigging, skinning, IK, animation clips, facial blendshapes and glTF.
- **Motion capture:** MediaPipe Pose/Hands/Face Landmarker, landmark validation, smoothing, skeleton mapping, retargeting and keyframe cleanup.
- **VFX and reconstruction:** compositing, keying, rotoscoping, tracking, photogrammetry, depth estimation, mesh cleanup and scene reconstruction.
- **Audio and speech:** dialogue editing, music/SFX, mixing, subtitle timing and lip sync.
- **AI video:** reference-guided generation, continuity checks, model/license tracking and offline/online trade-offs.
- **Production and QA:** asset manifests, versioning, dailies, render checks, delivery validation and reproducibility.

## Third-party Skill catalogs
The registry tracks the requested `sickn33/agentic-awesome-skills` and `wshobson/agents`, plus specialist sources. In particular, [VisualxIntelligence/motion-tools-and-skills](https://github.com/VisualxIntelligence/motion-tools-and-skills) is a broad multi-engine motion-design collection spanning Blender, Remotion, HyperFrames, Unreal, ComfyUI, video analysis, audio, captions and QA. Its upstream README reports an MIT license; each imported folder and any nested dependency still requires review.

Candidate Skills are copied into `skills/pending-review/` with source commit, license and SHA-256 evidence. They are not trusted or approved merely because they were downloaded. The official [MediaPipe vision documentation](https://ai.google.dev/edge/mediapipe/solutions/vision) is referenced by the local MediaPipe Skill; the MediaPipe SDK itself is not copied into this repository.

## Rights, safety and practical constraints
Reference-video analysis is for user-provided, public-domain or appropriately licensed material. It extracts general production techniques to create an original plan; it does not bypass DRM or copy protected footage, dialogue, music, logos or character designs. MediaPipe capture of people requires appropriate consent and careful handling of pose/face data.

Mobile capture and mobile rendering are separate capabilities. A phone may capture/infer landmarks while higher-quality retargeting, simulation or final rendering may require a desktop/cloud runner; the Skill workflow must state the actual hardware and licensing requirements.

## Enforcement limits
GitHub Actions validates preflight records, paths, hashes and task-specific application evidence. It cannot prove an AI model's internal understanding or prevent an owner with bypass permissions from changing repository settings. Protect `main` with required status checks and restrict bypass.
