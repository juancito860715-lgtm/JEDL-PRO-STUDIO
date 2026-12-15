# H-SC / Motor semántico — Auditoría de procedencia de curadurías automáticas

**Versión:** 1.0.0  
**Fecha:** 2026-12-15  
**Estado:** política de procedencia implementada en código; validación CI de la nueva versión pendiente.

## 1. Hallazgo previo

La auditoría del motor semántico falló al tratar todos los registros de `curation.json` con estado textual `approved` como evidencia activa. La inspección de procedencia mostró tres poblaciones distintas:

| Colección | Registros | Revisor/procedencia | Tratamiento efectivo |
|---|---:|---|---|
| Categorías | 534 | `JEDL-curator` | Curaduría activa; 443 entradas cubiertas |
| Grupos de sinónimos | 176 | `WordNet-Auto` | Candidatos automáticos; no se cargan como sinónimos aprobados |
| Relaciones | 1.439 | `WordNet-Auto` | Candidatos automáticos; no se cargan como relaciones aprobadas |

La etiqueta `status: approved` heredada de los registros automáticos no basta para convertir una extracción automática en adjudicación autoral. El campo de procedencia `reviewed_by: WordNet-Auto` prevalece para determinar que son candidatos no revisados por el investigador.

## 2. Problemas detectados en los candidatos automáticos

La normalización usada por el motor detecta:
- 61 términos normalizados presentes en más de un grupo automático de sinónimos.
- 6 grupos automáticos con duplicados internos tras normalización.
- 8 tripletas de relación término/predicado/término duplicadas entre los registros automáticos.
- Los 1.439 registros automáticos de relación usan términos, no IDs de entrada de la fuente; por tanto, no cumplen el contrato de relaciones curadas vinculadas a entradas.

Estos datos no se eliminan ni se corrigen silenciosamente. Se conservan como candidatos y sus problemas se informan como diagnósticos; no se incorporan al runtime.

## 3. Política implementada

- Las 534 asignaciones de categoría revisadas por `JEDL-curator` continúan validándose y cargándose.
- Los 176 grupos `WordNet-Auto` se contabilizan como candidatos, no como grupos aprobados activos.
- Las 1.439 relaciones `WordNet-Auto` se contabilizan como candidatos, no como relaciones aprobadas activas.
- El runtime no debe crear sinónimos, aristas ni comparaciones semánticas a partir de estos candidatos automáticos.
- Los grupos y relaciones humanos/autorales siguen sometidos a las validaciones estrictas previas: IDs, procedencia, tipos y no ambigüedad de los sinónimos activos.

## 4. Inmutabilidad y procedencia

- `curation.json` no se modifica.
- SHA Git blob preservado: `f610ea9753eab5b38c69748a2dbbdce339b7741e`.
- `source.json` no se modifica.
- SHA Git blob preservado: `88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40`.

La actualización cambia la interpretación operativa en el validador/runtime, no reescribe el expediente fuente ni afirma que los candidatos hayan sido revisados manualmente.

## 5. Límites

Esta auditoría no convierte los candidatos en evidencia lingüística verificada ni en relaciones de la charada común. Tampoco modifica el cierre A.1 ni las fases matemáticas B–E. Las consultas WordNet no son requisito de A.1 y las asociaciones automáticas no se usan para completar relaciones.

## 6. Verificación

La nueva ejecución CI debe comprobar:
- 534 asignaciones de categorías y cobertura de las 443 entradas;
- 176 grupos y 1.439 relaciones automáticas retenidas como candidatos;
- cero candidatos automáticos importados al runtime;
- las 16 skills y las 4.950 comparaciones por pares sin utilizar esos candidatos como evidencia;
- integridad de `source.json` y `curation.json` antes/después.

El estado final de CI se documentará solo después de observar la ejecución real.
