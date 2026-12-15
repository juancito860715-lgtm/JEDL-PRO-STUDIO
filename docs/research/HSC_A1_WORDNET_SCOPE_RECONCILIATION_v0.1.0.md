# H-SC — Reconciliación del alcance WordNet A.1
Versión: 0.1.0
Fecha: 2026-12-14
Estado: control de alcance y consistencia; no sustituye el cotejo de los synsets originales.

## 1. Propósito

Registrar una discrepancia de conteo detectada al contrastar la tabla de adjudicación WordNet con `curation.json`, para evitar que una mención explicativa se interprete como una fila adicional del conjunto investigado.

## 2. Artefactos contrastados

| Artefacto | SHA del blob Git |
|---|---|
| `data/semantic-dictionary/curation.json` | `f610ea9753eab5b38c69748a2dbbdce339b7741e` |
| `docs/research/HSC_A1_WORDNET_CROSS_LINKS_ADJUDICATION_v0.1.1.md` | `a4bacfb86346cfd1a08f31ebd8dd3da7f295999c` |
| `docs/research/HSC_A1_CULTURAL_NARRATIVE_CLOSURE_REGISTER_v0.1.1.md` | `ae6af48716dc2f9dadedac67e5a43b16e69acf8e` |

Nota: los valores anteriores son identificadores SHA de blobs Git, no hashes SHA-256 de los archivos.

## 3. Reconciliación del conteo

El control automatizado del documento de adjudicación produjo:

- 72 filas de tabla con identificadores `rel-wn-####`.
- 73 identificadores de relación distintos mencionados en el documento completo.
- La mención adicional corresponde a `rel-wn-1248`, incluida en el texto explicativo de exclusión y no como una fila de la tabla.
- El registro adicional en `curation.json` es `timbre → canon`; no pertenece al conjunto de 72 enlaces porque el término del corpus es `cañón`, y la normalización conserva la distinción entre `n` y `ñ`.
- El localizador WordNet de ese registro adicional es `stamp_tax.n.01`. Su inclusión accidental en un recuento de todos los localizadores del documento eleva de 63 a 64 el número aparente de synsets.
- Al excluir correctamente esa mención contextual, las 72 filas de adjudicación corresponden a 63 identificadores de synset distintos.

Por tanto, el recuento correcto para la tabla investigada permanece en **72 enlaces y 63 synsets distintos**. La cifra 73 se refiere a identificadores mencionados en el texto completo, no a filas adjudicadas.

## 4. Estado de la verificación primaria

Esta reconciliación solo corrige el alcance del conjunto. No demuestra todavía las glosas, lemas, offsets ni punteros originales de los 63 synsets.

La documentación oficial de Princeton indica que WordNet 3.0 se distribuye como paquete de base de datos y describe los archivos `index.pos` y `data.pos`: el índice asocia sentidos con offsets y los archivos de datos contienen los registros de synset, sus lemas, punteros y glosas.

Referencias oficiales:
- WordNet, `wnpkgs(7WN)`, paquetes disponibles de WordNet 3.0: https://wordnet.princeton.edu/documentation/wnpkgs7wn
- WordNet, `wndb(5WN)`, estructura de `index.pos` y `data.pos`: https://wordnet.princeton.edu/documentation/wndb5wn
- WordNet, página principal y descripción del modelo de synsets: https://wordnet.princeton.edu/

Se intentó recuperar el paquete oficial desde el entorno de trabajo, pero la descarga no se completó. No se sustituyó por una copia de procedencia incierta ni se atribuyeron glosas u offsets que no se hubieran cotejado. La verificación individual de los 63 synsets continúa pendiente.

## 5. Decisiones de control

- No modificar `source.json` ni `curation.json`.
- Mantener intactas las 72 filas de la adjudicación preliminar.
- No contar una mención explicativa como fila adjudicada.
- Preservar la distinción ortográfica `n` / `ñ` en la normalización.
- No elevar los estados preliminares a confirmación hasta cotejar los datos originales de WordNet 3.0.
- Mantener A.1 abierta hasta completar la verificación primaria, la documentación cultural y narrativa pendiente y la auditoría integral.

## 6. Conclusión

El control confirma que la adjudicación preliminar contiene 72 enlaces y 63 synsets distintos. La discrepancia de 73 identificadores se explica por una mención contextual de un registro expresamente excluido. La corrección es de alcance documental; no altera el corpus ni la curaduría y no equivale al cierre de A.1.