# H-SC — Informe de aplicación G/H/T y auditoría de cierre A.1

**Versión:** 0.1.1  
**Fecha:** 2026-12-15  
**Estado:** piloto ampliado a 24 relaciones canónicas; vocabulario del esquema reconciliado; CI pendiente de resultado verificable; preflight estático de integridad estructural sin errores.

## 1. Alcance

Esta versión incorpora la corrección de A.1 y vuelve a examinar el piloto G/H/T existente. El cierre descriptivo A.1 no equivale a enumerar todas las relaciones posibles del corpus.

## 2. Cambios y hallazgos

- Se conservan las 23 instancias canónicas del piloto v0.1.2.
- Se incorpora HSC-R-0024: clasificación popular de 96-01 «desafío» en la categoría «tragedia», como `contextual_association` documentada por el investigador.
- El piloto v0.1.3 contiene 24 relaciones canónicas, 45 entidades y 14 contextos; todas las relaciones reales del piloto son binarias.
- Se corrigió el enum del esquema para incluir los seis tipos relacionales ya utilizados por el registro y se añadió una comprobación explícita de vocabulario al generador.
- Las pruebas incluyen la correspondencia de «desafío» y la concordancia entre el registro y el vocabulario del esquema.

## 3. Reglas vigentes

- Una instancia canónica es una unidad de evidencia; sus vistas G/H/T no son observaciones adicionales.
- No se crean relaciones por coaparición.
- Las relaciones con igual pareja de participantes pero tipo/contexto/procedencia diferente conservan IDs separados.
- Las asociaciones culturales/contextuales no se transforman en sinonimia ni causalidad.
- Las relaciones n-arias no se expanden automáticamente en cliques.

## 4. Recuento esperado de las vistas

| Salida | Cantidad esperada |
|---|---:|
| Instancias canónicas | 24 |
| Aristas de grafo | 24 |
| Hiperaristas | 24 |
| Incidencias | 48 |
| Entradas tensoriales por contexto | 25 |
| Relaciones n-arias reales | 0 |

La prueba sintética n-aria valida el comportamiento del generador, no demuestra que el corpus real contenga relaciones n-arias.

## 5. Validación y límites

La ejecución CI debe confirmar la construcción, auditoría A.1 y pruebas automatizadas. Su estado, commit, número de ejecución y artefacto se añadirán únicamente después de consultar el resultado real.

La validación G/H/T es estructural para el piloto; no acredita exhaustividad de las relaciones en los 443 registros. La comparación matemática de familias G/H/T permanece conceptual/formal. No se han estimado parámetros B, ajustado trayectorias C, seleccionado ecuaciones ni realizado validación predictiva.

## 6. Dictamen

La corrección A.1 se refleja en una nueva instancia relacional y el desacuerdo de vocabulario entre esquema y registro queda corregido en esta rama. La aceptación final de esta revisión depende de CI.
