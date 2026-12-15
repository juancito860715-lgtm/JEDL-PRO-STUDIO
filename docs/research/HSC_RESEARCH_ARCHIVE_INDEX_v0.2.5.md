# H-SC — Índice de archivo, continuidad y próximos trabajos

**Versión:** 0.2.5  
**Fecha:** 2026-12-15  
**Estado:** A.1 cerrada para 443/443 registros; cero excepciones abiertas; piloto G/H/T v0.1.3 ampliado a 24 relaciones canónicas; preflight estático sin inconsistencias; CI de la rama aún sin verificar.  
**Repositorio:** `juancito860715-lgtm/JEDL-PRO-STUDIO`, rama `main`.

## 1. Propósito

Este índice establece el repositorio como expediente persistente de la investigación H-SC. Las conversaciones pueden desarrollar análisis, pero un análisis no se considera archivado hasta que exista un documento versionado en el repositorio y se haya verificado su contenido.

El índice debe actualizarse cada vez que se archive una decisión metodológica, comparación formal, protocolo de prueba, resultado o cambio de estado.

## 2. Directivas permanentes

1. No seleccionar anticipadamente una ecuación.
2. Comparar familias completas de modelos y sus supuestos, propiedades, ventajas, limitaciones y compatibilidad antes de seleccionar.
3. No confundir relaciones semánticas, lingüísticas, culturales, contextuales, narrativas ni causales.
4. No inferir relaciones por mera coaparición.
5. No convertir desconocido/no adjudicado en ausencia.
6. No contar dos veces una misma instancia relacional al generar variables o parámetros.
7. Preservar la identidad, el contexto y la procedencia de cada relación.
8. Las curadurías autorales se preservan como tales; el contraste documental externo es independiente.
9. Las coincidencias históricas no constituyen validación independiente.
10. Toda decisión importante, prueba y modificación se versiona y se verifica.
11. No modificar `source.json` ni `curation.json` sin autorización explícita.
12. No declarar una prueba, auditoría o validación como realizada sin evidencia reproducible.

## 3. Preguntas rectoras de la investigación matemática

- ¿Cómo convertir las relaciones semánticas en condiciones iniciales?
- ¿Deben intervenir las características lingüísticas en los parámetros?
- ¿Cómo representar matemáticamente la trayectoria?
- ¿Cómo comparar la representación dinámica con la estructura semántica de los candidatos?
- ¿Cómo evaluar y ordenar los posibles números siguientes?

Estas preguntas siguen abiertas como líneas de investigación; este archivo no fija sus respuestas.

## 4. Registro de análisis matemáticos archivados

| Documento | Contenido | Estado |
|---|---|---|
| `HSC_MATHEMATICAL_REPRESENTATIONS_COMPARISON_v0.1.0.md` | Grafo multicapa, normalizaciones, hipergrafo, tensor contextual, integración común, compatibilidad con B/C | Comparación conceptual/formal inicial completada; pruebas pendientes |
| `HSC_A1_ADJUDICATION_REGISTER_v1.3.0.md` | Registro integral de A.1: 443/443 registros cerrados en el alcance de cuatro criterios | Cierre completo; cero excepciones abiertas |
| `HSC_CANONICAL_RELATION_REGISTRY_SPEC_v0.1.0.md` | Identidad relacional, participantes, tipos, contextos, procedencia, aridad y proyecciones G/H/T | Especificación inicial completada; pruebas pendientes |
| `schemas/hsc_relation_instance_registry.schema.json` | Esquema estructural JSON del registro canónico | Creado; validación automatizada pendiente |
| `data/semantic-dictionary/relation_instances_v0.1.3.json` | Piloto ampliado de 24 instancias, 45 entidades y 14 contextos | Proyecciones G/H/T y categoría popular de 96-01 incorporadas; no representa todas las relaciones del corpus |

El documento incorpora los análisis previos desarrollados en conversación sobre:
- matrices de adyacencia por capas;
- normalización simétrica y por filas;
- diferencia entre grafos e hipergrafos;
- pérdida de identidad al proyectar hiperaristas a pares;
- matrices de incidencia;
- tensores relacionales y contextuales;
- descomposiciones CP y Tucker;
- riesgos de colapsar contextos y de doble conteo;
- integración mediante registro canónico y vistas derivadas.

## 5. Trabajo por realizar

### A. Representación y estructura
- Validar automáticamente el esquema y el registro piloto.
- Ampliar el registro con las instancias documentadas del subconjunto elegible, sin inferir relaciones por coaparición.
- Implementar transformaciones reproducibles grafo/hipergrafo/tensor.
- Implementar pruebas sintéticas de reconstrucción, colisión, pérdida y doble conteo.
- Incorporar relaciones n-arias únicamente cuando exista evidencia explícita de su estructura grupal.

### B. Parámetros
- Comparar variables derivadas de grafo, hipergrafo, tensor y registro canónico.
- Examinar redundancia, colinealidad, identificabilidad y sensibilidad.
- Establecer criterios de ablación y comparación sin seleccionar pesos arbitrariamente.

### C. Dinámica
- Comparar operadores de grafo, hipergrafo y operadores por tipo/contexto.
- Estudiar condiciones iniciales, estabilidad, existencia, sensibilidad y unidades.
- Examinar interacciones de orden superior solo cuando la estructura relacional las justifique.
- Comparar trayectorias con la estructura semántica sin equiparar similitud matemática y validez cultural.

### D. Validación
- Ejecutar primero pruebas sintéticas controladas.
- Ejecutar después pruebas estructurales sobre el corpus con versión de datos identificada.
- Separar ajuste, evaluación y validación; evitar fuga de información y validación circular.
- Registrar métricas, configuraciones, código, resultados y limitaciones.

## 6. Estado y límites conocidos del expediente A.1

El registro vigente es `HSC_A1_ADJUDICATION_REGISTER_v1.3.0.md`: 443 registros cerrados bajo los cuatro criterios de A.1; cero excepciones abiertas. La curaduría autoral es la fuente primaria de los significados y correspondencias. WordNet es opcional y no es requisito de cierre. La reconciliación final de las cinco entradas se documenta en `HSC_A1_EXCEPTION_RECONCILIATION_v0.1.2.md`.

La correspondencia popular de 96-01 «desafío» en la categoría «tragedia» se registra como asociación cultural/contextual, no como sinonimia lingüística.

El cierre A.1 no equivale a enumerar todas las relaciones binarias o n-arias posibles. La enumeración de instancias relacionales continúa en el registro canónico, sin inferir relaciones por coaparición y sin convertir `no adjudicado` en ausencia.

## 7. Aplicación G/H/T, cierre A.1 y procedencia semántica (actualización v0.2.5)

| Documento | Contenido | Estado |
|---|---|---|
| `HSC_A1_CLOSURE_AUDIT_v1.0.0.md` | Conciliación de los 443 IDs, expresiones y estados; cinco entradas reconciliadas | A.1 cerrada; auditoría reproducible incorporada |
| `HSC_A1_EXCEPTION_RECONCILIATION_v0.1.2.md` | Retirada del requisito WordNet y cierre de las cinco entradas | Completa |
| `HSC_GHT_PILOT_APPLICATION_REPORT_v0.1.1.md` | Corrección del vocabulario del esquema y ampliación del piloto | CI de esta revisión por verificar |
| `data/semantic-dictionary/relation_instances_v0.1.3.json` | 24 relaciones canónicas, 45 entidades, 14 contextos | Piloto ampliado; no es enumeración exhaustiva |
| `scripts/hsc/a1_closure_audit.py` | Auditoría automatizada de integridad A.1 | Implementada |
| `tests/hsc/test_a1_closure.py` | Prueba de cobertura y cierre de 443 registros | Incorporada a CI |

La nueva instancia HSC-R-0024 conserva la categoría popular de 96-01 «desafío» como asociación contextual documentada por el investigador. Las vistas G/H/T comparten el mismo ID de evidencia; no se cuentan como tres observaciones.

**Límite de cobertura:** 443 es el número de entradas del corpus, no el número de relaciones. El piloto v0.1.3 contiene 24 instancias expresamente adjudicadas; no pretende enumerar todas las relaciones posibles.

| `SEMANTIC_CURATION_PROVENANCE_AUDIT_v1.0.0.md` | Separación de las 176 agrupaciones y 1.439 relaciones `WordNet-Auto` como candidatos no activos | Política implementada; CI pendiente de resultado verificable |

## 8. Política de archivo y recuperación de contexto

Cada nuevo análisis archivado debe incluir:
- título, versión, fecha y estado;
- pregunta de investigación;
- definiciones y notación;
- supuestos;
- alternativas comparadas;
- ventajas, limitaciones y condiciones de aplicación;
- relación con las fases A, B, C, D y E;
- pruebas realizadas y pendientes;
- datos/archivos/commits utilizados;
- conclusión provisional y decisiones no tomadas.

Al comenzar una continuación, consultar este índice y los documentos citados, además de verificar si existen versiones posteriores. No asumir que una conversación es la fuente más reciente cuando el repositorio puede contener una actualización posterior.

## 9. Límites de esta actualización

Esta versión archiva resultados estructurales verificados. No afirma que:
- se haya completado la enumeración relacional exhaustiva de los 443 registros;
- se hayan estimado parámetros B o ajustado trayectorias C;
- se haya seleccionado una ecuación definitiva o validado capacidad predictiva;
- se haya elegido una representación matemática definitiva;
- se hayan seleccionado parámetros B o una familia de trayectorias C;
- se haya elegido una ecuación o conjunto definitivo de parámetros.
