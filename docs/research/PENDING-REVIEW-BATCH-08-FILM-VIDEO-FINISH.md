# Auditoría Pending Review — lote 08: film preproduction, video finishing y finish QC

**Snapshot:** main@a7707238c9bccad14d6ed520598899ced723281c  
**Fuente:** konradre/video-production-skills@cd92701fd52fbfa668f2247687b32d0f85506fda  
**Licencia:** el archivo preservado en skills/pending-review/konradre-video-production-skills-LICENSE-cd92701fd52f.txt contiene MIT License. La licencia del Skill no autoriza por sí sola el uso de material audiovisual, modelos, marcas, likenesses o herramientas externas citadas.  
**Resultado:** 3 documentos completos leídos y mapeados; 0 implementaciones aisladas; 0 pruebas ejecutadas.

## 1. Registro individual

| Skill | SHA-256 del manifiesto | Técnicas extraídas | Módulos JEDL | Evaluación |
|---|---|---|---|---|
| film-preprod | fa2bf154314f7e69a453185aa69a339e76facc648f550132b6296c8507c0776f | Veto/compliance map, premise selection, beat sheet, character arc, hero shot, track map, pre-production partitions, script diff and contest checklist. | Director, script/beat parser, storyboard, timeline, audio analysis, continuity. | Aporta un método editorial específico para cortometraje/videoclip; sus reglas de historia no son universales ni sustituyen dirección narrativa general. |
| video-finish | 6f5c71e67f0da415f92098b62c4380e062960c75b0f0dd55c046f2349693ed51 | Source classification, upscale decision, grade, grain, watermark, downscale, encode, byte-cap math, bitrate planning and visual checks. | Render finish, post, color, upscale adapter, encode/delivery, QA. | El orden y los criterios de medición son útiles; la receta depende de herramientas/versiones y contiene servicios comerciales que no se adoptan como requisito. |
| video-finish-qc | 2351407ade14282b4b7fb9d5cecd19881bfcaf6cfbb09662d02510d5167a196b | EDL-driven finish, pick approval, per-shot normalize, hero stage, staged render, sentinel logs, duration/loudness/TP/cut/audio/black/frame/previous-version QC. | EDL, renderer, post, audio, export, regression QA, evidence. | Fuerte catálogo de controles y fallos; demasiado acoplado a un stack y scripts upstream específicos para copiarlo como sistema JEDL sin rediseño. |

## 2. Conocimiento extraído

### Film pre-production
- Investigar el público/jurado/cliente y convertir restricciones en una veto map y una tabla de compliance.
- Derivar beats desde el final narrativo y mantener arcos/objetivos explícitos.
- Usar beat sheets en segundos y respetar los límites reales de clips del proveedor, sin inventarlos.
- Separar evaluación narrativa de evaluación de viabilidad de producción.
- Identificar hero shot como riesgo de producción y probarlo antes de construir todo el corto.
- Para videoclips, medir duración, BPM, compás, frases y eventos musicales antes de asignar cortes.
- Compartir un core de preproducción: continuidad, partición de beats y comparación entre guion y plan.
- Mantener reglas de concurso en checklist solo cuando exista concurso real.

**Límites:** el método de siete pasos, el porcentaje de revelación narrativa, el hero shot y las prohibiciones estéticas son convenciones de una metodología particular, no leyes universales. La fuente contiene un bundle parcial: video-finish incluye phone_native.py; video-finish-qc incluye decoded_checks.py, look_sheet.py y phone_texture_probe.py. Las rutas user-local de film-preprod no están incluidas. Los scripts de finishing aún requieren auditoría individual y no se han ejecutado. No se adopta ninguna instrucción práctica de acciones peligrosas o acrobacias; esa área requiere profesionales y protocolos de seguridad independientes.

### Video finish
- Decidir primero si el source requiere reconstrucción de detalle o solo escalado fiel; evitar procesar material que ya está a resolución final sin una razón técnica.
- Separar mezzanine, grade, grain, watermark, downscale y encode como etapas distintas.
- Elegir look por renders comparativos sobre frames representativos, no por el nombre del preset.
- Distinguir LUT (transformación por píxel) de efectos espaciales/temporales.
- Verificar bit depth y raster reales mediante probe, no por el nombre del codec.
- Derivar bitrate desde el tamaño máximo y duración: bitrate de vídeo ≈ (cap_bytes × 8 / duration_seconds) − audio_bitrate − overhead.
- Elegir grain según bitrate y resolución de trabajo; medir su supervivencia después de compresión.
- Construir variantes desde el mezzanine y no re-encodear deliverables sucesivamente.
- Verificar watermark/overlays en distintos tiempos y fondos, cuando el uso de esas marcas esté autorizado.

**Límites:** el orden exacto puede cambiar según pipeline, render y plataforma. Los porcentajes de grain, umbrales, modelos y tiempos son observaciones empíricas del autor y requieren reproducción. La Skill propone upscalers, plataformas hosted y herramientas comerciales; no cumplen automáticamente el requisito de JEDL de flujo gratuito/offline. No se adoptan servicios de pago ni se elimina/oculta una marca de terceros sin autorización documentada.

### Video finish QC
- La edición se deriva de un EDL, el guion y las decisiones aprobadas, con historial de versiones.
- Separar PRE-FINISH, graded cut, master y deliverable.
- Aprobación de toma antes de cualquier procesamiento caro.
- Medición por toma de geometría, color, duración, raster, frames y audio.
- Gates de script fidelity, cut boundaries, audio edges, loudness, true peak, frame 0, near-black, stray frames, frozen frames, captions, AAC packet clock y comparación contra versión previa.
- Sentinel logs y etapas explícitas evitan confundir un proceso parcial con un render completo.
- Una reparación instrumental debe pasar revisión visual y auditiva; una métrica mejor no demuestra que la imagen sea mejor.

**Límites:** la guía es muy específica de anuncios verticales, un editor de video particular, herramientas de upscaling y grading, y un conjunto de scripts locales no incluidos en el Skill. Muchos umbrales son calibraciones del autor y no deben convertirse en estándares globales sin fixtures y medición independiente.

## 3. Mapeo modular

| Módulo | Contribución |
|---|---|
| Director / beat planner | Story beats, restricciones, timing, track map y shot intent. |
| StoryScript / EDL | Derivación de eventos y duraciones desde guion/beat list. |
| Continuity | Aprobación de referencias, continuidad entre planos y estado de personajes/objetos. |
| Postprocessing | Normalización, grade, LUT, efectos y mezzanine. |
| Media encoder | Bitrate, resolución, codec, mux, byte caps y perfiles de salida. |
| Audio | Sync, loudness, true peak, audio edges, captions y packet clock. |
| QA | Gates por etapa, sentinel, frame scans, regression y revisión visual/auditiva. |

## 4. Fórmulas/algoritmos que faltan

- Algoritmo de beat-to-shot scheduling con restricciones de duración.
- Conversión exacta entre frame indices, PTS, timebase y límites de segmentos.
- Derivación de bitrate y overhead de contenedor con pruebas de error.
- Métricas de color/exposición por plano y matching entre shots.
- Detección de cut boundaries, flash/frozen/black frames y anomalías temporales.
- True-peak, loudness y análisis de AAC packet timing.
- Métricas de comparación entre versiones para crop, warp, retime y grade.
- Algoritmo de selección de upscale basado en calidad/target budget, sin depender de servicios comerciales.

La guía aporta criterios y herramientas específicas, no todas las derivaciones matemáticas ni un motor portable.

## 5. Dependencias externas y portabilidad

- La disponibilidad es parcial: el manifiesto incluye phone_native.py, decoded_checks.py, look_sheet.py y phone_texture_probe.py; las demás rutas citadas deben verificarse individualmente. Ningún script de este lote se ha ejecutado.
- El stack menciona aplicaciones comerciales, servicios hosted, credenciales y costos; no se consideran parte del diseño base JEDL.
- Los ejemplos requieren versiones de ffmpeg/ffprobe, Python y software DCC/finishing fijadas.
- No se ejecutó ningún script, no se subió ningún archivo y no se procesó ningún vídeo.
- Se conservan como referencias metodológicas; cualquier implementación JEDL deberá usar adapters y alternativas gratuitas/offline compatibles con el dispositivo objetivo.

## 6. Estado de aceptación

| Requisito | Estado |
|---|---|
| Documentos completos leídos | 3/3 |
| Técnicas y límites extraídos | Sí |
| Mapeo modular | Sí |
| Licencia del repo Skill leída | MIT |
| Hash SHA-256 del LICENSE verificado | Pendiente |
| Bundle parcial identificado en árbol/manifiesto | Sí; código pendiente de revisión |
| Implementación aislada | 0 |
| Pruebas de render/audio/device | 0 |
| MASTERED / READY TO APPLY | Ninguna |

## 7. Recuento acumulado Pending Review

- CloudAI-X Three.js Skills: 12.
- Calesthio generative-media Skills: 6.
- Konradre video-production Skills auditadas en este lote: 3.
- **Total leído y documentado: 21/146.**
- **Pendientes: 125/146.**
- Core + Imported: 25/25.
- Priority additions in PR #23: 24, pendientes de auditoría individual.
