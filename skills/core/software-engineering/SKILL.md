---
id: software-engineering
version: 1.0.0
domains: [architecture, coding, debugging, testing, review]
source: local-original
---

# Software engineering lifecycle

- Clarify acceptance criteria and constraints before implementation.
- Inspect only the files needed for the approved task; map dependencies and public contracts before editing.
- Prefer the smallest coherent change. Keep interfaces explicit and avoid speculative abstractions.
- For defects, reproduce the failure, identify root cause, add a regression test, then fix it.
- Use tests at the appropriate level: unit, integration, browser/device, and end-to-end.
- Validate error paths, malformed inputs, empty states, cancellation, and resource cleanup.
- Review the final diff for unrelated changes, secrets, generated artifacts, licensing, and compatibility.
- Report actual commands and results. Distinguish static inspection from executed tests and CI.
- Never silently weaken tests or delete failing tests to obtain a green build.
