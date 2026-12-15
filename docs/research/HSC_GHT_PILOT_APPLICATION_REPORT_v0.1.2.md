# H-SC — Informe G/H/T del piloto canónico v0.1.3

**Versión:** 0.1.2  
**Fecha:** 2026-12-15  
**Estado:** validación automatizada exitosa; artefacto reproducible archivado.

## 1. Registro de origen

- Registro canónico: `relation_instances_v0.1.3.json`.
- Esquema: versión 0.1.1.
- 24 instancias canónicas, 45 entidades y 14 contextos.
- 24 relaciones reales binarias; 0 n-arias.
- HSC-R-0024 registra la clasificación popular de 96-01 «desafío» en «tragedia» como asociación contextual documentada por el investigador.

## 2. Recuentos de proyección verificados

GitHub Actions **H-SC relation views #33**, run `49470678894`, commit probado `fc454624c2cf7f74587706891cc5a80fd4685d6d`, conclusión `success`.

| Salida | Recuento |
|---|---:|
| Instancias canónicas | 24 |
| Aristas de grafo | 24 |
| Hiperaristas | 24 |
| Incidencias | 48 |
| Entradas tensoriales por contexto | 25 |
| IDs de evidencia tensorial únicos | 24 |
| Relaciones n-arias reales | 0 |

La instancia HSC-R-0024 tiene dos contextos y por ello genera dos entradas tensoriales. Sigue siendo una sola instancia y una sola unidad de evidencia.

## 3. Pruebas

**13 pruebas automatizadas pasaron**, incluyendo:
- auditoría A.1 443/443;
- reconstrucción exacta desde grafo, hipergrafo y tensor;
- preservación de contexto y procedencia;
- no doble conteo entre proyecciones;
- preservación de relaciones paralelas;
- no colapsar contextos distintos;
- no convertir relaciones n-arias en cliques;
- concordancia del vocabulario relacional del registro, esquema y generador;
- preservación de la categoría popular de 96-01.

## 4. Artefacto

- Nombre: `hsc-relation-views-pilot-v0.1.3`.
- Artifact ID: `16847107482`.
- SHA-256: `b2104b76508ae1a6dba32f153867318febcd1d1defd0826ba1821599626b1d19`.
- Run: `49470678894`.

## 5. Límites

El piloto contiene 24 relaciones expresamente adjudicadas; no es una enumeración exhaustiva de todas las relaciones de los 443 registros. La prueba n-aria es sintética. La validación es estructural, no predictiva. No se selecciona una ecuación ni se estiman parámetros B/C.
