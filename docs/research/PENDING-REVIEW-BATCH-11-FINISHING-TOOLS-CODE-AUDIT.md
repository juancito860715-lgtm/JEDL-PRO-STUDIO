# Auditoría de herramientas de finishing — lote 11

**Snapshot:** main@a7707238c9bccad14d6ed520598899ced723281c  
**Alcance:** lectura de scripts incluidos en video-finish y video-finish-qc. No se ejecutaron.  
**Resultado:** 3 scripts completos leídos, 1 script parcialmente inspeccionado por tamaño y fixtures de seguridad visual.

## 1. Inventario

| Script | SHA-256 del manifiesto | Lectura | Dependencias visibles |
|---|---|---|---|
| video-finish/scripts/phone_native.py | 3652140a9edf4793936b129d589cf04d9e5b4dfbfce786830eaf1cc0b72c05f0 | Completa | FFmpeg/ffprobe, Python, script phone_texture_probe.py; selftest también invoca matrix_check.py, ausente del bundle. |
| video-finish-qc/scripts/look_sheet.py | c3cd7af587a868bdcdccae27715ae1674c3d534448c3b29c8381355f90d0cb31 | Completa | FFmpeg, Pillow, LUT cubes; auto-normalise importa normalise_shots.py, ausente del bundle. |
| video-finish-qc/scripts/phone_texture_probe.py | 3f1648dd9efd29c2def57cb595c428d526e062c85921878e3ffa1580aa608265 | Completa | FFmpeg/ffprobe, NumPy. |
| video-finish-qc/scripts/decoded_checks.py | e56c9c4ff7ace82176bb3589e25429433dba40254a1c97d82859ec82579599df | Parcial: encabezado, APIs principales y partes del selftest | FFmpeg/ffprobe, NumPy, Pillow en selftest. |

## 2. phone_native.py

### Función
- Pipeline local de FFmpeg para una textura temporal de acabado y codificación H.264.
- Lee dimensiones, duración, streams y tags de color/matriz.
- Normaliza entradas RGB/gray/YUV a un camino de color declarado.
- Construye un filtergraph con etapas separadas de escala, denoise opcional, variación de balance de blancos/exposición, movimiento de cámara sintético, ruido y encode.
- Puede hacer dry-run, inspección de salida y comparación contra referencias mediante phone_texture_probe.py.
- Fija algunos parámetros de codificación, GOP cerrado, tags BT.709, 4:2:0 y faststart.

### Defectos/dependencias
- No fija ni registra versiones/builds de FFmpeg/ffprobe.
- subprocess no tiene timeout y varias llamadas no validan returncode/JSON de forma uniforme.
- No restringe rutas de input/output al proyecto; usa -y y puede sobrescribir output.
- No escribe un manifest de provenance/hash para inputs, filtergraph, binarios y output.
- No implementa escritura atómica ni recuperación de salida parcial.
- El selftest invoca matrix_check.py, que no figura en los archivos copiados del bundle; por tanto, el selftest no es autocontenido.
- La salida depende de la versión de FFmpeg y de sus filtros; el filtergraph necesita fixtures de referencia por versión.
- Es un acabado estilístico opcional, no un requisito de producción ni una solución para generar vídeo realista.

**Decisión:** conservar solo como referencia de filtergraph y gestión de color. Antes de promover: fijar binarios, limitar paths, timeouts, output atómico, provenance y reemplazar dependencias ausentes.

## 3. look_sheet.py

### Función
- Extrae frames de imágenes o vídeos, los escala a un alto de comparación y construye una hoja con columnas raw, cadena actual, normalización, LUTs y blends.
- Aplica LUT 3D en 16-bit planar con interpolación tetrahedral.
- Permite comparar LUTs sobre frames del proyecto antes de escoger un look.
- Incluye selftest con una LUT identidad y un caso de normalización.

### Defectos/dependencias
- Importa normalise_shots.py dentro de auto_chain; ese archivo no aparece en el bundle.
- Necesita LUT cubes externas; no se incluyen en esta Skill.
- Usa tempfile.mkdtemp sin limpieza del directorio temporal.
- No registra hashes de frames, LUTs, cadena de filtros ni versión FFmpeg en la hoja.
- No usa timeout en FFmpeg y la cadena actual es texto libre pasado al filtro.
- La hoja es una comparación estática: no demuestra continuidad temporal, ausencia de flicker ni resultado en movimiento.
- El selftest no ha sido ejecutado.

**Decisión:** útil como herramienta de comparación visual si se completan dependencias y provenance; no es una prueba final de look.

## 4. phone_texture_probe.py

### Función
- Lee metadatos con ffprobe.
- Extrae crops centrales nativos en varios puntos de duración, sin downscale.
- Calcula dead-flat share y desviación estándar de bloques 8×8.
- Resume media y rango entre frames para comparar clips de contenido parecido.
- Incluye selftest matemático con imagen plana y ruido sintético.

### Defectos/dependencias
- No establece timeout en ffprobe/ffmpeg.
- No valida returncode de probe_dims antes de parsear JSON.
- El muestreo de pocos frames puede no representar variación temporal o espacial.
- Los indicadores dependen del contenido, codec, resolución y tipo de escena; no son una métrica universal de realismo.
- No mide color, movimiento, detalle semántico, flicker ni compresión temporal.
- No registra versión/build de FFmpeg ni hashes de los clips.
- El selftest no ha sido ejecutado.

**Decisión:** candidato para una medición auxiliar de textura en clips comparables, nunca para declarar calidad realista por sí solo.

## 5. decoded_checks.py — revisión parcial y límites de seguridad

El script declara comprobaciones del archivo decodificado, no solo de tags o del plan:
- frame 0, poster, rango de color, loop seam, presencia de SFX, cortes sobre beat, congelados y cambios anómalos;
- análisis temporal de movimiento;
- comprobaciones de accesibilidad relacionadas con contenido de parpadeo y cambios de luminancia.

La inspección del código fue parcial por su tamaño. No se declara una auditoría completa de cada función. El selftest genera archivos audiovisuales sintéticos e incluye estímulos de parpadeo; no se ejecutó ni se reproducirá. Cualquier prueba futura de accesibilidad visual deberá usar fixtures controlados y no exponer a personas a contenido potencialmente perjudicial.

### Riesgos técnicos visibles
- Helper de subprocess sin timeout.
- Uso de FFmpeg/ffprobe y NumPy; versiones no fijadas.
- Las rutas de media proceden de argumentos/EDL; no se observa una política completa de contención de paths en las partes revisadas.
- Varios helpers no elevan claramente los errores de ffprobe/ffmpeg; una salida vacía puede parecer un resultado normal.
- El selftest es grande y genera múltiples archivos temporales; no se ha probado que limpie en todos los caminos de fallo.
- La métrica de movimiento/flash es una alerta de QA y no reemplaza revisión humana ni requisitos de accesibilidad del destino.

**Decisión:** no ejecutar ni promover hasta completar revisión del archivo, aislar fixtures, fijar dependencias, añadir timeouts/path validation y diseñar un job de QA que nunca muestre estímulos no aprobados.

## 6. Bundle y dependencias ausentes

- phone_native.py llama a phone_texture_probe.py, presente en el bundle QC.
- phone_native.py también llama a matrix_check.py en su selftest; ese archivo no está en el bundle revisado.
- look_sheet.py importa normalise_shots.py para auto-normalise; ese archivo no está en el bundle revisado.
- look_sheet.py requiere LUT cubes de look-library, no incluidas aquí.
- decoded_checks.py está incluido, pero el contenido de salida truncó su lectura; permanece en estado de revisión parcial.
- Los Skills no deben anunciarse como paquetes ejecutables autocontenidos.

## 7. Estado de aceptación

| Requisito | Estado |
|---|---|
| phone_native.py leído | Sí |
| look_sheet.py leído | Sí |
| phone_texture_probe.py leído | Sí |
| decoded_checks.py leído completamente | No; revisión parcial |
| Dependencias identificadas | Sí |
| Scripts ejecutados | 0 |
| Selftests ejecutados | 0 |
| QA visual/audio en dispositivo | 0 |
| MASTERED / READY TO APPLY | Ninguno |
