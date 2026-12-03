# Auditoría individual — Skills Core e Imported

**Alcance:** lectura completa de 22 Skills Core y 3 Skills Imported de la rama `main` en el commit `a7707238c9bccad14d6ed520598899ced723281c`.  
**Fecha de revisión:** 2026-12-03.  
**Método:** lectura del contenido completo de cada `SKILL.md`, extracción de técnicas y restricciones, clasificación por dominio y asignación preliminar a módulos JEDL.  
**Importante:** esta auditoría demuestra lectura y análisis documental; no demuestra por sí sola implementación, ejecución, dominio ni compatibilidad en dispositivo.

## Estados usados

- **READ:** documento completo leído.
- **MAPPED:** técnicas relacionadas con uno o más dominios/módulos.
- **IMPLEMENTED IN ISOLATION:** implementación independiente ejecutada y revisada.
- **VERIFIED:** pruebas reproducibles y evidencia visual/técnica aprobadas.
- **MASTERED / READY TO APPLY:** derivación, implementación independiente, análisis de fallos, compatibilidad y repetición demostrados.

Los 25 documentos de esta entrega alcanzan **READ + MAPPED**. Ninguno se declara IMPLEMENTED, VERIFIED o MASTERED por el simple hecho de haber sido leído.

## 1. Auditoría individual de las 22 Core

| Skill | Contenido técnico realmente aportado | Módulos a los que contribuye | Carencias que no cubre por sí sola |
|---|---|---|---|
| `2d-animation` | Cutout, puppet rigs, sprites, frame-by-frame, exposure sheets, timing charts, pivotes, deformación, onion-skinning, arcos, anticipación, follow-through, squash/stretch, parallax, orden de oclusión y alpha/premultiplicación. | 2D/2.5D, timeline, cámara, compositing. | No define un motor 2D completo, algoritmos de deformación avanzados, ecuaciones de parallax ni un pipeline de exportación probado. |
| `ai-ml-engineering` | Separación de inferencia/orquestación/validación/almacenamiento, salida no confiable, evaluación con casos negativos/regresión, reproducibilidad, fallos de proveedor y opciones offline. | Orquestador, conectores opcionales, validación y evaluación. | No proporciona modelos, entrenamiento, inferencia local ni un benchmark de calidad audiovisual. |
| `ai-video-workflows` | Visual Bible, continuidad de identidad/vestuario/escenario/luz, manifiestos de modelos/semillas/licencias, revisión de flicker y drift, separación de workflow y timeline. | Dirección, continuidad, asset bible, conectores de generación. | No garantiza consistencia generativa ni define un renderizador determinista o una solución offline autónoma. |
| `audio-postproduction` | Reloj maestro, sample rate, canales, bit depth, loudness, cue sheets, edición de diálogo, ducking, stems, true peak, subtítulos y visemas. | Audio, diálogo, mezcla, subtítulos, lipsync. | No deriva síntesis procedural, DSP, filtros, convolución, espacialización avanzada ni un motor de audio offline. |
| `audiovisual-threejs` | Separación de StoryScript y renderer, timeline determinista, glTF/GLB, ownership/disposal, sincronización de audio/subtítulos y controles de exportación. | Core, Three.js, escena, assets, timeline, audio y exportación. | Es guía general; no incluye una implementación completa de shaders, rigging, geometría orgánica, cámara, postprocesado ni render offline. |
| `blender-production` | Organización de escenas, colecciones, unidades, color management, modelado no destructivo, normales, UV, texel density, PBR, rig, NLA, bpy, export GLB. | DCC, personajes, entornos, materiales, render y exportación. | No cubre todas las APIs de Blender ni un pipeline procedural especializado; requiere fijar versión y validar el runner real. |
| `character-rigging-animation` | Esqueleto, jerarquías, orientaciones, pesos, IK, pole vectors, root motion, clips, morph targets y validación GLB. | Personajes, rig, animación, facial, export. | No define anatomía paramétrica, rigging de criaturas no humanoides, deformación continua de cuerpo largo ni fórmulas completas de IK/skinning. |
| `cinematography-editing` | Shot list, escala/ángulo/lente, movimiento, duración, eje, eyelines, geografía, cobertura, pacing, animatics y formatos. | Director, cámara, montaje, timeline y continuidad. | No aporta un solver matemático de cámara, óptica completa, seguimiento de sujetos ni un sistema de cámara determinista listo para ejecutar. |
| `compositing-vfx` | Plates, mattes, tracking, keying, rotoscopia, match de exposición/color/perspectiva/motion blur, integración de sombras/reflejos y efectos con seeds. | VFX, composición, tracking, color y render. | No implementa un grafo compositor, simuladores físicos ni técnicas concretas de fluidos/volumetría. |
| `facial-animation-lipsync` | Blendshapes/visemas, fonemas, timestamps, mezcla de actuación facial, mandíbula/labios/mejillas/cejas/ojos y validación en close-up. | Facial, diálogo, audio, personaje y timeline. | No incluye un solver fonético multilingüe, generación de visemas, calibración de rigs ni reconocimiento automático probado. |
| `json-contracts` | JSON Schema, versiones, tipos, enums, unidades, defaults, IDs estables, referencias, fixtures positivos/negativos y migraciones. | StoryScript, StylePackage, CameraTrack, manifests y adapters. | No define todos los contratos del producto ni resuelve por sí sola la semántica temporal, conflictos o compatibilidad entre versiones. |
| `mediapipe-motion-capture` | Pose/Hand/Face Landmarker, timestamp monotónico, coordenadas, cámara, filtros, confianza, oclusión, calibración y evaluación en móvil. | Captura, mocap, tracking facial y retargeting. | No implementa captura completa ni reconstrucción anatómica; requiere modelo/licencia/versión y medición en dispositivo. |
| `mocap-retargeting` | Mapeo de esqueletos, ejes, unidades, rest pose, cuaterniones, interpolación de huecos, foot sliding, root motion y baking reproducible. | Mocap, rig, animación, clips y QA. | No ofrece un retargeter ejecutable, algoritmo universal de correspondencia ni solución completa para rigs no humanoides. |
| `photogrammetry-depth` | Captura multi-vista, intrínsecos, parallax, distinción profundidad relativa/métrica, evaluación de reconstrucción, NeRF/splats, mallas y LOD. | Referencias, reconstrucción, assets y entorno. | No desarrolla SfM/MVS, SLAM, estimación de escala ni conversión a personaje riggeable. |
| `procedural-animation` | Separación de intención/parámetros/timeline/renderer, evaluación por tiempo absoluto, curvas, constraints, física, seeds, caches y rendimiento. | Animación, timeline, simulación, partículas y shaders. | No aporta derivaciones de curvas, frames, IK, integración numérica, locomoción ni estabilidad de simulación. |
| `production-pipeline-asset-management` | IDs, estructura, versiones, hashes, licencias, dependencias, estados de aprobación, ingest, proxies, publicación y archivo. | Asset registry, producción, continuidad y provenance. | No define backend persistente, sistema de almacenamiento ni sincronización multidispositivo ejecutados. |
| `python-engineering` | Python tipado, pathlib, dependencias fijadas, parsing defensivo, logging, exit codes, fallos y pruebas de límites. | Automatización, validadores, tooling y CI. | No sustituye conocimientos específicos de Blender, DSP, visión, render o algoritmos matemáticos. |
| `render-qa-delivery` | Preflight, frames de muestra, contact sheets, black/frozen frames, flicker, clipping, drift, decodificación independiente y manifests. | QA, render, exportación y entrega. | No define métricas perceptuales completas de anatomía, movimiento, materiales, composición o calidad cinematográfica. |
| `security-supply-chain` | Procedencia, commits, licencias, hashes, revisión de scripts, permisos CI, secretos, traversal, dependencias y protección de ramas. | Gobernanza, importación de Skills, assets, CI/CD. | No determina por sí sola compatibilidad técnica o validez jurídica de cada asset/modelo; requiere revisión contextual. |
| `software-engineering` | Criterios de aceptación, mapa de dependencias, cambios mínimos, reproducción de fallos, regresión, pruebas por nivel, diff review y evidencia. | Todos los módulos y la integración. | No sustituye diseño de dominio específico ni demuestra calidad audiovisual sin pruebas de producción. |
| `video-engineering` | Pipeline ingest/probe/decode/compose/encode/mux, timebase racional, timestamps, codecs, CFR/VFR, sincronización y validación real. | Render, audio, timeline, media adapter y exportación. | No incluye un encoder empaquetado ni prueba móvil real; la disponibilidad de codecs depende del runtime. |
| `video-reference-analysis` | Metadatos, contact sheets, shot boundaries, escala, cámara, movimiento, luz, color, ritmo, audio, confianza y plan original con timecodes. | Análisis de referencia, dirección, storyboard y continuidad. | No infiere con certeza lentes/equipos invisibles ni reemplaza medición o revisión humana de la interpretación. |

## 2. Auditoría individual de las 3 Imported

| Skill | Contenido técnico realmente aportado | Módulos a los que contribuye | Observaciones y límites |
|---|---|---|---|
| `art-direction` | StylePackage versionado, familias visuales, silueta, paleta, PBR/NPR, gramática de luz, anclas de continuidad, CameraTrack, lentes, movimientos, easing y evaluación temporal absoluta. | Dirección de arte, estilo, cámara, continuidad y adaptadores. | Guía de diseño y contratos; no instala ni implementa renderer/cámara. Cada familia exige muestra renderizada y revisión. |
| `pixijs` | PixiJS v8, init asíncrono, Assets, spritesheets, AnimatedSprite FPS, evaluación por tiempo absoluto, capas 2.5D, alpha, batching y lifecycle. | Renderer 2D/2.5D, UI gráfica, sprites, partículas y composición. | No es motor 3D; API y versión deben fijarse. No prueba export MP4 ni rendimiento iOS/Android. |
| `playcanvas-engine` | Convenciones de coordenadas, inspección GLB, jerarquía de skin, clips/morphs, carga, iluminación, PBR, seeking determinista, rendimiento y QA visual. | Renderer 3D, personajes, materiales, cámara y optimización. | **Inconsistencia documental detectada:** el Skill dice que PlayCanvas es candidato y no seleccionado; el README del mismo commit lo declara runtime 3D seleccionado. Debe reconciliarse. No demuestra compatibilidad móvil ni export real. |

## 3. Conclusiones de cobertura de esta primera fase

### Cobertura documental sólida
- StoryScript/JSON y validación estructural.
- Arquitectura de software, automatización y gobernanza.
- Línea de tiempo y principios de determinismo.
- Producción general 2D/2.5D y 3D.
- Rigging general, facial, mocap y retargeting.
- Dirección cinematográfica y análisis de referencias.
- Audio postproducción y sincronización.
- Compositing/VFX general y QA técnico de entrega.
- Gestión de assets, procedencia y licencias.

### Cobertura parcial que exige referencias y ejercicios adicionales
- Matemáticas 3D avanzadas y métodos numéricos.
- Anatomía procedural y deformación orgánica no esquelética.
- Criaturas serpentinas y cuerpos largos.
- Locomoción no humanoide, contacto, equilibrio y colisiones.
- Simulación de fluidos, agua, viento, nubes y atmósfera.
- Shader authoring avanzado y modelos de iluminación.
- Cámara procedural con seguimiento y restricciones matemáticas.
- DSP, síntesis musical/procedural y audio espacial offline.
- Render offline determinista, checkpointing y recuperación.
- Métricas de calidad perceptual y regresión visual.

## 4. Evidencia y siguiente trabajo

- Snapshot de la rama principal auditada: `a7707238c9bccad14d6ed520598899ced723281c`.
- Total de documentos Core e Imported leídos en esta fase: **25/25**.
- Skills Pending Review leídas en esta fase: **0/146**; permanecen pendientes de auditoría individual.
- Skills Priority del PR #23: 24 importadas en una rama de investigación, pendientes de lectura técnica y validación individual.
- Implementaciones aisladas realizadas en esta fase: **0**.
- Pruebas de ejecución/visual/device realizadas en esta fase: **0**.

La siguiente fase debe auditar individualmente las 146 Pending Review y las 24 Priority, y construir la matriz matemática/algorítmica por módulo. No se puede declarar cerrada la auditoría global hasta completar esos elementos.
