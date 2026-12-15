# H-SC — Adenda de cierre del registro integral de adjudicación A.1

**Versión:** 1.2.2  
**Fecha:** 2026-12-15  
**Estado:** A.1 cerrada para 443/443 registros conforme a los cuatro criterios y a la prioridad de la curaduría autoral.  
**Documento base:** `HSC_A1_ADJUDICATION_REGISTER_v1.2.1.md`  
**Reconciliación vigente:** `HSC_A1_EXCEPTION_RECONCILIATION_v0.1.2.md`.

## 1. Autoridad de esta versión

Esta adenda actualiza el estado adjudicativo de la versión 1.2.1. La versión 1.2.1 se conserva sin alteración como antecedente histórico; sus cinco estados de excepción y su recuento 438+5 quedan sustituidos por la decisión formal de esta adenda.

La fuente primaria para los significados de H-SC es la curaduría autoral del investigador. WordNet no es requisito para aceptar o cerrar una entrada de A.1. Las relaciones automáticas atribuidas a WordNet no sustituyen la curaduría autoral y no se incorporan automáticamente como relaciones canónicas.

## 2. Criterios A.1 preservados

1. Significado lingüístico de la expresión.
2. Significado o correspondencia dentro de la charada común.
3. Relación funcional, contextual o cultural establecida por el investigador.
4. Diferencia entre correspondencia charadera y relación lingüística propiamente dicha.

Se preservan expresiones originales, artículos, modificadores, plurales, mayúsculas, formas verbales y sentidos contextuales. No se infieren relaciones por mera coaparición ni se confunden relaciones culturales, lingüísticas, funcionales, contextuales o causales.

## 3. Estado maestro actualizado

| Estado | Cantidad | Tratamiento |
|---|---:|---|
| `RECIBIDA / CERRADA_EN_ALCANCE_A1` | 443 | Incluida en el alcance adjudicado de A.1 |
| Excepciones abiertas por requisito WordNet | 0 | WordNet no es requisito de cierre |
| Excepciones abiertas por falta de glosa autoral | 0 | Las cinco glosas fueron recibidas |
| **Total** | **443** | **443/443 con estado cerrado** |

Los cinco IDs actualizados son 69-05, 72-05, 77-01, 94-03 y 96-01. Sus glosas y distinciones se conservan en el documento autoral de glosas y en la reconciliación v0.1.2. Para 96-01 se registra además la categoría popular «tragedia», con fundamento contextual y sin convertirla en sinonimia lingüística.

## 4. Límite entre cierre A.1 y registro relacional

A.1 caracteriza las entradas dentro de los cuatro criterios definidos. No implica que todas las relaciones posibles entre las 443 entradas estén enumeradas.

El registro canónico de instancias relacionales conserva su propio alcance y evidencia. Su versión piloto v0.1.2 contiene 23 instancias explícitas, 43 entidades y 13 contextos. Es un piloto de relaciones documentadas, no una enumeración exhaustiva de las relaciones del corpus.

Las relaciones de `curation.json` atribuidas a `WordNet-Auto` no se tratan como curaduría autoral primaria. La cobertura de categorías de ese archivo tampoco se interpreta como una enumeración de todas las relaciones adjudicadas en A.1.

## 5. Integridad e inmutabilidad

- Fuente `data/semantic-dictionary/source.json`: SHA conocido `88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40`.
- Curaduría `data/semantic-dictionary/curation.json`: SHA conocido `f610ea9753eab5b38c69748a2dbbdce339b7741e`.
- No se modifican ambos archivos.
- La tabla maestra de 443 entradas de la versión 1.2.1 se mantiene como inventario base; el estado de las cinco filas de excepción se actualiza por esta adenda.
- Toda expansión relacional posterior debe conservar ID, participantes, tipo, contexto, procedencia, aridad y estado epistemológico.

## 6. Dictamen

La fase A.1 queda cerrada para los 443 registros. No quedan cinco excepciones pendientes por WordNet ni por falta de glosa autoral. La modelización puede continuar con los significados adjudicados, respetando que la cobertura exhaustiva de relaciones y la validación empírica de las familias matemáticas son tareas distintas y aún no se declaran completadas.
