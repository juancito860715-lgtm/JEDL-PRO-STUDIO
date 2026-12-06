# Auditoría Pending Review — lote 07: audio mixing/mastering y captions/accessibility

**Snapshot:** main@a7707238c9bccad14d6ed520598899ced723281c  
**Fuente:** calesthio/generative-media-skills@8c85352d5d75d4dcbe58480bd138e37b9742bab1  
**Licencia del repo de Skills:** MIT License en el archivo preservado para esta fuente; no concede derechos sobre música, voces, efectos, clips ni referencias de terceros.  
**Resultado:** 2 documentos completos leídos y mapeados; 0 implementaciones aisladas; 0 pruebas ejecutadas.

## 1. Registro individual

| Skill | SHA-256 del manifiesto | Técnicas extraídas | Módulos JEDL | Evaluación |
|---|---|---|---|---|
| audio-mixing-mastering | 19e8d97bef7c2f0035022e6f2d4f1aee6d2ab6656c2510d3845d043e1120102b | Audio contract, stem organization, gain staging, dialogue/music/SFX hierarchy, EQ, compression, de-essing, reverb, limiting, loudness/true-peak, stereo/mono, delivery, QA, measurement tool reference. | Audio engine, mixer, dialogue, music/SFX, export, QA. | Muy relevante para acabado y control de calidad; no implementa un DSP completo ni sintetizador procedural. |
| captions-media-accessibility | 9196bf1b45474535db3762358329490f6db5d1af9cb06fba7cfef1c85ae9047a | Captions/SDH, subtitles, transcripts, WebVTT/SRT, audio description, integrated description, safe areas, flashing/motion checks, localization and caption QA. | Captions, dialogue, timeline, accessibility, localization, delivery QA. | Cobertura de producción y accesibilidad; el script y su test están vendorizados, leídos y sujetos a la revisión de código del lote 09. |

## 2. Conocimiento extraído

### Audio mixing and mastering
- Definir audio contract antes de procesar: destino, jerarquía foreground, stems, formato, monitoring y target spec.
- Diferenciar hechos documentados, observaciones empíricas y heurísticas.
- Preparar sesión reproducible con sample rate, frame rate, timecode, copias inmutables, grupos y sync.
- Construir mezcla desde diálogo/VO, música, SFX, ambience y silencio.
- Clip gain antes de compresión; tratar EQ, de-essing, compresión, reverb y limitación solo para problemas identificados.
- Verificar loudness integrado, true peak, loudness range, canales, codec, sample rate, stems, mono fold-down y escucha real.
- Separar targets según destino: EBU, ATSC, Netflix, Apple Podcasts, Spotify y heurísticas social/web no son intercambiables.
- Revisar después de encoding porque el true peak puede cambiar con codecs.
- Stems deben mantener el mismo start time, duración, sample rate y channel layout y deben sumar al master según el contrato.
- La guía incorpora un script vendorizado basado en FFmpeg loudnorm; su código y test fueron leídos en el lote 09. No se ejecutó ni se declara integrado.

**Gaps:** no contiene fórmulas DSP completas, filtros FIR/IIR, biquads, FFT, convolución, síntesis, granular, espacialización, sincronización sample-accurate ni implementación del motor de mezcla. Los valores de EQ/compresión son decisiones de oído y no reglas universales.

### Captions and media accessibility
- Clasificar deliverable: captions, subtitles, SDH, transcript, descriptive transcript, audio description, sidecar o burn-in.
- La fuente de verdad son audio y picture finales, no el guion ni un ASR sin revisar.
- Captions incluyen diálogo y sonidos no verbales relevantes, identifican speakers cuando es necesario y preservan meaning.
- Sidecar editable es preferible cuando la plataforma lo admite; burn-in es una capa creativa adicional, no sustituto universal de accesibilidad.
- Timing y line breaks deben seguir audio final, lectura, fraseo y safe areas.
- Audio description puede integrarse en la narración o entregarse como pista alternativa; se describe información visual esencial sin inventar intención.
- Revisar flashing, strobe, contraste, tamaño, movimiento de texto, ubicación y accesibilidad en pantalla pequeña.
- Localización debe generar archivos distintos por locale y purpose, con glossary, pronunciation, terminology y time mapping.
- Validación estructural de SRT/WebVTT no certifica cumplimiento legal ni calidad semántica.

**Gaps:** no aporta reconocimiento de voz, alineación forzada, diarization, traducción, generación de descripciones, compositor de captions ni un sistema de evaluación semántica. Los requisitos legales dependen del medio, jurisdicción y contrato.

## 3. Mapeo modular

| Módulo | Contribución |
|---|---|
| Audio clock | Reloj de muestras, sample rate, timecode, sync con video. |
| Audio mixer | Tracks, buses, clip gain, automatización, EQ/dynamics, sends y stems. |
| Voice/dialogue | Edición, limpieza, intelligibility, pronunciation y multilingual timing. |
| Music/SFX | Cues, arrangement, ambience, ducking, transient control y rights. |
| Captions | Cue timing, speaker IDs, SDH, sidecars, burn-in y localization. |
| Audio description | Descripción integrada/alternativa y sincronización. |
| Export | Sample rate, bit depth, codec, channels, mux y transcodes. |
| QA | Loudness, true peak, clipping, sync, codec, captions, fold-down y listening checks. |

## 4. Fórmulas y algoritmos que faltan

- Conversión entre timecode, rational frame rate, sample index y presentation timestamps.
- Filtros biquad: coeficientes, frecuencia de corte, Q, estabilidad y respuesta.
- FIR/IIR, FFT, convolución y análisis espectral.
- Envolventes ADSR y osciladores con phase continuity.
- Compresión: detector RMS/peak, attack/release, knee, ratio, gain reduction y sidechain.
- True-peak oversampling y estimación de inter-sample peaks.
- Loudness BS.1770: K-weighting, channel weighting, gating e integración.
- Alineación de captions a audio final y métricas de CPS/duración/overlap.
- Sincronización y deriva entre audio, video y subtítulos.

Cada algoritmo requiere fórmula, pseudocódigo, implementación y pruebas con señales/fixtures conocidos.

## 5. Verificaciones de scripts citados

Los documentos incluyen scripts vendorizados y sus tests, leídos en el lote 09:
- scripts/measure_loudness.py
- scripts/validate_captions.py

No se han copiado ni ejecutado en esta fase. Antes de invocarlos se debe comprobar existencia exacta, hash, dependencias, licencia, inputs, outputs y comportamiento de errores. La presencia de una ruta citada dentro de una Skill no demuestra que el archivo esté incluido en el repositorio.

## 6. Estado de aceptación

| Requisito | Estado |
|---|---|
| Documentos completos leídos | 2/2 |
| Técnicas y límites extraídos | Sí |
| Mapeo modular | Sí |
| Licencia del repo Skill leída | MIT |
| Hash SHA-256 del LICENSE verificado | Pendiente |
| Scripts y tests presentes y leídos | Sí; ejecución pendiente |
| Implementación aislada | 0 |
| Pruebas automatizadas/escucha | 0 |
| MASTERED / READY TO APPLY | Ninguna |

## 7. Recuento acumulado Pending Review

- CloudAI-X Three.js Skills: 12.
- Calesthio generative-media Skills: 6 en total.
- **Total leído y documentado: 18/146.**
- **Pendientes: 128/146.**
- Core + Imported: 25/25.
- Priority additions in PR #23: 24, pendientes de auditoría individual.
