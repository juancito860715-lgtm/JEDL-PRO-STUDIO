# H-SC — Índice de archivo, continuidad y próximos trabajos

**Versión:** 0.2.7  
**Fecha:** 2026-12-15  
**Estado:** A.1 cerrada para 443/443 registros; los cuatro flujos CI del PR #42 finalizaron en success; piloto G/H/T v0.1.3 y motor semántico revalidados dentro de sus alcances; límites predictivos y temporales preservados.  
**Repositorio:** `juancito860715-lgtm/JEDL-PRO-STUDIO`, rama `main`.

## 1. Directivas metodológicas vigentes

1. La curaduría autoral del investigador es la fuente primaria para los significados de A.1.
2. WordNet no es requisito de cierre; sus relaciones automáticas no son evidencia autoral ni se importan automáticamente.
3. No seleccionar anticipadamente una ecuación; comparar familias completas antes de decidir.
4. No confundir relaciones semánticas, lingüísticas, culturales, contextuales, narrativas ni causales.
5. No inferir relaciones por mera coaparición.
6. No convertir desconocido/no adjudicado en ausencia.
7. No contar varias vistas G/H/T de una instancia como varias unidades de evidencia.
8. Preservar ID, participantes, tipo, contexto, procedencia, aridad y estado epistemológico.
9. Las coincidencias históricas no constituyen validación independiente.
10. No modificar `source.json` ni `curation.json` sin autorización explícita.

## 2. Estado A.1

| Documento | Contenido | Estado |
|---|---|---|
| `HSC_A1_ADJUDICATION_REGISTER_v1.2.1.md` | Inventario histórico de las 443 entradas | Conservado como antecedente; sus estados 438+5 quedan sustituidos |
| `HSC_A1_ADJUDICATION_REGISTER_v1.2.2.md` | Adenda formal de cierre | Vigente como decisión metodológica: 443/443 cerradas |
| `HSC_A1_ADJUDICATION_REGISTER_v1.3.0.md` | Registro integral con estado por cada fila | Auditoría fila a fila: 443/443 cerradas |
| `HSC_A1_EXCEPTION_RECONCILIATION_v0.1.2.md` | Reconciliación de las cinco antiguas excepciones | Cinco cerradas; WordNet no es requisito |
| `HSC_A1_EXCEPTION_AUTHOR_GLOSSES_v0.1.1.md` | Glosas autorales y categoría popular de 96-01 | Fuente autoral preservada |
| `HSC_A1_CLOSURE_AUDIT_v1.0.1.md` | Auditoría A.1 con evidencia CI run 49470678894 | 443/443; cero abiertas; 10/10 bloques; éxito |

**Dictamen:** A.1 está cerrada para los 443 registros bajo los cuatro criterios acordados. 96-01 «desafío» queda en la categoría popular «tragedia» como asociación contextual/cultural, no como sinonimia lingüística. Las frases de estado abierto que aparecen en los diez bloques son instantáneas históricas y quedan supersedidas por el registro vigente v1.3.0.

## 3. Datos fuente e integridad

| Archivo | Estado conocido |
|---|---|
| `data/semantic-dictionary/source.json` | 443 registros; SHA `88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40` |
| `data/semantic-dictionary/curation.json` | 534 asignaciones de categoría, 176 grupos automáticos de sinónimos y 1.439 relaciones automáticas; SHA `f610ea9753eab5b38c69748a2dbbdce339b7741e` |
| Registro canónico v0.1.3 | 24 instancias, 45 entidades y 14 contextos |
| `historico.json` | 4.018 valores ordenados; SHA-256 `55d941a8ec921abe916362684ef90cce0e6e5183a6c96a68019f73f10cf14a6c`; sin claves de año/mes |
| Histórico temporal citado en el archivo estructural v1.3 | 5.228 apariciones; SHA declarado `2a6ece70aec8a9ecc7ebf3476e5af68a5f1b51596fe964b350a2c9ffeabff60f`; archivo original no localizado |

Los históricos de 4.018 y 5.228 valores no son intercambiables. No se declara ajuste temporal ni validación fuera de muestra hasta recuperar el histórico exacto y reconciliar su procedencia.

## 4. Representaciones G/H/T y validación estructural

| Artefacto | Contenido | Estado |
|---|---|---|
| `HSC_CANONICAL_RELATION_REGISTRY_SPEC_v0.1.0.md` | Especificación de identidad y procedencia relacional | Vigente |
| `schemas/hsc_relation_instance_registry.schema.json` | Vocabulario ampliado, versión 0.1.1 | Actualizado |
| `data/semantic-dictionary/relation_instances_v0.1.3.json` | Piloto de 24 relaciones, 45 entidades y 14 contextos | Nueva versión |
| `scripts/hsc/build_relation_views.py` | Generador G/H/T con validación del tipo relacional | Actualizado |
| `scripts/hsc/a1_closure_audit.py` | Conciliación automatizada fuente/registro A.1 | Incorporado |
| `tests/hsc/test_relation_views.py` | Reconstrucción, contexto, procedencia, no doble conteo y vocabulario | Suite ampliada |
| `tests/hsc/test_a1_closure.py` | Cobertura y estado de los 443 registros | Incorporado |
| `HSC_GHT_PILOT_APPLICATION_REPORT_v0.1.2.md` | Resultados y evidencia CI del piloto v0.1.3 | 13 pruebas; 24 aristas, 24 hiperaristas, 48 incidencias, 25 entradas tensoriales |

La instancia HSC-R-0024 registra la categoría popular de 96-01 «desafío» como asociación contextual. Sus dos contextos generan dos entradas tensoriales, pero sigue siendo una sola instancia y un solo ID de evidencia. El piloto real contiene relaciones binarias; la prueba n-aria continúa siendo sintética.

## 5. Procedencia de la curaduría semántica

`curation.json` conserva su contenido y SHA. La auditoría identificó:
- 534 asignaciones de categoría con revisor `JEDL-curator`.
- 176 grupos de sinónimos con revisor `WordNet-Auto`.
- 1.439 relaciones con revisor `WordNet-Auto`.

Los grupos y relaciones automáticos se tratan como candidatos de referencia, no como evidencia autoral activa. La auditoría registra 61 términos normalizados compartidos entre grupos, 6 grupos con duplicados internos normalizados y 8 tripletas término/predicado/término duplicadas. Las 1.439 relaciones están expresadas por términos, no por IDs de entrada. No se corrige ni elimina nada de `curation.json`; el runtime excluye esos candidatos hasta que exista adjudicación humana explícita.

Documento: `SEMANTIC_CURATION_PROVENANCE_AUDIT_v1.0.1.md`; artefacto CI run 49470678923.

## 6. Familias matemáticas reevaluadas

Documento vigente: `HSC_MODEL_FAMILY_REEVALUATION_v0.1.0.md`.

La reevaluación formal posterior al cierre de A.1 compara:
- condiciones iniciales I–III;
- parámetros B0–B5;
- trayectorias C1–C5, incluido Lorenz como hipótesis;
- características lingüísticas como bloque experimental independiente;
- función de comparación y ordenamiento de candidatos.

**Resultado:** no se selecciona una ecuación ni se estiman parámetros. B0 es referencia; B1–B3 son familias alternativas; B4 requiere control de redundancia; B5 ofrece mayor trazabilidad, pero depende de ampliar el registro. C1–C3 tienen propiedades disipativas bajo condiciones explícitas; C4 exige evidencia de orden superior y estabilidad; C5 no recibe prioridad por su complejidad.

## 7. Revalidación integral completada

Informe consolidado: `HSC_PRECORRECTION_REVALIDATION_REPORT_v1.0.0.md`. PR #42 se fusionó en main con merge commit `5151c0fd215a8a7e554c291330af9e5ff450c2f2`. Los cuatro flujos CI, ejecutados sobre el commit `fc454624c2cf7f74587706891cc5a80fd4685d6d`, concluyeron en success:

| Flujo | Run ID | Workflow | Resultado |
|---|---:|---:|---|
| Núcleo y arquitectura | 49470678941 | #111 | success |
| Motor semántico | 49470678923 | #56 | success |
| Gobernanza de skills | 49470678992 | #174 | success |
| Vistas relacionales H-SC | 49470678894 | #33 | success |

Artefactos: H-SC ID `16847107482`, SHA-256 `b2104b76508ae1a6dba32f153867318febcd1d1defd0826ba1821599626b1d19`; auditoría semántica ID `16847416178`, SHA-256 `dfc1396790f9e8e030df8e1fc60db221330b56b53710c9099983e05ba9aa7547`.

## 8. Próximos trabajos

1. Completar CI de la rama y corregir cualquier fallo sin alterar los JSON fuente.
2. Ampliar el registro canónico desde relaciones explícitas de los diez bloques A.1; no inferir por coaparición.
3. Recuperar y verificar el histórico temporal original o declarar una fuente temporal nueva con hash.
4. Comparar B0–B5 mediante ablación, colinealidad, identificabilidad y sensibilidad.
5. Comparar C1–C5 bajo condiciones iniciales y parámetros especificados antes de evaluar.
6. Separar demostraciones analíticas, pruebas sintéticas, validación estructural y evaluación temporal.
7. Mantener sin seleccionar una ecuación definitiva hasta completar las comparaciones.

## 9. Trazabilidad

- A.1 cierre y reconciliación autoral: commits `471e725` y `3d00e37`.
- Reevaluación matemática formal: commit `3c0646a`.
- Índices v0.2.5 y v0.2.6 se conservan como antecedentes; esta versión registra resultados CI posteriores.
- No se modificaron `source.json` ni `curation.json`; sus SHA Git blob siguen siendo `88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40` y `f610ea9753eab5b38c69748a2dbbdce339b7741e`.
