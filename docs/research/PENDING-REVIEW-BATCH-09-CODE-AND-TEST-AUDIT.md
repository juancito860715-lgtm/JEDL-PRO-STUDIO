# Auditoría de código y pruebas — lote 09: herramientas Calesthio

**Snapshot:** main@a7707238c9bccad14d6ed520598899ced723281c  
**Alcance:** lectura de tres scripts Python y sus pruebas vendorizadas. No se ejecutó código de terceros.  
**Resultado:** código inspeccionado, limitaciones identificadas; 0 pruebas ejecutadas.

## 1. Inventario con hashes del manifiesto

| Skill | Script | SHA-256 | Tests | SHA-256 |
|---|---|---|---|---|
| 3d-asset-production | scripts/inspect_gltf.py | bf24b4005718478f719d6ff1143dbbf109a4107e9c63ec8c692c78715cdb25c8 | tests/test_inspect_gltf.py | ac3561c560fa1d6c285e2bc759a9aca8355c520ab2c6b29c758620c242bc4f23 |
| audio-mixing-mastering | scripts/measure_loudness.py | 1aab624db42927beff06e9258ee6df226a2c6be0aa02a737dbe7cfaced8cf4f5 | tests/test_measure_loudness.py | 517a5cd1fc15c8bcdaac129ebb040f811bce5407e7614b7fde21ff55d261d80d |
| captions-media-accessibility | scripts/validate_captions.py | 7cdffd6dbfc0e97498414dcc4d3eae21a4557e08a452e8c9c00f20224c835f99 | tests/test_validate_captions.py | 20aefb29bf707d4a8d3b772ccfd5e6f9b74fc7c91638b5f9cef226fc89b14ff6 |

## 2. inspect_gltf.py — preflight de GLTF/GLB

### Qué hace
- Lee JSON .gltf y contenedor GLB v2.
- Verifica cabecera/chunks, JSON root, versión declarada, arrays top-level e índices comunes.
- Revisa referencias entre escenas, nodos, meshes, materiales, texturas, images, buffers, bufferViews, accessors, skins y animations.
- Comprueba existencia de recursos externos relativos, evita rutas absolutas y escapes fuera del root, decodifica data URIs y aplica límites de tamaño.
- Emite JSON estable y códigos de salida separados para validación y fallos operacionales.
- Usa biblioteca estándar; no invoca shell ni instala dependencias.

### Calidad y limitaciones
- El docstring declara correctamente que es un preflight acotado, no un sustituto del Khronos glTF Validator, importación DCC/engine ni QA visual.
- No valida todos los rangos de bytes/accessors/bufferViews, todas las reglas normativas de glTF, extensiones específicas, contenido real de imágenes, calidad de texturas, topología, rigging ni apariencia.
- La prueba de URI crea texture.png con bytes de texto inválidos y el inspector la acepta si el archivo existe; esto confirma que solo verifica existencia/estructura, no decodificación del recurso.
- El test cubre GLB chunks, bin length, índices, URI traversal, data URI limits, límites operacionales y JSON/GLB corruptos.
- Es una buena primera barrera de ingestión, no un validador final.

### Decisión
**Candidato útil para el asset registry**, con dos niveles obligatorios: este preflight y el Khronos glTF Validator + importación real en el renderer de destino. Agregar pruebas para byte ranges, accessor bounds, ciclos de nodos, extensiones y symlink/path edge cases antes de promoverlo.

## 3. measure_loudness.py — medición de loudness

### Qué hace
- Localiza FFmpeg y lo invoca con una lista argv mediante subprocess.run, sin shell.
- Ejecuta loudnorm en salida null y extrae el bloque JSON.
- Normaliza integrated LUFS, true peak dBTP, LRA y threshold a un esquema estable.
- Maneja binario ausente, timeout, JSON malformado, stream de audio ausente y mediciones no finitas.
- Permite comparar contra targets explícitos; no inventa un target por plataforma.
- Declara que mide solamente y no modifica archivos de media.

### Calidad y limitaciones
- Buen manejo de errores, timeout, argv sin shell y separación entre medición y normalización.
- La medición depende de la versión/build de FFmpeg, filtro loudnorm y modo; el reporte no registra versión/binario hash de FFmpeg, por lo que la reproducibilidad completa requiere un runtime fijado y metadatos adicionales.
- No mide ni informa por sí solo duración, codec, sample rate, channel layout, sync o calidad perceptual.
- Los tests cubren extracción de JSON, schema, argv, ausencia de FFmpeg, timeout, salida malformada, ausencia de audio, target mismatch y un test real de tono sintético condicionado a que FFmpeg exista.
- El test real no ha sido ejecutado en esta auditoría.

### Decisión
**Candidato útil para QA de audio**, después de fijar FFmpeg y añadir versión/build al reporte. Debe convivir con escucha y otras pruebas; no sustituye mezcla ni revisión auditiva.

## 4. validate_captions.py — SRT/WebVTT

### Qué hace
- Lee UTF-8, autodetecta o acepta formato explícito y parsea SRT/WebVTT.
- Verifica estructura, timestamps, orden, duración positiva, solapamientos, texto presente y algunas reglas de STYLE/REGION/cue settings de WebVTT.
- Produce findings estructurados, advertencias de número de líneas, caracteres por línea y caracteres por segundo.
- Nunca reescribe los cues y declara que no certifica accesibilidad ni cumplimiento legal.

### Calidad y limitaciones
- Parser explícito y diagnósticos estables; cubre un subconjunto declarado de WebVTT.
- El validador trata overlaps como error de workflow aunque WebVTT puede permitirlos; la política debe permanecer configurable por destino.
- No evalúa sincronía contra audio, exactitud semántica, traducción, speaker IDs, placement, contraste, flashing ni suficiencia legal.
- No parsea CSS completo de STYLE; la guía lo reconoce.
- No debe presentarse como certificador WCAG/FCC/Section 508.

### Defecto concreto del test vendorizado
El test usa una ruta raíz calculada con parents[5] y luego busca skills/production/audio-craft/captions-media-accessibility/scripts/validate_captions.py. En la estructura vendorizada de este repositorio el script está en skills/pending-review/calesthio-generative-media-skills-skills-production-audio-craft-captions-media-accessibility/scripts/validate_captions.py. Por tanto, la ruta del test no coincide con el layout local y el test probablemente falla al arrancar. No se ejecutó; el defecto se deduce de las rutas exactas verificadas en el árbol. Debe corregirse en una copia/fork de integración, no modificando silenciosamente el upstream pendiente de aprobación.

### Decisión
**Candidato útil para preflight de captions**, con corrección de ruta del test y política de overlap parametrizable. Debe complementarse con reproducción en player, revisión humana, timing contra el audio final y evaluación de accesibilidad.

## 5. Scripts y tests: estado de ejecución

| Script | Lectura de código | Tests leídos | Ejecución en CI | Ejecución local |
|---|---|---|---|---|
| inspect_gltf.py | Sí | Sí | No | No |
| measure_loudness.py | Sí | Sí | No | No |
| validate_captions.py | Sí | Sí | No | No |

No se ejecutaron porque las Skills continúan en Pending Review y el workflow actual de auditoría está diseñado para triage estático, no para ejecutar contenido de terceros. El siguiente paso seguro es crear un job aislado sin secretos ni red, con dependencias fijadas, rutas de test corregidas en un fork/adaptador local y artefactos de evidencia. La ejecución requiere revisión de seguridad previa.

## 6. Estado actualizado de cobertura

- 25/25 Core + Imported: lectura y mapeo documental.
- 21/146 Pending Review: lectura y documentación de Skill hasta el lote 08.
- Tres herramientas ejecutables y sus tests inspeccionados en profundidad.
- 0 ejecuciones de código de terceros.
- 0 pruebas de render/audio en dispositivo.
- Ninguna Skill o herramienta se declara MASTERED / READY TO APPLY.
