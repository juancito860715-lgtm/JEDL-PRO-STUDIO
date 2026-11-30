---
id: security-supply-chain
version: 1.0.0
domains: [security, dependencies, licenses, ci, supply-chain]
source: local-original
---

# Security and software supply chain

- Treat all third-party repositories, Skills, prompts, scripts, and generated artifacts as untrusted until reviewed.
- Verify canonical upstream, exact commit, license, copyright notices, and SHA-256 before vendoring.
- Review scripts for shell execution, network exfiltration, credential access, destructive commands, and privilege escalation.
- Pin GitHub Actions to immutable commit SHAs where practical; use least-privilege workflow permissions.
- Never echo secrets. Avoid pull-request workflows that expose write tokens to untrusted fork code.
- Validate paths against traversal and symlink attacks before writing imported files.
- Keep a dependency inventory and explain why each dependency is needed.
- Block merges when required validation fails; do not use force push or rewrite protected branch history.
