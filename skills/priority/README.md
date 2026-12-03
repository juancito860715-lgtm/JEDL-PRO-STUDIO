# Priority Skills — Research Only

This directory contains additional third-party Skills selected to close concrete capability gaps found in the first inventory review of the existing 171 Skills.

## Current status

- **24 new Skills copied:** 21 Blender-focused and 3 Three.js-focused.
- **15 supporting reference documents copied** from the Blender source collection.
- **All 24 are PRIORITY / STUDY PENDING.**
- **None is marked studied, mastered, or production-approved.**
- This is a research/documentation addition only. It does not connect these Skills to a JEDL production or change any production pipeline.

## Status vocabulary

| Status | Meaning |
|---|---|
| PRIORITY / STUDY PENDING | Relevant capability gap; queued for deep study |
| STUDIED | Full document and relevant references reviewed; concepts and limitations explained |
| IMPLEMENTED IN ISOLATION | Technique independently implemented in a controlled test |
| VERIFIED | Tests, compatibility checks, and visual/technical evidence pass |
| MASTERED / READY TO APPLY | Derivation, implementation, tests, failure modes, performance, and repeatable results demonstrated |

A download or a read-through is never sufficient for MASTERED / READY TO APPLY.

## Important import boundary

Only upstream `SKILL.md` files and selected Markdown references were copied. Upstream Python scripts, node assets, binaries, and other executable resources were **not** copied or executed. Several upstream Skills refer to scripts that are not present in this directory yet. Those Skills are documentation references, not turnkey executable packages.

Before using any technique:
1. Read the complete Skill and its included references.
2. Inspect the upstream scripts and their dependencies separately.
3. Check the source license and version assumptions.
4. Re-derive critical equations and parameters.
5. Implement an isolated test and capture evidence.
6. Only then consider marking it STUDIED, IMPLEMENTED, VERIFIED, or MASTERED.

## Compatibility warnings

- The Blender collection targets **Blender 5.3**. Its Python API, Geometry Nodes, Actions, and rendering settings must not be assumed compatible with older Blender versions.
- The Three.js source collection describes APIs from approximately r160 onward. Verify every API against the exact Three.js revision used by a future project.
- The Three.js camera document includes a simple random camera-shake example. That example is not deterministic and must not be adopted unchanged for offline frame rendering.
- The Three.js physics document describes optional external engines (Cannon-es and Rapier); their dependencies and deterministic behavior must be tested independently.
- The Three.js audio document describes browser/Web Audio behavior, including user-gesture restrictions; this is not a substitute for a complete offline audio-rendering and mixing pipeline.

See [PRIORITY-INDEX.md](PRIORITY-INDEX.md), [SOURCES.md](SOURCES.md), and the initial [capability audit](../../docs/research/skills-capability-audit.md).
