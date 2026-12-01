# JEDL AI Capability Catalog

**Review date:** 2026-11-30  
**Status:** research catalog; no model is installed, executed, purchased or approved by this document. CI validation is enforced by the Hito 5 governance workflow while this milestone is stacked.

This catalog covers the entire production pipeline—not only Three.js. The machine-readable source of truth is [ai-capability-catalog.json](./ai-capability-catalog.json).

## 1. The distinctions that matter

- **Local execution:** weights and runtime are on hardware under our control. After downloads, a truly offline path must work with network access disabled.
- **Open weights:** downloadable parameters. This does not automatically mean open-source licensing, commercial-use permission, or low hardware requirements.
- **Hosted/free quota:** the browser may be free to open, but inference runs on someone else's GPU and may be queued, capped, account-gated or changed.
- **Commercial hosted:** API, subscription, credits or metered compute. Always opt-in with a maximum spend.
- **Agent framework:** coordinates steps and tools; it is not the underlying model and does not provide free inference.
- **Model/runtime/framework/provider are separate catalog objects.** A model checkpoint, a runtime such as Ollama, a graph engine such as ComfyUI and an API vendor must never be conflated.

## 2. Local models and realistic mobile fit

| Capability | Candidates | Offline status | Practical hardware |
|---|---|---|---|
| Story planning / JSON | Gemma 3n E2B/E4B; small Qwen3 variants | Yes, after model/runtime download | Phone-edge is plausible for supported variants; benchmark exact device |
| Transcription | Whisper tiny/base/small | Yes | Tiny/base are the starting point for constrained hardware; official GPU memory estimates are not phone RAM guarantees |
| Narration | Piper + individually licensed voice models | Yes | CPU/edge possible with a suitable packaged runtime |
| Pose extraction | MediaPipe Pose Landmarker | Yes | Strong mobile candidate; Android/iOS guides exist |
| Image generation | Stable Diffusion 1.5 / SDXL | Yes | Desktop GPU; not a practical default on a phone |
| Video generation | WAN 2.2 TI2V-5B; selected LTX Video 2.x | Yes | Workstation-class GPU; not phone-native |
| 3D asset generation | Hunyuan3D 2.1; TRELLIS.2 | Yes | Workstation/server GPU; model-specific VRAM is substantial |
| Music | ACE-Step 1.5 | Yes | Local desktop/Mac/AMD/Intel/CUDA configurations; not a phone default |

**Phone-first conclusion:** prioritize on-device planning with a small language model, pose extraction, lightweight transcription and playback/editing. Treat diffusion image/video generation and high-fidelity 3D generation as separate workstation workloads unless a genuinely local mobile benchmark proves otherwise.

## 3. Open weights do not equal open hardware access

Selected reference points from official documentation:

- Gemma 3n E2B/E4B is explicitly positioned for mobile devices; check Google's Gemma terms and the exact runtime/model variant.
- Whisper lists approximate GPU VRAM requirements from about 1 GB for tiny/base up to about 10 GB for large; these are not direct estimates of phone memory.
- WAN 2.2 includes a 5B TI2V model described for 720p/24fps and consumer GPU use such as an RTX 4090. This is a workstation route, not an iPhone route.
- LTX Desktop documents 24 GB+ NVIDIA VRAM as recommended for Windows/Linux local generation; Apple Silicon local support has separate OS and unified-memory constraints.
- Hunyuan3D 2.1 reports approximately 10 GB VRAM for shape, 21 GB for texture and 29 GB for combined shape + texture.
- TRELLIS.2 states Linux-tested and at least 24 GB NVIDIA GPU memory, verified on A100/H100.
- ACE-Step 1.5 provides local configurations spanning low-VRAM offload/quantization to much larger XL configurations. Read the current hardware matrix before selecting a checkpoint.

These values are model/version/workflow-specific, not guarantees. Resolution, frame count, context length, precision, quantization, offload, batch size and other loaded models change the requirement.

## 4. Hosted and commercial services

### Hugging Face

Spaces and ZeroGPU can make a model demo accessible from a phone browser, but the model executes remotely. ZeroGPU has daily quota and queue rules; dedicated Space hardware can be billed. A public Space is not proof that the model is downloadable or locally executable.

### Commercial image/video

Runway, Kling, Google Veo, OpenAI services and fal.ai are examples of hosted provider lanes. Availability, model names, pricing, regional access and output terms change. They are **disabled by default** in JEDL's architecture.

### Commercial voice/transcription

ElevenLabs and AssemblyAI are examples of hosted speech services. They may require subscription, credits or metered API use. Voice rights, consent, data retention and secure key handling are mandatory review items.

**No automatic fallback:** if a local model is unavailable, the pipeline must stop and ask for a choice. It must never silently send prompts, photos, voices or video to a paid provider.

## 5. Agent orchestration for the full production

The most useful candidates are:

- **LangGraph:** stateful, resumable agent workflows with human approval points.
- **CrewAI:** role-based agent/task delegation; guard against multiplying model calls.
- **n8n:** workflow automation, webhooks, queues and notifications; not a reasoning model.
- **MCP:** standard interface for connecting an agent to approved tools; each server still needs permission and security review.
- **ComfyUI:** node-graph execution for image/video/audio/3D model pipelines; custom nodes must be audited.

Recommended JEDL roles: Director → Storyboard → Asset Manager → Character/Motion → Audio → Renderer → Quality Control. Each stage should exchange validated, versioned JSON and artifact references rather than unstructured chat alone.

## 6. Recommended JEDL architecture

1. **Mobile shell:** project browser, script editor, asset picker, preview, timeline and export controls.
2. **Local intelligence:** small language model for planning/JSON; local pose and transcription where supported.
3. **Deterministic scene engine:** consumes JSON and renders scenes, cameras, character animation, audio and subtitles without requiring generative APIs.
4. **Optional workstation worker:** ComfyUI/WAN/LTX/Hunyuan3D/ACE-Step when a user has suitable hardware.
5. **Optional hosted adapters:** disabled until the user approves provider, model, operation, uploaded inputs and spend ceiling.
6. **Agent coordinator:** state machine with approvals, budget caps, retry limits and provenance records.
7. **CI governance:** validate catalog structure, model IDs, license-review fields, hardware classification and the no-auto-execute rule.

## 7. Admission rules

- No auto-install, auto-execution, credit spending or media upload.
- Never put API keys in app/browser code, Git, prompts or logs.
- Audit model, LoRA, VAE, voice, dataset, custom node and output terms independently.
- Record exact checkpoint ID, revision/hash, license, runtime version, hardware, settings and output provenance.
- Treat third-party Skills and custom nodes as untrusted until reviewed.
- Re-check prices, quotas, model availability and license terms at use time.

## 8. Official references

- [Gemma models and mobile variants](https://gemma.ai/models/)
- [Whisper model sizes and approximate VRAM](https://github.com/openai/whisper)
- [WAN 2.2 repository](https://github.com/Wan-Video/Wan2.2)
- [LTX Desktop hardware compatibility](https://github.com/Lightricks/LTX-Desktop)
- [Hunyuan3D 2.1 model zoo and VRAM](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1)
- [TRELLIS.2 requirements](https://github.com/microsoft/TRELLIS.2)
- [ACE-Step 1.5 hardware matrix](https://github.com/ace-step/ACE-Step-1.5)
- [MediaPipe Pose Landmarker](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker)
- [ComfyUI model support](https://github.com/Comfy-Org/ComfyUI)
- [Ollama GPU support](https://github.com/ollama/ollama/blob/main/docs/gpu.mdx)
- [Hugging Face Spaces](https://huggingface.co/docs/hub/spaces-overview)
- [Hugging Face ZeroGPU quotas](https://huggingface.co/docs/hub/main/spaces-zerogpu)
- [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)
- [MCP specification](https://modelcontextprotocol.io/)

---
This is a planning and classification catalog, not a legal opinion, hardware benchmark, or approval to use any provider.
