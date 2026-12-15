# H-SC — Informe de aplicación del generador G/H/T al piloto

**Versión:** 0.1.0  
**Fecha:** 2026-12-15  
**Repositorio:** `juancito860715-lgtm/JEDL-PRO-STUDIO`, rama `main`  
**Estado:** generador implementado; pruebas del piloto superadas; ampliación integral del registro pendiente.

## 1. Objetivo

Implementar transformaciones reproducibles desde el registro canónico de instancias relacionales hacia tres vistas derivadas: grafo multicapa, hipergrafo de incidencia y tensor relacional contextual. Las vistas no constituyen fuentes de evidencia nuevas: cada fila conserva el ID de la instancia canónica de la que deriva.

## 2. Artefactos implementados

- `scripts/hsc/build_relation_views.py`: valida integridad referencial, construye las tres vistas y permite reconstruir relaciones desde cada proyección.
- `tests/hsc/test_relation_views.py`: diez pruebas automatizadas.
- `.github/workflows/hsc-relation-views.yml`: ejecuta construcción, pruebas y carga el JSON derivado como artefacto.
- `data/semantic-dictionary/relation_instances_v0.1.2.json`: piloto expandido y corregido.

La versión v0.1.1 queda como antecedente de desarrollo supersedido. Durante la revisión se excluyó una agrupación de expresiones que parecía formar una familia léxica, pero no contaba con una adjudicación relacional explícita independiente. La versión v0.1.2 es la base vigente; esta corrección aplica la regla de no inferir relaciones a partir de descripciones o coapariciones.

## 3. Cobertura del piloto v0.1.2

- 23 instancias relacionales canónicas.
- 43 entidades.
- 13 contextos.
- 23 relaciones binarias en el registro real.
- 0 relaciones n-arias reales en el piloto actual.

Siete relaciones documentadas en bloques A.1 se añadieron a las 16 del piloto inicial:

| ID | Relación documentada | Tipo conservado |
|---|---|---|
| HSC-R-0017 | 12-01 «mujer mala» ↔ 17-02 «mujer buena» | Oposición cultural/popular interna al repertorio; no valoración objetiva de personas |
| HSC-R-0018 | 41-04 «jubo» ↔ 21-01 «majá» | Semejanza zoológica; no identidad ni sinonimia |
| HSC-R-0019 | 41-03 «pato chico» ↔ 42-01 «pato» | Núcleo léxico compartido con modificador preservado |
| HSC-R-0020 | 66-01 «divorcio» ↔ 62-01 «matrimonio» | Relación institucional/contraria por disolución; no sinonimia |
| HSC-R-0021 | 65-05 «trueno» ↔ 72-06 «relámpago» | Asociación contextual de fenómenos distintos; no causalidad |
| HSC-R-0022 | 85-02 «espejo» ↔ 90-02 «el espejo grande» | Núcleo nominal compartido con modificador |
| HSC-R-0023 | 88-01 «espejuelos» ↔ 51-03 «anteojos» | Proximidad léxica/regional; no equivalencia total |

Las procedencias apuntan a las líneas correspondientes de los bloques A.1. Estas siete instancias no se presentan como enumeración exhaustiva de las relaciones documentadas en los 438 registros elegibles.

## 4. Reglas de proyección

### Grafo

- Una instancia binaria genera una arista.
- Se preservan tipo, participantes y roles, contexto, procedencia, direccionalidad, estado epistémico y el ID canónico.
- Las relaciones n-arias no se convierten automáticamente en cliques.
- La reconstrucción desde el grafo cubre las instancias binarias proyectadas; no pretende recuperar relaciones n-arias que no se proyectaron.

### Hipergrafo

- Una instancia canónica genera una hiperarista, con todos sus participantes y roles.
- La matriz/lista de incidencia conserva cada pertenencia a la relación.
- No se sustituye una relación grupal por pares independientes.

### Tensor

- Las coordenadas conservan los ejes de participantes, tipo relacional y contexto.
- Cada coordenada mantiene el ID de la instancia canónica.
- Si una relación tuviera varios contextos, las rebanadas contextuales seguirían compartiendo el mismo ID y no se contarían como observaciones independientes.
- Para aridad mayor que dos, se preservan participantes y roles; no se inventa una coordenada binaria.

## 5. Pruebas y resultado CI

**GitHub Actions:** run [49466420687](https://github.com/juancito860715-lgtm/JEDL-PRO-STUDIO/actions/runs/49466420687)  
**Commit de ejecución:** `8eb5c984999512e9137e721d941f286fc0a64164`  
**Resultado:** `success`  
**Entorno:** Python 3.11  
**Pruebas:** 10 ejecutadas; 10 superadas.

Pruebas cubiertas:

1. unicidad de IDs del piloto;
2. integridad de entidades y contextos;
3. reconstrucción exacta desde hipergrafo;
4. reconstrucción de las relaciones binarias desde grafo;
5. reconstrucción exacta desde tensor;
6. conservación de contexto y procedencia;
7. ausencia de doble conteo entre familias de proyección;
8. conservación de relaciones paralelas;
9. separación de contextos distintos;
10. prueba sintética n-aria: una relación ternaria permanece como una sola hiperarista, con tres incidencias, y no se expande a un triángulo de aristas.

**Contabilidad del piloto real generada por CI:**

| Salida | Filas |
|---|---:|
| Instancias canónicas | 23 |
| Aristas de grafo | 23 |
| Hiperaristas | 23 |
| Incidencias | 46 |
| Coordenadas tensoriales | 23 |
| Relaciones n-arias reales | 0 |

El conteo probatorio es 23 IDs canónicos únicos, no 23 × 3. La prueba sintética n-aria valida la regla estructural, pero no demuestra que el corpus real ya contenga relaciones n-arias adjudicadas.

**Artefacto CI:** `hsc-relation-views-pilot`, ID `16843389585`, SHA-256 `5bf8ff1283061c99e426313b155896eb323b85e3633b59de85870687a401efc1`.

## 6. Expansión de los 438 registros elegibles

La elegibilidad de 438 entradas en A.1 no significa que existan 438 relaciones ni autoriza a crear una relación por cada entrada. El registro canónico debe contener únicamente instancias expresamente documentadas, con participantes, tipo, contexto, procedencia y aridad.

La v0.1.2 es una ampliación controlada, no el cierre de la expansión. Los bloques A.1 contienen también estados «no adjudicado», relaciones condicionales y advertencias explícitas contra la inferencia por coaparición. Estas no se elevan a relaciones primarias por conveniencia computacional.

Antes de declarar completa la expansión se requiere una extracción sistemática bloque por bloque, con conciliación de cada instancia candidata contra su frase documental y su estado adjudicativo. Las relaciones condicionales y no adjudicadas deben mantenerse separadas de las elegibles para modelización.

## 7. Cinco excepciones A.1

Las cinco excepciones siguen controladas y excluidas. La auditoría específica se encuentra en `HSC_A1_EXCEPTION_RECONCILIATION_v0.1.0.md`.

Corrección importante: el bloque A.1 91–99 ya contiene una glosa léxica para 96-01 «desafío» («reto, enfrentamiento verbal o situación que exige respuesta; sentidos contextuales»). Por tanto, la afirmación del registro v1.2.1 de que no existía explicación específica del sentido es demasiado amplia. Lo que continúa faltando es la correspondencia concreta dentro de la charada común. No se cierra esa excepción hasta documentarla.

Los contrastes WordNet individuales pendientes no se declaran realizados por la mera existencia de registros automáticos en `curation.json`. El recurso Spanish WordNet MCR 3.0 está vinculado a Princeton WordNet 3.0 y se ofrece bajo CC BY 3.0; esa descripción del recurso no equivale a una consulta verificada de cada lema/sentido. Referencia institucional: https://nlp.lsi.upc.edu/esWN/licenseWN.php.

## 8. Estado de las etapas B y C

No se han estimado parámetros B ni ajustado trayectorias C con el corpus. Esta implementación prepara las representaciones de datos para esa comparación; no selecciona una ecuación, no decide pesos y no constituye validación predictiva.

Se conserva la agenda abierta:
- estudiar cómo convertir relaciones semánticas en condiciones iniciales;
- determinar si rasgos lingüísticos deben intervenir en parámetros;
- comparar familias de trayectorias y operadores;
- comparar dinámicas con estructuras semánticas;
- evaluar y ordenar candidatos con validación independiente, evitando circularidad.

## 9. Dictamen

**Completado:** generador de vistas G/H/T, pruebas de reconstrucción y conservación de identidad/contexto/procedencia, prueba de no doble conteo y prueba sintética n-aria. CI exitoso.

**Parcial:** expansión del registro canónico: 23 relaciones, incluidas siete nuevas relaciones con respaldo explícito de bloques A.1.

**Pendiente:** completar la extracción relacional sistemática de los 438 registros elegibles; resolver documentalmente las cinco excepciones; iniciar comparación empírica de familias B y C sin selección anticipada de ecuación.

No se modificaron `source.json` ni `curation.json`.
