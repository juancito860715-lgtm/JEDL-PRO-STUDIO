# H-SC — Auditoría de cierre de A.1 y reconciliación del expediente

**Versión:** 1.0.0  
**Fecha:** 2026-12-15  
**Estado:** A.1 CERRADA para 443/443 registros; cero excepciones abiertas.

## 1. Dictamen

Se cierra la fase A.1 para los 443 registros del diccionario, aplicando los cuatro criterios definidos por el investigador: significado lingüístico; significado/correspondencia dentro de la charada común; relación funcional, contextual o cultural aportada y delimitada por el investigador; y distinción entre correspondencia charadera y relación lingüística.

La fuente primaria de los significados y correspondencias es la curaduría autoral del investigador. WordNet deja de ser requisito de aceptación o cierre. No se afirma que se hayan realizado consultas individuales nuevas.

Los diez bloques A.1 se conservan como instantáneas documentales fechadas. Cualquier frase histórica que indicara que A.1 seguía abierta queda supersedida por el registro vigente v1.3.0 y esta auditoría; no se reescriben los antecedentes.

## 2. Auditoría de integridad de la fuente y del registro

Corte verificado en GitHub `main` antes de esta actualización:

| Control | Resultado |
|---|---:|
| Entradas declaradas en `source.json` | 443 |
| Entradas leídas | 443 |
| IDs únicos en la fuente | 443 |
| Números representados | 100 |
| Filas del registro integral A.1 | 443 |
| IDs ausentes en el registro | 0 |
| IDs extra en el registro | 0 |
| Diferencias de ID/número/expresión | 0 |
| Bloques A.1 | 10 de 10 |
| Filas previamente cerradas | 438 |
| Entradas anteriormente controladas, ahora reconciliadas | 5 |
| Estado final | 443 cerradas; 0 abiertas |

**Hashes de la base inspeccionada:**
- `source.json`: `88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40`.
- `curation.json`: `f610ea9753eab5b38c69748a2dbbdce339b7741e`.

No se modifican esos dos archivos.

## 3. Reconciliación de las cinco entradas

69-05, 72-05, 77-01 y 94-03 cuentan con las glosas autorales aportadas. Sus contrastes individuales con WordNet ya no son requisitos. 96-01 «desafío» cuenta con glosa autoral y correspondencia popular en la categoría «tragedia», con el fundamento contextual aportado por el investigador.

Las cinco pasan a `RECIBIDA / CERRADA_EN_ALCANCE_A1`. No se arrastra una lista de excepciones abiertas.

## 4. Reglas que permanecen vigentes

- No inferir relaciones por coaparición.
- No confundir sinonimia, proximidad léxica, correspondencia charadera, asociación cultural, contexto y causalidad.
- Preservar modificadores, artículos, plurales, polisemia y expresiones coordinadas.
- No convertir `no adjudicado` en ausencia.
- No modificar la fuente ni la curaduría JSON sin autorización.
- El cierre A.1 no significa enumeración exhaustiva de todas las relaciones posibles entre las 443 entradas.

## 5. Auditoría de los análisis matemáticos y estructurales existentes

### 5.1 Comparación conceptual G/H/T

La comparación conceptual de grafo multicapa, hipergrafo de incidencia y tensor contextual sigue siendo una comparación de familias, no una selección definitiva. Sus principios de identidad relacional, conservación de contexto/procedencia y prevención del doble conteo siguen siendo compatibles con el cierre A.1.

### 5.2 Registro canónico y generador

La inspección del piloto previo encontró una inconsistencia de vocabulario: seis tipos relacionales presentes en el registro canónico no estaban incluidos en el enum del esquema JSON. El validador manual del generador no detectaba ese desacuerdo. La corrección de esquema y la ampliación de pruebas quedan incluidas en esta actualización.

La nueva versión del piloto incorpora una instancia canónica para la clasificación popular de 96-01 «desafío» en la categoría «tragedia». Se conserva como asociación contextual documentada por el investigador, no como sinonimia. Al tener dos contextos explícitos, esta instancia produce dos entradas tensoriales; por ello hay 25 entradas tensoriales y 24 IDs de evidencia únicos.

### 5.3 Límites de lo que se puede declarar validado

Las pruebas G/H/T del piloto verifican integridad estructural y reconstrucción de las instancias incluidas. No prueban que se haya enumerado toda relación posible en los 443 registros. Tampoco equivalen a pruebas empíricas de parámetros B, trayectorias C o capacidad predictiva.

No se selecciona ninguna ecuación ni se estiman parámetros como consecuencia del cierre A.1.

## 6. Evidencia reproducible

**Preflight estático ejecutado sobre la rama:** la conciliación fuente/registro devuelve 443 entradas, 443 IDs únicos, 0 discrepancias, 0 filas abiertas y 10 bloques presentes. La inspección del registro G/H/T devuelve 24 IDs únicos, 45 entidades, 14 contextos, 0 referencias inválidas, 24 aristas, 24 hiperaristas, 48 incidencias, 25 entradas tensoriales y 24 IDs de evidencia tensorial únicos.

Esta comprobación estructural no se presenta como ejecución del programa Python ni como CI. No se recibió un registro de GitHub Actions para el commit de esta rama; el PR #41 sigue abierto y CI permanece sin verificar.

La ejecución de GitHub Actions configurada debe validar:
- integridad de los 443 registros y concordancia exacta entre fuente y registro A.1;
- estados cerrados de todos los registros y reconciliación de las cinco entradas;
- vocabulario relacional del esquema y del registro canónico;
- generación de vistas G/H/T;
- pruebas de reconstrucción, contexto, procedencia, relaciones paralelas, no doble conteo y tratamiento n-ario sintético.

El resultado de CI, commit y SHA de los artefactos se incorporarán al informe final después de consultar la ejecución real. No se declara CI exitoso antes de observarlo.

## 7. Conclusión

**A.1 está cerrada para los 443 registros.** No quedan pendientes de WordNet ni una correspondencia pendiente para «desafío». La extracción exhaustiva de relaciones entre entradas y las investigaciones B–E siguen siendo etapas distintas, no excepciones de A.1.
