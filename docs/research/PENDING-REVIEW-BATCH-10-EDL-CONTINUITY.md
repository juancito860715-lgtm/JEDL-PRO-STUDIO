# Auditoría Pending Review — lote 10: reference continuity y EDL

**Snapshot:** main@a7707238c9bccad14d6ed520598899ced723281c  
**Fuente:** konradre/video-production-skills@cd92701fd52fbfa668f2247687b32d0f85506fda  
**Licencia:** MIT License en el archivo preservado para el repositorio. No concede derechos sobre referencias, material audiovisual ni servicios externos.  
**Resultado:** 2 Skills completas leídas; referencias de EDL leídas; script edge_audit.py inspeccionado; 0 ejecuciones.

## 1. Registro individual

| Skill | SHA-256 del manifiesto | Técnicas | Módulos JEDL | Evaluación |
|---|---|---|---|---|
| video-refs-continuity | e21d00134a58a8119ae2cb036b34a76e0308f9dfb3384c69bf3a6703422ef638 | Reference contract, keeper selection, source/derived lineage, continuity axes, scene proxy, asset hygiene, repair ladder, zoom-out chain and provenance. | Reference analysis, continuity service, asset registry, scene graph, director, QA. | Referencia valiosa para continuidad y control de referencias; requiere traducirse a contratos propios y no asumir que sus servicios o rutas locales existen. |
| video-edit-edl | d80ca2d7e624473c61f7e815b4304b0159e40782b9910d588ae142ae7761f809 | Script-to-beats, EDL, time references, event windows, markers, derived constants, hash stamps, audio placements, captions, layers, beat gates and delivery checks. | StoryScript compiler, timeline, director, audio, captions, EDL, renderer, QA. | Aporta el contrato de edición más detallado del grupo; está acoplado a un pipeline publicitario y requiere normalización para JEDL. |

## 2. Conocimiento extraído: reference continuity

- Distinguir referencia original, keeper aprobado, derivados, crops, proxies y assets de escena.
- Mantener ID estable, fuente, hash, versión, finalidad, aprobación y relación padre/hijo.
- Definir un contrato de referencia que especifique el aspecto que debe conservarse y qué puede cambiar.
- Separar continuidad de identidad, forma, vestuario/materiales, escena, iluminación, cámara y estado temporal.
- Usar scene proxy como representación de contexto cuando la referencia aislada no define composición/espacio.
- Aplicar una escala de reparación antes de regenerar: verificar fuente, crop, estado, correspondencia, escena y artefactos.
- La cadena de referencias debe ser trazable y no depender de URLs temporales o enlaces que puedan expirar.
- El ejemplo JSON de referencias se conserva como fixture, no como contrato de producción aprobado.

**Límites:** el Skill contiene recomendaciones y flujos específicos de herramientas externas; no implementa un gestor de referencias, ni un solver de identidad, ni una prueba visual automática. La revisión de likeness, privacidad, permisos y derechos debe ser independiente.

## 3. Conocimiento extraído: EDL y edición modular

- El beat list se construye desde el guion como fuente de verdad y antes del EDL.
- Cada beat reclama los eventos que lo realizan; el gate detecta beats omitidos, duplicados, fuera de orden, extras o prohibidos.
- EDL por versión: eventos ordenados, fuente, in/out, timeline, capas, audio, captions, markers, QC y encoding.
- Las ventanas de origen y timeline se relacionan mediante duración: timeline_end − timeline_start = source_out − source_in.
- Los tiempos se derivan de referencias tipadas (marker, event start/end, offset, voice relation) en vez de introducir números manuales sin procedencia.
- Markers medidos en el keeper se recalculan cuando cambia la selección.
- Constantes derivadas llevan método, archivos fuente y SHA-256; si un input cambia, la constante queda stale y debe recalcularse.
- La edición se separa de finishing y delivery; cada versión conserva historial y no se sobrescribe.
- La muestra por frame usa tiempos reales de imagen, con último frame en (n−1)/fps, no en n/fps.
- Audio placement se ancla a eventos, palabras, markers y cues; las líneas de diálogo y captions se deben reconstruir desde el audio final.
- El EDL es una fuente normalizada útil para generar renders, audio, captions y reportes desde una misma cronología.

**Límites:** las reglas de género y los números de ritmo son presets del proyecto upstream, no normas universales. El material de gramática contiene ejemplos de acción física que no se trasladan a una guía de ejecución; esta auditoría conserva únicamente principios de timeline, continuidad, cámara, audio y edición seguros. Los thresholds deben calibrarse por proyecto.

## 4. Auditoría de edge_audit.py

**Archivo:** skills/pending-review/konradre-video-production-skills-skills-video-edit-edl/scripts/edge_audit.py  
**SHA-256:** 1c053853d87cb2215bb1f08b8a2457ad07d961954a0080be3f146ee6b47dc3b5

### Algoritmo observado
- Decodifica audio con FFmpeg a mono, 16 kHz y float32.
- Construye envolvente RMS en frames de 10 ms a partir de FFT y filtros de banda.
- Compara energía cerca de los límites audibles con niveles de referencia por percentiles del propio evento.
- Usa una segunda lectura de bandas separadas para reducir falsos negativos en ciertos cierres fonéticos.
- Evalúa tanto los takes como el archivo final entregado; modela L-cuts y eventos cuyo audio nativo se mantiene.
- Word timestamps son contexto orientativo, no determinan el veredicto.
- Incluye un selftest sintético que crea audio/video temporal y comprueba resultados conocidos.

### Fortalezas
- No invoca shell: usa listas argv en subprocess.
- Separa lectura del source y lectura del deliverable.
- Devuelve estados explícitos para unreadable, BITE, TIGHT, ACCEPT, CARRIED y COVERED.
- Tiene selftest incorporado y thresholds parametrizables.
- Documenta que thresholds y ventanas son heurísticas calibradas en un trabajo, no verdades universales.

### Riesgos y gaps antes de ejecutar
- Importa NumPy y requiere FFmpeg/ffprobe; versiones y dependencias no están fijadas por el script.
- subprocess.run no establece timeout en decode/ffprobe/has_audio.
- Los paths de takes y deliverables vienen del EDL/CLI y no se restringen al root del proyecto; un EDL no confiable podría apuntar a archivos fuera del proyecto.
- El argumento --json escribe en una ruta elegida por el operador y no aplica política de contención.
- Carga señales completas en memoria y aplica FFT de longitud completa; el consumo puede crecer con duración/resolución.
- Thresholds y bandas pueden variar por voz, idioma, música, ruido, compresión y tipo de toma.
- No reemplaza escucha humana, revisión fonética ni QA de sincronización global.
- El selftest invoca FFmpeg para generar medios; no se ha ejecutado.
- No se encontró un archivo de tests independiente en la entrada vendorizada; el selftest es la única prueba ejecutable visible del script.

**Decisión:** conservar como candidato de QA de audio, pero no ejecutar ni promover hasta añadir validación de paths, timeouts, límites de duración/tamaño, dependencias fijadas, fixtures diversos y revisión auditiva. El umbral de energía es una señal para revisión, no una verdad sobre el contenido hablado.

## 5. Referencias de EDL leídas

- AUDIO-PLACEMENT.md: vocabulario de colocación, sync points, relaciones entre diálogo, música, efectos y captions.
- BEATS-CONTRACT.md: campos del beat list, reclamación de eventos, orden y reglas de gate.
- EDL-CONTRACT.md: contrato de eventos, timeline, audio, layers, QC, markers, hashes de valores derivados y muestreo por frame.
- GENRE-GRAMMAR.md: presets editoriales por formato. Se retienen solo principios generales de composición, continuidad, ritmo, audio y timeline; no se transfieren ejemplos de acción física ni reglas estéticas como leyes universales.

## 6. Estado de aceptación

| Requisito | Estado |
|---|---|
| SKILL.md completos leídos | 2/2 |
| Referencias de EDL leídas | 4/4 |
| Script edge_audit.py leído | Sí |
| Contratos/matemática extraídos | Parcial; faltan fórmulas de todos los constructores |
| Seguridad de paths y timeouts | Gaps identificados |
| Ejecución | No |
| Pruebas de integración/escucha | No |
| MASTERED / READY TO APPLY | Ninguna |

## 7. Recuento acumulado Pending Review

- CloudAI-X Three.js: 12.
- Calesthio generative-media: 6.
- Konradre video-production: 5 (film-preprod, video-finish, video-finish-qc, video-refs-continuity, video-edit-edl).
- **Total leído y documentado: 23/146.**
- **Pendientes: 123/146.**
- Core + Imported: 25/25.
- Priority additions in PR #23: 24, pendientes de auditoría individual.


## 8. Referencias de continuidad leídas y evaluación

Se leyeron también las referencias incluidas por video-refs-continuity:
- ASSET-HYGIENE.md
- CONTINUITY-AXES.md
- REFERENCE-CONTRACT.md
- REPAIR-LADDER.md
- SCENE-PROXY.md
- ZOOM-OUT-CHAIN.md
- refs-required.example.json

### Mecanismos reutilizables
- Cross-check bidireccional entre prompt, job document, asset manifest y archivos reales.
- IDs estables, hashes, versiones, lineage y sidecars para impedir referencias obsoletas.
- Ejes de continuidad registrados explícitamente y etiquetados por severidad: locked, flexible o story-changing.
- Referencias con roles y exclusiones explícitas, aceptación registrada y provenance.
- Scene proxy como representación geométrica de una escena, con cámara, bounds, posiciones relativas, oclusión y visibilidad por vista.
- Validación del proxy contra la imagen fuente y corrección manual de objetos omitidos o falsos positivos.
- Derivados visuales con fingerprint del source; si el source cambia, el derivado se invalida y se recalcula.
- Secuencia de reparación que prioriza reutilizar material aprobado y corregir el encuadre antes de regenerar todo.

### Límites importantes
- El scene proxy descrito requiere ComfyUI, nodos/modelos externos y una GPU de clase workstation; no es un procedimiento ejecutable en iPhone ni un módulo móvil listo para usar.
- La geometría estimada es relativa, no métrica, y depende de segmentación; el propio documento reconoce objetos omitidos, falsos positivos y necesidad de revisión manual.
- Los scripts nombrados para construir/leer proxies y gestionar refs no aparecen en el bundle de esta Skill según vendor-manifest; se importaron referencias y ejemplos, no la implementación.
- El zoom-out chain depende de servicios de generación de imágenes y no cumple como pipeline base offline/gratuito. Solo se conserva el principio de derivar los planos desde el frame real de llegada.
- refs-required.example.json es un ejemplo de configuración regex/roles, no un JSON Schema ni un contrato de producto validado.

## 9. Bundle real frente a referencias

- video-refs-continuity: SKILL.md, EVAL.md, 6 referencias Markdown y un ejemplo JSON; no incluye los scripts scene_blockout.py, scene_proxy.py, refs_gate.py, etc. que cita.
- video-edit-edl: SKILL.md, EVAL.md, 4 referencias Markdown y edge_audit.py; los builders/gates/finishers adicionales que menciona no están todos incluidos.
- Por tanto, ambos Skills son referencias parciales. No deben presentarse como herramientas listas para ejecutar.

## 10. Estado ampliado de aceptación

- video-refs-continuity: SKILL.md + 6 referencias + ejemplo JSON leídos; scripts de proxy/refs ausentes del bundle.
- video-edit-edl: SKILL.md + 4 referencias + edge_audit.py leídos; otros scripts mencionados no incluidos; selftest sin ejecutar.
- Ninguna de las dos Skills está implementada, integrada ni validada en dispositivo.
