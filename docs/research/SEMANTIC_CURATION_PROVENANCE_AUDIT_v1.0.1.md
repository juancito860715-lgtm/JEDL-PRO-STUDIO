# H-SC — Auditoría de procedencia de la curaduría semántica

**Versión:** 1.0.1  
**Fecha:** 2026-12-15  
**Estado:** auditoría integral del motor semántico exitosa; candidatos automáticos excluidos del runtime.

## 1. Procedencia y recuentos

GitHub Actions **Semantic dictionary engine #56**, run ID `49470678923`, commit probado `fc454624c2cf7f74587706891cc5a80fd4685d6d`, conclusión `success`.

| Colección | Total | Tratamiento |
|---|---:|---|
| Asignaciones de categoría JEDL-curator | 534 | Curaduría activa; cubren las 443 entradas |
| Grupos de sinónimos WordNet-Auto | 176 | Candidatos automáticos; no cargados como evidencia curada |
| Relaciones WordNet-Auto | 1.439 | Candidatos automáticos; no cargados como relaciones curadas |

Los estados textuales `approved` heredados de las extracciones automáticas no sustituyen la adjudicación del investigador. El origen `WordNet-Auto` determina que se conserven como candidatos.

## 2. Diagnósticos de los candidatos

- 61 términos normalizados aparecen en más de un grupo automático.
- 6 grupos automáticos contienen duplicados internos tras normalización.
- 8 tripletas término/predicado/término aparecen duplicadas.
- Las 1.439 relaciones están expresadas por términos, no por IDs de entrada de la fuente.

Los candidatos se conservan sin modificación en `curation.json`, pero no se importan al runtime. El código sigue aplicando validaciones estrictas a cualquier grupo o relación revisado por una persona.

## 3. Auditoría exhaustiva del corpus y skills

El artefacto `semantic-engine-audits` registra:
- 443 entradas fuente y 100 números.
- 534 asignaciones de categoría; 443 entradas clasificadas; 0 sin categoría.
- 413 términos normalizados únicos y 30 grupos de polisemia detectados por coincidencia exacta en la fuente.
- 16 skills registradas, 16 ejecutadas, 16 aprobadas y 0 fallidas.
- 4.950 comparaciones por pares de números.
- Los candidatos automáticos no se cargaron como evidencia activa.
- `source.json` y `curation.json` conservaron exactamente su SHA-256 antes/después.

### Resultado por alcance

SK01–SK16 pasaron. El SK04 comprobó 874 términos de entrada contra la política candidate-only; SK14 y SK15 ejecutaron 4.950 comparaciones cada uno. SK07 devolvió 30 asociaciones exactas observadas por repetición de términos en la fuente; no son relaciones automáticas WordNet.

## 4. Artefacto

- Nombre: `semantic-engine-audits`.
- Artifact ID: `16847416178`.
- SHA-256: `dfc1396790f9e8e030df8e1fc60db221330b56b53710c9099983e05ba9aa7547`.
- Run: `49470678923`.

## 5. Límites

La auditoría es descriptiva y de validación de software. El histórico de sorteos no se cargó; `historical_draw_data_loaded=false`; `predictive_evaluation=false`. No genera candidatos ni prueba capacidad predictiva. Las relaciones WordNet automáticas no se consideran evidencia independiente ni se importan.
