# Priority Skills — Research Only

This directory contains third-party reference Skills selected to address documented capability gaps in the existing repository.

## Current status

- **24 new Skills copied:** 21 Blender-focused and 3 Three.js-focused.
- **15 supporting reference documents copied** from the Blender source collection.
- **All 24 remain PRIORITY / STUDY PENDING.**
- None is marked mastered or production-approved.
- This is a research/documentation addition only; it does not connect these Skills to a JEDL production pipeline.

## Audit and capability map

- [Individual Core and Imported Skill audit](../../docs/research/CORE-IMPORTED-SKILLS-DEEP-AUDIT.md)
- [Master capability and module acceptance matrix](../../docs/research/MASTER-CAPABILITY-COVERAGE-MATRIX.md)
- [First-pass capability audit and remaining gaps](../../docs/research/skills-capability-audit.md)
- [Priority Skills index](PRIORITY-INDEX.md)
- [Sources and provenance](SOURCES.md)

## Status vocabulary

| Status | Meaning |
|---|---|
| PRIORITY / STUDY PENDING | Relevant capability gap; queued for deep study |
| STUDIED | Full document and relevant references reviewed; concepts and limitations explained |
| IMPLEMENTED IN ISOLATION | Technique independently implemented in a controlled test |
| VERIFIED | Tests, compatibility checks, and visual/technical evidence pass |
| MASTERED / READY TO APPLY | Derivation, implementation, tests, failure modes, performance, and repeatable results demonstrated |

A download or a read-through is never sufficient for MASTERED / READY TO APPLY.

## Import boundary

Only upstream `SKILL.md` files and selected Markdown references were copied. Upstream scripts, node assets, binaries and other executable resources were not copied or executed. Some Skills refer to scripts that are not present locally. These are references, not turnkey executable packages.

Before adopting any technique:
1. Read the complete Skill and included references.
2. Inspect upstream scripts and dependencies separately.
3. Check license, attribution, version and target-runtime assumptions.
4. Re-derive critical equations and parameters.
5. Implement an isolated test and capture evidence.
6. Only then consider advancing its status.

## Compatibility warnings

- Blender references target Blender 5.3; do not assume API compatibility with another runner version.
- Three.js references target APIs around r160 onward; check against the exact pinned revision.
- A random camera-shake example is not deterministic and must not be adopted unchanged for offline rendering.
- Optional physics engines and browser/Web Audio behavior require separate dependency, determinism, gesture and offline checks.
