# H-SC — Índice de archivo, continuidad y próximos trabajos

**Versión:** 0.2.4  
**Fecha:** 2026-12-15  
**Estado:** índice actualizado; generador G/H/T implementado y probado sobre piloto expandido de 23 relaciones; cinco excepciones A.1 tienen glosas autorales recibidas; cuatro contrastes WordNet y una adjudicación charadera continúan pendientes.  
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
| `HSC_A1_ADJUDICATION_REGISTER_v1.2.1.md` | Reconciliación de A.1: 438 registros cerrados en el alcance de cuatro criterios y cinco excepciones controladas | Cierre operativo reconciliado; excepciones excluidas temporalmente |
| `HSC_CANONICAL_RELATION_REGISTRY_SPEC_v0.1.0.md` | Identidad relacional, participantes, tipos, contextos, procedencia, aridad y proyecciones G/H/T | Especificación inicial completada; pruebas pendientes |
| `schemas/hsc_relation_instance_registry.schema.json` | Esquema estructural JSON del registro canónico | Creado; validación automatizada pendiente |
| `data/semantic-dictionary/relation_instances_v0.1.2.json` | Piloto expandido de 23 instancias, 43 entidades y 13 contextos | Proyecciones G/H/T reproducibles; CI exitoso; no representa todas las relaciones de los 438 elegibles |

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

El registro `HSC_A1_ADJUDICATION_REGISTER_v1.2.1.md` reconcilia el estado: 438 registros quedan cerrados operativamente bajo los cuatro criterios de A.1; cinco excepciones quedan individualizadas, controladas y temporalmente excluidas. La nota `HSC_A1_EXCEPTION_RECONCILIATION_v0.1.0.md` corrige la descripción de 96-01 «desafío»: su glosa léxica sí aparece en el bloque 91–99, pero sigue faltando la correspondencia específica dentro de la charada común. La versión v1.1.0 se conserva como antecedente histórico y no se sobrescribe.

El cierre A.1 no equivale a enumerar todas las relaciones binarias o n-arias posibles. Esa tarea se realiza ahora mediante el registro canónico de instancias relacionales, que conserva IDs, participantes, tipo, contexto, procedencia y aridad. El piloto actual incluye 23 relaciones explícitas; no importa automáticamente las relaciones `WordNet-Auto` de `curation.json`.

## 7. Aplicación G/H/T y excepciones A.1 (actualización v0.2.3)

| Documento | Contenido | Estado |
|---|---|---|
| `HSC_GHT_PILOT_APPLICATION_REPORT_v0.1.0.md` | Generador, vistas, reconstrucción, invariantes, CI y límites de expansión | Aplicación del piloto completada; expansión total pendiente |
| `HSC_A1_EXCEPTION_RECONCILIATION_v0.1.1.md` | Estado actualizado de las cinco excepciones tras recibir glosas autorales | Cuatro contrastes WordNet y una correspondencia charadera siguen pendientes |\n| `HSC_A1_EXCEPTION_AUTHOR_GLOSSES_v0.1.0.md` | Glosas y distinciones semánticas autorales de polvorín, cetro, Banderas, leontina y desafío | Glosas recibidas y archivadas; no equivalen a WordNet ni cierran A.1 |
| `scripts/hsc/build_relation_views.py` | Generador determinista de vistas G/H/T | Implementado |
| `tests/hsc/test_relation_views.py` | Diez pruebas de integridad, reconstrucción, contexto, procedencia, paralelismo, no doble conteo y n-arias sintéticas | CI exitoso |
| `.github/workflows/hsc-relation-views.yml` | Flujo de construcción, pruebas y artefacto | CI run 49466420687: success |

**Resultado de aplicación:** registro v0.1.2: 23 relaciones canónicas, 43 entidades, 13 contextos; 23 aristas de grafo, 23 hiperaristas, 46 filas de incidencia y 23 coordenadas tensoriales. La unidad de evidencia sigue siendo el ID canónico; las tres vistas no se suman como tres observaciones.

**Límite de cobertura:** 438 es el número de registros elegibles de A.1, no el número de relaciones. El registro v0.1.2 no enumera todas las relaciones de esos 438 registros. Solo se añadieron relaciones respaldadas por afirmaciones explícitas en bloques A.1. No se convierten descripciones aisladas ni coapariciones en aristas.

**Excepciones:** las cinco siguen controladas y excluidas. Las cinco glosas autorales ya fueron recibidas y archivadas. Para 96-01 falta la correspondencia charadera; para las otras cuatro faltan los contrastes WordNet individuales verificables. Las cinco permanecen excluidas.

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
- se hayan ejecutado pruebas sobre la totalidad de los 438 registros elegibles;
- se haya completado la enumeración relacional de esos 438 registros;
- las cinco excepciones de A.1 hayan sido resueltas;
- se haya elegido una representación matemática definitiva;
- se hayan seleccionado parámetros B o una familia de trayectorias C;
- se haya elegido una ecuación o conjunto definitivo de parámetros.
