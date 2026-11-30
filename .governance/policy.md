# Skill governance policy

## Purpose
Make project-specific engineering knowledge persistent across chat sessions and coding agents. The repository, not a temporary conversation, is the source of truth.

## Enforcement model
- `AGENTS.md` is the agent-facing mandatory procedure.
- `skills/core/` contains maintained project Skills.
- `skills/imported/` is for third-party Skills after review.
- `skills/pending-review/` is for downloaded but not yet approved material.
- `skill-registry.json` records provenance, license, commit, digest, scope, and status.
- `.governance/preflight.json` is the per-task proof of consultation.
- `scripts/skill_gate.py` validates the evidence and blocks pull requests that change code without an approved preflight.
- GitHub Actions runs the gate on every pull request.

## What CI can and cannot prove
CI verifies that the required records exist, refer to files in the repository, contain current SHA-256 hashes, and include task-specific applied guidance. CI cannot read an agent's private chain of thought or prove that a model internally understood a Skill. Therefore the record must contain a concise, auditable paraphrase and file-level application mapping; reviewers must inspect it. A dishonest agent can still lie, so branch protection and human review remain necessary.

## Preflight bootstrap exception
Only the initial governance bootstrap may create the governance scaffolding without a pre-existing preflight. This exception is valid only on branch `governance/bootstrap-clean-slate` and must not be reused for product code. Subsequent changes are subject to the normal gate.

## Minimum consultation
Consult at least three relevant Skills per task when three or more are applicable. If fewer genuinely apply, state why, and identify the alternatives searched. The gate allows a documented exception only when `exception_reason` is non-empty and `consulted_skills` is not empty.

## Task record lifecycle
A new task replaces the single active `.governance/preflight.json` record. For completed tasks, append a summary to `.governance/skill-audit.json`. Do not put secrets or private reasoning in either file.

## Imported content review
Imported Skills are initially untrusted. Promotion requires:
1. Upstream repository and exact commit SHA.
2. Recognized license and preserved license text/attribution.
3. SHA-256 of every copied Skill document.
4. Security review for unsafe shell/network/secret instructions.
5. Compatibility review and task-domain classification.
6. Human approval before setting registry status to `approved`.

## Bootstrap branch and cleanup
The bootstrap branch replaces the prior working tree with governance scaffolding while preserving Git history. The default branch is not rewritten. Product source code can be restored later through a separately reviewed PR if the user requests it.
