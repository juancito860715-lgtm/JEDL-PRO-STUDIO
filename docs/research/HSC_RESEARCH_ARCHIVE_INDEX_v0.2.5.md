# H-SC — Índice de archivo, continuidad y próximos trabajos

**Versión:** 0.2.5  
**Fecha:** 2026-12-15  
**Estado:** A.1 cerrada para 443/443 entradas; cinco antiguas excepciones reconciliadas con curaduría autoral. Reevaluación formal de familias matemáticas archivada; ajuste empírico temporal pendiente por discrepancia entre fuentes históricas disponibles.  
**Repositorio:** `juancito860715-lgtm/JEDL-PRO-STUDIO`, rama `main`.

## 1. Directivas metodológicas vigentes

1. No seleccionar anticipadamente una ecuación.
2. Comparar familias completas de modelos y sus supuestos, propiedades, ventajas, limitaciones y compatibilidad antes de seleccionar.
3. La curaduría autoral del investigador es la fuente primaria de significados para A.1; WordNet no es requisito de cierre.
4. No confundir relaciones semánticas, lingüísticas, culturales, contextuales, narrativas ni causales.
5. No inferir relaciones por mera coaparición.
6. No convertir desconocido/no adjudicado en ausencia.
7. No contar dos veces una misma instancia relacional al generar variables o parámetros.
8. Preservar identidad, contexto y procedencia de cada relación.
9. Las coincidencias históricas no constituyen validación independiente.
10. Toda decisión importante, prueba y modificación se versiona y verifica.
11. No modificar `source.json` ni `curation.json` sin autorización explícita.

## 2. Estado A.1

| Documento | Contenido | Estado |
|---|---|---|
| `HSC_A1_ADJUDICATION_REGISTER_v1.2.1.md` | Registro histórico base de 443 entradas | Conservado como antecedente; los cinco estados anteriores quedan sustituidos por la adenda |
| `HSC_A1_ADJUDICATION_REGISTER_v1.2.2.md` | Adenda de cierre A.1 | Vigente: 443/443 cerradas |
| `HSC_A1_EXCEPTION_AUTHOR_GLOSSES_v0.1.0.md` | Glosas autorales de las cinco antiguas excepciones | Conservado como fuente de las definiciones |
| `HSC_A1_EXCEPTION_RECONCILIATION_v0.1.2.md` | Reconciliación final de las cinco entradas | Vigente: cinco entradas cerradas; WordNet no es requisito |

**Dictamen:** A.1 está cerrada para los 443 registros bajo los cuatro criterios acordados. La adjudicación de 96-01 «desafío» incluye su categoría popular «tragedia» como relación contextual/cultural, no como sinonimia lingüística. El cierre A.1 no equivale a enumerar todas las relaciones posibles entre las entradas.

## 3. Datos fuente e integridad

| Archivo | Estado conocido |
|---|---|
| `data/semantic-dictionary/source.json` | 443 registros; SHA `88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40` |
| `data/semantic-dictionary/curation.json` | 534 registros de categoría, 1.439 relaciones y 176 grupos de sinónimos; SHA `f610ea9753eab5b38c69748a2dbbdce339b7741e` |
| `curation.json` relaciones | 1.439 relaciones atribuidas a `WordNet-Auto`; no se elevan a curaduría autoral primaria ni se importan automáticamente al registro canónico |
| Registro canónico `relation_instances_v0.1.2.json` | 23 instancias explícitas, 43 entidades, 13 contextos; SHA `5227723b5869d4bcb34fc44cdf0d68e2273b4d78` |

El piloto canónico no enumera todas las relaciones de los 443 registros. El registro debe ampliarse desde afirmaciones explícitas de los bloques A.1, sin inferir relaciones por coaparición.

## 4. Representaciones G/H/T

| Documento/artefacto | Contenido | Estado |
|---|---|---|
| `HSC_CANONICAL_RELATION_REGISTRY_SPEC_v0.1.0.md` | Identidad, participantes, tipo, contexto, procedencia, aridad y estado | Especificación inicial |
| `schemas/hsc_relation_instance_registry.schema.json` | Esquema del registro | Creado |
| `data/semantic-dictionary/relation_instances_v0.1.2.json` | Piloto de 23 instancias | Piloto |
| `scripts/hsc/build_relation_views.py` | Generador determinista de vistas | Implementado |
| `tests/hsc/test_relation_views.py` | Diez pruebas de integridad y reconstrucción | CI exitoso |
| `HSC_GHT_PILOT_APPLICATION_REPORT_v0.1.0.md` | Resultados del piloto | 23 aristas, 23 hiperaristas, 46 incidencias y 23 coordenadas tensoriales |

Las tres vistas de una misma instancia son representaciones de una sola unidad de evidencia. El piloto real contiene únicamente relaciones binarias; la prueba n-aria fue sintética.

## 5. Familias matemáticas reevaluadas

| Documento | Contenido | Estado |
|---|---|---|
| `HSC_MATHEMATICAL_REPRESENTATIONS_COMPARISON_v0.1.0.md` | Grafo multicapa, hipergrafo, tensor y arquitectura común | Comparación formal inicial |
| `HSC_MODEL_FAMILY_REEVALUATION_v0.1.0.md` | Familias de condiciones iniciales I–III, parámetros B0–B5, trayectorias C1–C5/Lorenz y función de comparación | Reevaluación formal archivada; sin ecuación seleccionada ni parámetros estimados |

La reevaluación concluye que:
- B0 es la referencia sin rasgos relacionales.
- B1–B3 son familias de características derivadas de grafo, hipergrafo y tensor.
- B4 requiere control de redundancia y doble conteo.
- B5 conserva mejor la trazabilidad, pero depende de ampliar el registro canónico.
- C1–C3 tienen propiedades disipativas bajo condiciones explícitas.
- C4 exige análisis de estabilidad y evidencia relacional de orden superior.
- C5/Lorenz sigue siendo una hipótesis; su complejidad o posible caos no demuestra pertinencia semántica.
- Las características lingüísticas permanecen como bloque experimental independiente.

## 6. Estado del histórico y límites de la ejecución empírica

Se recuperó en Library `historico.json`, con 4.018 valores ordenados y SHA-256 `55d941a8ec921abe916362684ef90cce0e6e5183a6c96a68019f73f10cf14a6c`. Este archivo no contiene claves de año/mes.

El archivo estructural `archivo_investigacion_estructural_00_99_v1_3.json` declara un histórico temporal de 5.228 apariciones y SHA `2a6ece70aec8a9ecc7ebf3476e5af68a5f1b51596fe964b350a2c9ffeabff60f`. El archivo original correspondiente a ese SHA no fue localizado entre los archivos recuperados en esta ejecución.

Los dos históricos no son intercambiables. Por tanto, el expediente no declara ajuste temporal, validación fuera de muestra ni resultados empíricos de las familias dinámicas. No se interpolan valores ni se inventan fechas.

## 7. Próximos trabajos

1. Recuperar o volver a identificar formalmente el histórico temporal exacto y su hash.
2. Ampliar el registro canónico de relaciones a partir de afirmaciones explícitas de los diez bloques A.1.
3. Ejecutar validaciones estructurales G/H/T sobre el corpus ampliado.
4. Comparar B0–B5 mediante ablación, colinealidad, identificabilidad y sensibilidad.
5. Comparar C1–C5 bajo condiciones iniciales y parámetros definidos antes de evaluar.
6. Separar pruebas analíticas, sintéticas, estructurales y temporales.
7. Mantener sin seleccionar una ecuación definitiva hasta completar las comparaciones.

## 8. Trazabilidad de esta actualización

- Reconciliación A.1 v0.1.2: commit `471e72509e7e92236617e2d3e6acef3871b110f5`.
- Adenda de registro A.1 v1.2.2: commit `3d00e370f1cec1b30a7441f4fa9f2e8b2ccc9c0b`.
- Reevaluación matemática v0.1.0: commit `3c0646a057b6363183fec0463e99f2a030ed6663`.
- Índices anteriores v0.2.0–v0.2.4 conservados.
- No se modificaron `source.json` ni `curation.json`.
