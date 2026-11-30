---
id: production-pipeline-asset-management
version: 1.0.0
domains: [production-pipeline, asset-management, dailies, versioning, provenance, pipeline]
source: local-original
---
# Animation production pipeline and asset management

- Define project structure, naming, shot IDs, asset IDs, version rules and ownership before production scales.
- Track source files, derivatives, licenses, model versions, hashes, dependencies and usage restrictions.
- Keep characters, rigs, environments, props, textures, audio, shots and renders independently versioned.
- Use review states such as concept, blockout, approved, final and archived; record who approved what.
- Make asset references relocatable and detect missing, duplicated or stale files.
- Keep heavy caches and media out of Git unless explicitly intended; use documented artifact storage.
- Build reproducible ingest, proxy, publish and archive steps with manifests.
