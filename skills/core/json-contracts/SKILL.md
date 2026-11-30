---
id: json-contracts
version: 1.0.0
domains: [json, schema, validation, data-contracts]
source: local-original
---

# JSON and data contracts

- Treat JSON exchanged between tools, agents, and renderers as a versioned public contract.
- Define required and optional fields, types, enums, units, defaults, and timing semantics.
- Use JSON Schema (Draft 2020-12 where supported) and validate before execution.
- Reject unknown critical fields, invalid references, non-finite numbers, and ambiguous time units.
- Keep IDs stable and references resolvable; define deterministic ordering and conflict rules.
- Provide small valid and invalid fixtures, including missing fields and boundary values.
- Separate narrative intent from executable operations; never evaluate arbitrary code embedded in JSON.
- Make schema migrations explicit and preserve backwards compatibility where required.
