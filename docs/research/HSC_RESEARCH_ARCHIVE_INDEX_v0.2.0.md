# H-SC — Índice de archivo, continuidad y próximos trabajos

**Versión:** 0.2.0  
**Fecha:** 2026-12-14  
**Estado:** índice de continuidad actualizado; A.1 reconciliada en alcance operativo y registro canónico relacional formalizado en versión piloto.  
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
| `HSC_A1_ADJUDICATION_REGISTER_v1.2.0.md` | Reconciliación de A.1: 438 registros cerrados en el alcance de cuatro criterios y cinco excepciones controladas | Cierre operativo reconciliado; excepciones excluidas temporalmente |
| `HSC_CANONICAL_RELATION_REGISTRY_SPEC_v0.1.0.md` | Identidad relacional, participantes, tipos, contextos, procedencia, aridad y proyecciones G/H/T | Especificación inicial completada; pruebas pendientes |
| `schemas/hsc_relation_instance_registry.schema.json` | Esquema estructural JSON del registro canónico | Creado; validación automatizada pendiente |
| `data/semantic-dictionary/relation_instances_v0.1.0.json` | Piloto de 16 instancias relacionales explícitas y 29 entidades | Piloto inicial; no representa las 438 entradas completas |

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

El registro `HSC_A1_ADJUDICATION_REGISTER_v1.2.0.md` reconcilia el estado: 438 registros quedan cerrados operativamente bajo los cuatro criterios de A.1; cinco excepciones quedan individualizadas, controladas y temporalmente excluidas de la generación matemática. La versión v1.1.0 se conserva como antecedente histórico y no se sobrescribe.

El cierre A.1 no equivale a enumerar todas las relaciones binarias o n-arias posibles. Esa tarea se realiza ahora mediante el registro canónico de instancias relacionales, que conserva IDs, participantes, tipo, contexto, procedencia y aridad. El piloto actual incluye 16 relaciones explícitas; no importa automáticamente las relaciones `WordNet-Auto` de `curation.json`.

## 7. Política de archivo y recuperación de contexto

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

## 8. Límites de esta actualización

Esta actualización archiva análisis y cambios de estado verificados en GitHub. No afirma que:
- se hayan ejecutado pruebas sintéticas automatizadas;
- se hayan ejecutado pruebas con las 438 entradas elegibles;
- se haya implementado el generador de vistas G/H/T;
- se haya elegido una representación matemática definitiva;
- se haya elegido una ecuación, familia dinámica o conjunto definitivo de parámetros;
- las cinco excepciones de A.1 hayan sido resueltas.

