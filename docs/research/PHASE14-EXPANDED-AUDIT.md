# Fase 14 — auditoría ampliada

La auditoría completa de `curation.json` incluye sus tres colecciones:
- `categories`: asignaciones curatoriales del diccionario.
- `synonym_groups`: grupos atribuidos a WordNet 3.0 / OMW.
- `relations`: relaciones atribuidas a WordNet 3.0.

Hallazgo crítico de mapeo: 322 relaciones almacenadas como `subject part_of object` proceden de tipos WordNet Meronym. En esos tipos, el objeto es el merónimo (parte/miembro/sustancia) del sujeto; por tanto, la orientación sugerida es `object part_of subject`. Los registros originales se conservan sin reescritura y cada caso queda anotado como conflicto de orientación.

También se conservan 6 grupos de triples duplicados con sus localizadores de synset, sin deduplicarlos automáticamente. Los grupos de sinónimos repetidos se mantienen como afirmaciones distintas pendientes de revisión de sentido.

Los estados `approved` y el revisor `WordNet-Auto` no se interpretan como verificación humana independiente. Las afirmaciones WordNet quedan atribuidas a la fuente, no verificadas para el corpus cultural.
