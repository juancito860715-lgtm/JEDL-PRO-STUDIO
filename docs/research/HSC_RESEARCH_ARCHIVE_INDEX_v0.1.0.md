# H-SC — Índice de archivo, continuidad y próximos trabajos

**Versión:** 0.1.0  
**Fecha:** 2026-12-14  
**Estado:** índice inicial de continuidad documental.  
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
| `HSC_MATHEMATICAL_REPRESENTATIONS_COMPARISON_v0.1.0.md` | Grafo multicapa, normalizaciones, hipergrafo, tensor contextual, integración común, compatibilidad con B/C y protocolo de pruebas | Comparación conceptual/formal inicial completada; pruebas pendientes |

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
- Definir formalmente el registro canónico de instancias relacionales.
- Establecer diccionario de tipos, contextos, aridad, dirección y procedencia.
- Especificar transformaciones reversibles o declarar explícitamente sus pérdidas.
- Implementar pruebas sintéticas de reconstrucción, colisión, pérdida y doble conteo.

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

El repositorio contiene documentos de A.1 y un registro de adjudicación v1.1.0. Ese registro declara 438/443 curadurías autorales recibidas, cinco aportes específicos pendientes y 443 adjudicaciones relacionales pendientes en el eje B del propio registro. Otro documento metodológico distingue el cierre de recepción de curaduría autoral del cierre de adjudicación analítica.

Por tanto, este índice no declara por sí mismo que las 443 adjudicaciones individuales estén completas ni modifica los estados anteriores. Cualquier actualización de A.1 debe reconciliar explícitamente las decisiones posteriores del investigador con el registro existente, preservando versiones y sin borrar el historial.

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

Esta actualización archiva análisis conceptuales y formales desarrollados en conversación. No afirma que:
- se hayan ejecutado pruebas sintéticas;
- se hayan ejecutado pruebas con el corpus;
- se haya implementado código de integración;
- se haya elegido una representación;
- se haya elegido una ecuación, familia dinámica o conjunto definitivo de parámetros;
- se haya cerrado automáticamente la adjudicación individual de A.1.

