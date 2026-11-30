# JEDL-PRO-STUDIO — Skill-governed workspace

This repository is being reset to a durable, auditable engineering workspace. Every coding task must complete the Skill preflight described in [AGENTS.md](AGENTS.md) before application source inspection or implementation.

## Start a task
```bash
python scripts/skill_gate.py prepare --task-id TASK-001 --task "Implement JSON scene validation"
``
Read every suggested Skill completely. Then fill `.governance/preflight.json` with actual consultation evidence, intended files, risks and tests, and set `status` to `approved`. Only then inspect or modify application code.

Validate locally:
```bash
python scripts/skill_gate.py validate
python -m py_compile scripts/skill_gate.py scripts/vendor_skills.py
``

## Third-party Skill catalogs
The registry tracks the requested collections and additional specialist sources. Candidate documents can be copied into `skills/pending-review/` with the **Discover and vendor relevant Skills** GitHub Actions workflow. They are not trusted or approved merely because they were downloaded. Review source, commit, license, attribution, SHA-256 and content before promotion.

## Enforcement limits
GitHub Actions can block pull requests whose evidence is missing or stale. It cannot prove an AI model's internal understanding or stop an owner with bypass permissions from changing repository settings. Protect `main` with required status checks and restrict bypass in GitHub repository settings.
