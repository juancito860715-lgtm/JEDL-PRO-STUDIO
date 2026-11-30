---
id: ai-ml-engineering
version: 1.0.0
domains: [ai, ml, agents, models, evaluation]
source: local-original
---

# AI and ML engineering

- Separate model inference, orchestration, validation, storage, and user-facing presentation.
- Treat model output as untrusted input; validate against a schema before any downstream action.
- Record model/provider/version, parameters, provenance, evaluation data, and reproducibility limits.
- Evaluate quality with representative test cases, negative cases, regression sets, and measurable criteria.
- Distinguish deterministic application logic from probabilistic model output.
- Design graceful failure paths for unavailable models, network loss, rate limits, and malformed outputs.
- Never put API keys or personal data in prompts committed to the repository, fixtures, logs, or telemetry.
- Prefer local/offline options when required by product constraints; state hardware and quality trade-offs honestly.
