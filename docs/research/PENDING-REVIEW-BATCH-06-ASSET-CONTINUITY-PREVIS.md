# Auditoría Pending Review — lote 06: asset production, continuity, storyboard y video description

**Snapshot:** main@a7707238c9bccad14d6ed520598899ced723281c  
**Fuente:** calesthio/generative-media-skills@8c85352d5d75d4dcbe58480bd138e37b9742bab1  
**Licencia del repositorio de Skills:** el archivo preservado en skills/pending-review/calesthio-generative-media-skills-LICENSE-8c85352d5d75.txt contiene MIT License. Esto cubre la documentación/software amparado por ese aviso; no otorga derechos sobre assets, referencias, marcas, likenesses o modelos de terceros citados en ejemplos.  
**Resultado:** 4 documentos completos leídos y mapeados; 0 implementaciones aisladas; 0 pruebas ejecutadas.

## 1. Registro individual

| Skill | SHA-256 del manifiesto | Contenido y técnicas | Módulos JEDL | Evaluación |
|---|---|---|---|---|
| 3d-asset-production | 96af1efd0d95700f93af7c0eacbf575d8639e6acf6f46e21fc7323753ed74bc0 | Delivery contract, topology repair, scale/axes/pivots, UV, PBR baking, LOD, static/skeletal readiness, glTF/USD/FBX, validation, rights/provenance. | Asset pipeline, character/environment, registry, renderer adapters, QA. | Muy relevante para preparación y entrega de assets; aporta heurísticas y especificaciones, no un algoritmo de modelado o rig completo. |
| asset-continuity-management | aed11fd9b600c9d76e8f21eaf07484423f4b2bd38363f78a79f9b49345db390c | Asset manifest, source/reference ledger, continuity bible, stable IDs, checksums, lineage, versions, prompts, edit decisions, localization, metadata and continuity QA. | Project registry, continuity, asset management, timeline, review/QA, delivery. | Aporta un sistema de control de producción útil; debe convertirse en contratos JSON versionados y pruebas automáticas. |
| storyboard-previsualization | 9625d8f7e77ee68003a9496c7567eb53a397b0f705c47c251b2aeb72ecce5fd9 | Beat board, shot board, animatic, 3D previs, techvis, blocking, 180-degree rule, camera motivation, safe zones, reference strategy, AI prompt layers, review passes. | Director, shot planner, camera, timeline, storyboard, continuity, prompts. | Cubre dirección/preproducción; no resuelve el motor de cámara ni la geometría/animación de los planos. |
| precise-video-description | 69e087e4eae232b8c92423bc27461098b6ed59c6bbc14f73fa497e81cefd09a6 | Five-aspect video description (subject, scene, motion, spatial, camera), evidence classes, time intervals, glossary, uncertainty, multi-pass observation, source/provenance. | Reference analysis, shot parser, director, dataset/metadata, continuity. | Útil para analizar referencias objetivamente; no debe confundirse con guion, captions accesibles ni dirección creativa. |

## 2. Conocimiento extraído

### 3D asset production
- Comenzar por un delivery contract: consumidor, formatos, presupuestos, escala, ejes, pivote, materiales, animación, derechos y runtime.
- Diferenciar source DCC editable de derivado runtime.
- Triage por origen: generado, escaneado, modelado/esculpido o CAD convertido.
- Reparación topológica con atención a non-manifold, intersecciones, normales, triángulos degenerados, loops de deformación y silueta.
- UV por rol, texel density, padding, sets separados y seams.
- PBR maps y baking: base color, normal, roughness, metalness, AO, emissive y opacity.
- LOD y optimización con protección de silueta, zonas de deformación, UV y límites de material.
- Static mesh readiness y skeletal mesh handoff.
- Formatos: glTF/GLB para runtime, USD para composición/intercambio de producción, FBX para flujos DCC/engine específicos.
- Validación estructural, visual y de uso real; el validador no sustituye importación y revisión en el consumidor.
- Provenance, consent, rights y restricciones de redistribución.

**Límites:** los presupuestos no son universales; no hay un algoritmo completo para retopología, UV unwrap, rigging, simplificación o LOD. Las cifras deben fijarse mediante target profile y medición. El manifiesto y el árbol del repositorio confirman que scripts/inspect_gltf.py y tests/test_inspect_gltf.py están incluidos. Ambos fueron leídos en PENDING-REVIEW-BATCH-09-CODE-AND-TEST-AUDIT.md. El script es un preflight estructural acotado, no un validador glTF completo. No se ha ejecutado.

### Asset continuity management
- Tres registros vivos: asset manifest, source/reference ledger y continuity bible.
- Cada asset tiene ID estable, status, checksum, tool/model/version, seed cuando exista, source IDs, parent/derived IDs, rights, approvals y retention.
- Los cambios son eventos append-only; no se reescriben silenciosamente decisiones anteriores.
- Regeneración se clasifica como repair, variant o replacement.
- La continuidad se asocia a scene IDs, shot IDs, assets, cues, edit decisions y captions.
- Derivados localizados/plataforma mantienen lineage hacia el master.
- QA en niveles asset, continuity, scene y derivative.
- Metadatos y procedencia consideran C2PA, IPTC, PREMIS, PBCore y WebVTT como referencias, sin asumir que todas las herramientas los preservan.

**Aplicación:** convertir estos registros en esquemas JSON validados, IDs estables, eventos de versionado y verificaciones de hash. No duplicar datos si el repositorio ya tiene un contrato equivalente.

### Storyboard and previsualization
- Elegir fidelidad de previs según riesgo: beat board, shot board, animatic, 3D previs o techvis.
- Construir secuencia desde beats narrativos y preguntas del espectador, no desde imágenes atractivas.
- Campos de shot: ID, beat, duración, frame, acción, cámara, blocking, audio, continuity anchors, prompt notes y handoff.
- Geografía, eje de acción, eyelines, screen direction y movimientos motivados.
- Referencias clasificadas por función y rights.
- Aspect ratio y safe zones diseñados antes de producir.
- Prompt planning separado en continuity bible, shot prompt y review criteria.
- Animatic revisado en tiempo real para ritmo, claridad, audio, captions y cortes.
- Review en pasadas separadas: story, geography/blocking, timing, brand/legal, feasibility y handoff.

**Límite:** guía de preproducción y criterios; no entrega un sistema de director ejecutable ni un solver de cámara. Las especificaciones de plataforma son volátiles y requieren verificación al momento de producción.

### Precise video description
- Separar observado, medido, inferido y heurístico.
- Cinco dimensiones: subject, scene, motion, spatial y camera.
- Describir acciones con actor, objeto, dirección, start/end state, simultaneidad y contacto.
- Separar frame-left/right de subject-left/right.
- Diferenciar pan/tilt/roll (rotación), dolly/truck/pedestal/crane (traslación), zoom (cambio de focal), rack focus y orbit.
- Observar en pasadas: límites/edición, subject/scene, motion/spatial, camera, contradicciones y prosa.
- Registrar intervalos y timecodes con política de precisión.
- Mantener glosario, incertidumbre específica, rights, privacy y provenance.

**Límite:** no inferir focal length exacta, intención del director o identidad no suministrada. No confundir la descripción de referencia con captions accesibles, análisis psicológico o prompt creativo.

## 3. Mapeo integrado a módulos

| Módulo | Contribución de este lote |
|---|---|
| Director / shot planner | Story beats, shot IDs, duración, intención, coverage y handoff. |
| Reference analysis | Observación objetiva de sujetos, escena, movimiento, espacio y cámara. |
| Continuity service | Bible, anchors, manifests, lineage, version events y QA. |
| Asset registry | Delivery contract, checksums, source ledger, licenses, formats, scale y pivots. |
| Character/environment pipeline | Topology, UV, PBR, LOD, static/skeletal readiness. |
| Camera system | Lenguaje de cámara, blocking y constraints narrativos que luego deben traducirse a CameraTrack. |
| Timeline/audio/subtitles | Duración de shots, cues, animatic, captions y timecode. |
| QA/delivery | Gates estructurales, visuales, de uso real y de derechos. |

## 4. Fórmulas y algoritmos que todavía faltan

Estos documentos definen procesos de producción, pero no completan el currículo matemático:
- Retopología, remeshing, decimation y simplification con métricas de error geométrico.
- Parametrización UV y distorsión/texel density medibles.
- LOD screen-space error y umbrales de transición.
- Transformaciones de coordenadas/unidades entre DCC, glTF, FBX, USD y runtime.
- Algoritmos de tracking/continuity de sujetos entre planos.
- Camera path fitting, easing, focal/FOV y restricciones de composición.
- Métricas temporales para detectar flicker, identity drift y cambios de estado.
- Sincronización racional de timecodes, frames, audio samples y subtítulos.

Cada uno necesita un documento matemático, pseudocódigo, implementación y pruebas, no solo una heurística.

## 5. Estado de aceptación

| Requisito | Estado |
|---|---|
| Documentos completos leídos | 4/4 |
| Técnicas y limitaciones extraídas | Sí |
| Mapeo a módulos | Sí |
| Licencia del repo Skill leída | MIT |
| Hash SHA-256 del archivo LICENSE verificado | Pendiente |
| Assets/ejemplos de terceros autorizados | No inferido; revisión por asset |
| Implementación aislada | 0 |
| Pruebas automatizadas/visuales | 0 |
| MASTERED / READY TO APPLY | Ninguna |

## 6. Recuento acumulado Pending Review

- CloudAI-X Three.js Skills: 12.
- Calesthio generative-media Skills auditadas en este lote: 4.
- **Total Pending Review leído y documentado: 16/146.**
- **Pendientes: 130/146.**
- Core + Imported: 25/25.
- Priority additions in PR #23: 24, pendientes de auditoría individual.
