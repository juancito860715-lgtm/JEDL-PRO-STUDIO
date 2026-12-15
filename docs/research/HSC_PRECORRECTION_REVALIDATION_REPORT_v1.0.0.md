# H-SC — Informe de revalidación integral de los análisis existentes

**Versión:** 1.0.0  
**Fecha:** 2026-12-15  
**PR de integración:** #42, fusionado en `main`.  
**Commit probado por CI:** `fc454624c2cf7f74587706891cc5a80fd4685d6d`.  
**Merge commit:** `5151c0fd215a8a7e554c291330af9e5ff450c2f2`.

## 1. Resultado ejecutivo

Los cuatro flujos de GitHub Actions asociados al PR #42 terminaron en `success`. A.1 queda cerrada para 443/443 registros. El piloto G/H/T v0.1.3 pasó 13 pruebas automatizadas. La auditoría descriptiva del motor semántico completó las 16 skills y 4.950 comparaciones por pares. La gobernanza de skills y las validaciones de núcleo/arquitectura también pasaron.

## 2. Evidencia de CI

| Flujo | Run ID | Workflow # | Conclusión |
|---|---:|---:|---|
| Project core and architecture validation | 49470678941 | 111 | success |
| Semantic dictionary engine | 49470678923 | 56 | success |
| Skill governance gate | 49470678992 | 174 | success |
| H-SC relation views | 49470678894 | 33 | success |

Todos corresponden al commit probado `fc454624c2cf7f74587706891cc5a80fd4685d6d`.

## 3. Auditoría A.1

- Fuente: 443 entradas, 443 IDs únicos, 100 números.
- Registro: 443 filas, 443 cerradas, 0 abiertas.
- IDs ausentes: 0; IDs extra: 0.
- Diferencias de ID/número/expresión: 0.
- Bloques A.1 presentes: 10/10.
- SHA Git blob de `source.json`: `88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40`.

Las cinco entradas antes controladas fueron reconciliadas con glosas autorales. WordNet ya no es requisito de A.1. 96-01 «desafío» quedó en la categoría popular «tragedia» como asociación cultural/contextual, no sinonimia.

## 4. Auditoría G/H/T

- 24 instancias canónicas, 45 entidades, 14 contextos.
- 24 aristas, 24 hiperaristas, 48 incidencias.
- 25 entradas tensoriales por contexto, 24 IDs de evidencia únicos.
- 0 relaciones n-arias reales.
- 13 pruebas pasaron.
- Artefacto ID `16847107482`; SHA-256 `b2104b76508ae1a6dba32f153867318febcd1d1defd0826ba1821599626b1d19`.

## 5. Auditoría del motor semántico

- 534 asignaciones de categoría activas; 443 entradas clasificadas; 0 sin categoría.
- 176 grupos de sinónimos WordNet-Auto y 1.439 relaciones WordNet-Auto retenidos como candidatos, no como evidencia activa.
- Diagnósticos: 61 términos normalizados compartidos entre grupos, 6 grupos con duplicados internos y 8 tripletas relacionales duplicadas.
- 16/16 skills aprobadas; 0 fallidas.
- 4.950 comparaciones por pares.
- Artefacto ID `16847416178`; SHA-256 `dfc1396790f9e8e030df8e1fc60db221330b56b53710c9099983e05ba9aa7547`.

## 6. Revisión matemática y límite temporal

Se preserva `HSC_MODEL_FAMILY_REEVALUATION_v0.1.0.md`, que compara familias B0–B5 y C1–C5 sin seleccionar una ecuación ni estimar parámetros.

No se ejecutó validación temporal ni predictiva: el artefacto declara que el histórico de sorteos no se cargó y que `predictive_evaluation=false`. Sigue pendiente reconciliar la diferencia documental entre 4.018 valores del archivo histórico disponible y 5.228 apariciones citadas en el archivo estructural. No se deben mezclar ni usar como si fueran el mismo conjunto.

## 7. Inmutabilidad y conclusión

- `source.json` conserva SHA Git blob `88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40`.
- `curation.json` conserva SHA Git blob `f610ea9753eab5b38c69748a2dbbdce339b7741e`.
- Ninguno fue modificado.

**Conclusión:** los análisis estructurales y de software existentes se revalidaron con éxito en los alcances indicados. Esto no equivale a validar predicción ni a completar la extracción exhaustiva de relaciones de todo el corpus.
