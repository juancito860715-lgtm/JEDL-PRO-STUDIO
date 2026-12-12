# Fase 14 — auditoría ampliada

La auditoría completa de `curation.json` incluye sus tres colecciones:
- `categories`: asignaciones curatoriales del diccionario.
- `synonym_groups`: 176 grupos y 698 variantes atribuidos a WordNet 3.0 / OMW.
- `relations`: 1.439 relaciones atribuidas a WordNet 3.0.

## Hallazgos principales

- **Categorías:** 534 asignaciones en 14 categorías. 503 registros usan el excerpt genérico "Clasificación en lote"; los otros 31 tienen excerpt no genérico, pero siguen pendientes de verificación contra la fuente primaria.
- **Sinónimos:** 176 grupos fueron marcados approved por `WordNet-Auto`; esto no constituye revisión humana independiente. Se detectan 2 conjuntos completos repetidos, 61 formas compartidas entre grupos y 6 grupos con duplicados internos tras normalizar mayúsculas y diacríticos. Se preservan para revisar sentido, variantes ortográficas y posibles nombres propios.
- **Relaciones:** 1.439 afirmaciones atribuidas a WordNet: 964 `narrower_than` derivadas de Hypernym, y 475 `part_of`.
- **Orientación:** 322 relaciones almacenadas como `subject part_of object` proceden de tipos WordNet Meronym. En esos tipos, el objeto es el merónimo del sujeto; la orientación sugerida es `object part_of subject`. Los registros originales se conservan sin reescritura y cada caso queda anotado como conflicto de orientación.
- **Triples repetidos:** 8 grupos coinciden después de normalización: 6 duplicados literales y 2 colisiones por diferencias de tildes. No se deduplican automáticamente.
- **Cobertura externa:** 983 términos únicos de extremos de relaciones y 617 términos únicos de sinónimos no forman parte de las 413 formas normalizadas del diccionario. Son expansión atribuida a WordNet, no términos del corpus cultural.

## Controles de interpretación

Los campos `approved`, los excerpts formulaicos y los localizadores de synset no demuestran que cada afirmación haya sido cotejada con la fuente primaria ni que el sentido inglés/español corresponda a cada entrada cultural. La auditoría conserva la atribución a WordNet y registra los problemas de orientación sin corregir silenciosamente los datos originales.

No se calcula acuerdo entre anotadores porque no existe una segunda revisión humana independiente documentada. La validación estructural del archivo sí se ejecuta automáticamente; la validación semántica independiente permanece abierta.
