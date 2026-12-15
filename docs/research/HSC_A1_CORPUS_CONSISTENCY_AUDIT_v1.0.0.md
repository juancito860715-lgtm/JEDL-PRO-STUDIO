# H-SC — Auditoría de consistencia del corpus y curadurías A.1
Versión: 1.0.0
Fecha: 2026-12-14
Estado: auditoría estructural reproducida; A.1 permanece abierta.

## 1. Alcance

Se realizó una lectura de solo lectura de `source.json` y `curation.json` en `main`. La auditoría verifica integridad estructural, cobertura de identificadores, duplicados textuales y distribución de estados. No adjudica por sí sola el sentido cultural de las entradas ni convierte las relaciones automáticas en relaciones propias de la charada.

## 2. Artefactos fuente

| Archivo | SHA del blob Git |
|---|---|
| `data/semantic-dictionary/source.json` | `88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40` |
| `data/semantic-dictionary/curation.json` | `f610ea9753eab5b38c69748a2dbbdce339b7741e` |

Los identificadores anteriores son SHA de blobs Git; no son hashes SHA-256 calculados sobre los archivos.

## 3. Corpus fuente

| Control | Resultado |
|---|---:|
| Registros | 443 |
| Identificadores únicos | 443 |
| Números representados | 100 |
| Expresiones distintas tras normalización | 413 |
| Grupos de duplicados textuales | 30 |
| Apariciones dentro de esos grupos | 60 |
| Grupos con exactamente dos apariciones | 30 |

Normalización aplicada para el recuento: minúsculas, Unicode NFD, eliminación de marcas diacríticas conservando la distinción `ñ`/`n`, normalización de apóstrofos y espacios. Los 30 pares duplicados se preservan; no se deduplicó ni alteró el corpus.

## 4. Categorías

| Control | Resultado |
|---|---:|
| Asignaciones de categoría | 534 |
| Entradas fuente cubiertas | 443/443 |
| Entradas sin categoría | 0 |
| Asignaciones a identificadores ajenos al corpus | 0 |
| Entradas con más de una categoría | 89 |
| Pares duplicados `entry_id + category` | 0 |
| Estado de las asignaciones | 534 `approved` |
| Revisor registrado | 534 `JEDL-curator` |

El estado `approved` describe el flujo de curaduría registrado; no demuestra por sí mismo que cada clasificación haya sido validada individualmente con evidencia cultural o semántica.

## 5. Relaciones

| Control | Resultado |
|---|---:|
| Relaciones | 1,439 |
| Identificadores de relación únicos | 1,439 |
| `narrower_than` | 964 |
| `part_of` | 475 |
| Estado | 1,439 `approved` |
| Revisor registrado | 1,439 `WordNet-Auto` |

El revisor `WordNet-Auto` indica adjudicación automatizada. `approved` no debe interpretarse como confirmación humana ni como evidencia de que el enlace sea válido en el uso charadero cubano. La polisemia, la dirección de los punteros y la pertinencia cultural requieren revisión por sentido.

## 6. Grupos de sinónimos

| Control | Resultado |
|---|---:|
| Grupos | 176 |
| Estado | 176 `approved` |
| Revisor registrado | 176 `WordNet-Auto` |

Los grupos automáticos se conservan como datos de contraste. No se elevan automáticamente a sinonimia local, popular o charadera.

## 7. Controles relacionados

- La adjudicación preliminar conserva 72 filas de enlace cruzado y 63 synsets distintos; la reconciliación de alcance explica por qué el documento menciona un identificador adicional excluido en su texto contextual: `docs/research/HSC_A1_WORDNET_SCOPE_RECONCILIATION_v0.1.0.md`.
- La verificación primaria de los 63 synsets originales de WordNet 3.0 sigue pendiente: faltan cotejos de glosas, lemas, offsets y punteros desde la distribución exacta.
- El registro cultural y narrativo más reciente es `docs/research/HSC_A1_CULTURAL_NARRATIVE_CLOSURE_REGISTER_v0.1.3.md`. Algunas entradas cuentan con respaldo específico de alcance limitado; otras siguen como aportaciones del investigador o no adjudicadas.
- Los diez bloques A.1 permanecen en el repositorio. Esta auditoría no modifica ni sustituye sus adjudicaciones individuales.

## 8. Integridad y límites

- No se modificaron `source.json` ni `curation.json`.
- No se eliminaron duplicados ni se reescribieron definiciones.
- No se recalcularon ni generaron pronósticos, selecciones o rankings de números.
- Los conteos describen la estructura y los estados actuales de los archivos, no la verdad de todas las afirmaciones culturales.
- La auditoría no constituye el acta de cierre A.1.

## 9. Conclusión

La lectura actual reproduce 443 registros fuente, 413 expresiones normalizadas distintas, 30 pares de duplicados conservados, 534 asignaciones de categoría que cubren todas las entradas, 1,439 relaciones automáticas y 176 grupos de sinónimos automáticos. No se detectaron identificadores fuente duplicados, asignaciones de categoría a entradas inexistentes ni pares duplicados `entry_id + category`.

El corpus presenta consistencia estructural en los controles realizados. La consistencia semántica y cultural continúa en adjudicación. A.1 no se declara cerrada hasta completar la verificación primaria WordNet, documentar las afirmaciones culturales pendientes, revisar las narrativas con fuentes o testimonios y realizar la auditoría final integrada.