# H-SC — Registro integral de adjudicación A.1 v1.2.0

**Fecha:** 2026-12-14  
**Estado:** cierre operativo de A.1 en el alcance de cuatro criterios para 438 registros; 5 excepciones documentales explícitas, controladas y excluidas temporalmente de la modelización. La enumeración exhaustiva de instancias relacionales se gestiona en un registro canónico separado.  
**Propósito:** consolidar el estado de A.1, preservar las 443 filas originales y separar la adjudicación descriptiva de A.1 de la futura enumeración formal de instancias relacionales, sin alterar los archivos fuente.

## 1. Dictamen de alcance

Se adopta una reconciliación metodológica del significado de «A.1 completada». La fase A.1 se considera cerrada operativamente para los **438 registros con curaduría autoral recibida**, aplicando los cuatro criterios fijados por el investigador:

1. significado lingüístico de la expresión;
2. significado o correspondencia que adquiere dentro de la charada común;
3. relación funcional, contextual o cultural establecida por el investigador;
4. distinción entre correspondencia propia de la charada y relación lingüística propiamente dicha.

Este cierre describe el alcance semántico-cultural de cada expresión documentada. **No significa** que toda pareja posible de expresiones haya sido conectada mediante una relación, ni que toda relación imaginable esté confirmada. La enumeración de instancias relacionales explícitas —con identidad, participantes, tipo, contexto, procedencia y aridad— pasa a gestionarse en el registro canónico independiente definido en `HSC_CANONICAL_RELATION_REGISTRY_SPEC_v0.1.0.md`.

Se identifican cinco excepciones concretas que no deben ocultarse ni completarse por inferencia. Para hacer operativa la investigación posterior, se clasifican como `EXCEPCION_DOCUMENTAL_CONTROLADA` y se excluyen temporalmente de la generación de variables y trayectorias hasta completar el dato específico. Esta clasificación no declara que sus expresiones carezcan de significado ni que sus correspondencias sean falsas.

Por tanto, A.1 queda en estado **CERRADA_EN_ALCANCE_A1_CON_5_EXCEPCIONES_CONTROLADAS**. No queda un estado genérico de «443 pendientes»; quedan 438 registros cerrados en el alcance definido y cinco excepciones individualizadas con causa y condición de incorporación.
## 2. Integridad de la fuente y cobertura

- Fuente: `data/semantic-dictionary/source.json`
- Blob SHA de la fuente: `88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40`
- Registros declarados y leídos: **443**
- IDs únicos: **443**
- Números distintos representados: **100**
- IDs duplicados: **0**
- Bloques A.1 localizados: **10 de 10**
- Cobertura documental declarada en la reconciliación previa: **443/443**.

Los diez bloques se identifican por sus rutas y blobs:

- 00–10: `docs/research/HSC_A1_BLOCK_00_10.md` — blob `8617ed23b0e01bcea1ffb44fae1e3d6a2a293e23`.
- 11–20: `docs/research/HSC_A1_BLOCK_11_20.md` — blob `80f99d078eb72547ee0c4e9f44266271e4004fcf`.
- 21–30: `docs/research/HSC_A1_BLOCK_21_30.md` — blob `606b6d9fc5849ab72aa16836864a59a1d11ee704`.
- 31–40: `docs/research/HSC_A1_BLOCK_31_40.md` — blob `58acafa99cdc642f827958ea8c7dc6a1c1311b42`.
- 41–50: `docs/research/HSC_A1_BLOCK_41_50.md` — blob `abcf381b334dbb3f698fc9b34242244ebb79d7e0`.
- 51–60: `docs/research/HSC_A1_BLOCK_51_60.md` — blob `d497fce6d381d7e8f8b273b449a971e0e973c86a`.
- 61–70: `docs/research/HSC_A1_BLOCK_61_70.md` — blob `1bcd45c19509bdc52094ec8571c66648cbc5a5c7`.
- 71–80: `docs/research/HSC_A1_BLOCK_71_80.md` — blob `eba501124ee9358cbb2f9b06945aa54acadb3db0`.
- 81–90: `docs/research/HSC_A1_BLOCK_81_90.md` — blob `564efae0fb6ecd9525e9eee27c7dce0d7b1eb5af`.
- 91–99: `docs/research/HSC_A1_BLOCK_91_99.md` — blob `125c0272940789f9750541a02b362c747063a853`.

## 3. Estados reconciliados

Esta versión sustituye la interpretación ambigua de «adjudicación relacional global abierta» por dos estados operativos que reflejan el alcance real de A.1 y no confunden la descripción de expresiones con la construcción posterior del grafo/hipergrafo/tensor.

**Estado A.1 por registro:**

- `CERRADA_EN_ALCANCE_A1`: el registro forma parte de los 438 registros con curaduría autoral recibida y queda caracterizado según los cuatro criterios de A.1. Esto no confirma relaciones no expresadas ni crea aristas por coaparición.
- `EXCLUIDA_TEMPORALMENTE_POR_DATOS_INSUFICIENTES`: excepción conocida y delimitada que no se utilizará para generar variables, parámetros ni trayectorias hasta completar la información específica.

**Estado de curaduría/procedencia:**

- `RECIBIDA`: curaduría autoral recibida y preservada.
- `EXCEPCION_DOCUMENTAL_CONTROLADA`: no se dispone de la aportación específica requerida o de un contraste léxico verificable; la excepción queda identificada, aislada y con criterio de incorporación.

**Corte reconciliado:**

| Estado | Cantidad | Tratamiento |
|---|---:|---|
| `RECIBIDA / CERRADA_EN_ALCANCE_A1` | 438 | Incluida en el alcance operativo de A.1 |
| `EXCEPCION_DOCUMENTAL_CONTROLADA / EXCLUIDA_TEMPORALMENTE_POR_DATOS_INSUFICIENTES` | 5 | No entra en generación matemática hasta resolver el dato |
| **Total** | **443** | **443/443 con estado explícito** |

**Excepciones controladas:**

| ID | Expresión | Motivo documental | Condición para incorporarla |
|---|---|---|---|
| 69-05 | polvorín | Se solicitó contraste WordNet; no hay resultado verificable en el expediente actual. | Documentar recurso/edición, lema/sentido y resultado verificable; mantener separada la correspondencia de charada. |
| 72-05 | cetro | Se solicitó contraste WordNet. `curation.json` contiene propuestas automáticas, no una verificación documental independiente. | Verificar el synset/glosa y su pertinencia; no importar automáticamente relaciones `WordNet-Auto`. |
| 77-01 | Banderas | Se solicitó contraste WordNet; la clasificación automática/de lote no sustituye la adjudicación documental del sentido. | Registrar el contraste solicitado con evidencia verificable y preservar el plural y el sentido exacto. |
| 94-03 | leontina | Se solicitó contraste WordNet; no hay resultado verificable en el expediente actual. | Documentar el recurso y sentido consultado; no inferir relaciones por categoría. |
| 96-01 | desafío | Falta la explicación específica del investigador para el sentido/correspondencia dentro de la charada común. `curation.json` contiene material automático sobre sentidos lingüísticos, que no sustituye esa explicación. | Incorporar la explicación específica del investigador; el contraste lingüístico se conserva como tarea separada. |

La existencia de registros `WordNet-Auto` o categorías automáticas en `curation.json` no acredita por sí sola que se haya realizado y verificado la consulta solicitada ni que el sentido corresponda a la charada común. En particular, no se elevan automáticamente a evidencia las relaciones automáticas de «cetro» o «desafío».

Los cinco casos no bloquean la formalización del registro canónico ni las pruebas estructurales con los 438 registros cerrados. Sí quedan excluidos de cualquier cálculo que requiera su semántica específica, hasta su incorporación documentada.
## 4. Campos obligatorios de la ficha individual

Cada entrada debe poder documentar:

1. ID, número y expresión exacta, preservados desde la fuente.
2. Procedencia de cada sentido: investigador, bloque previo, fuente externa directa o análisis del equipo.
3. Sentidos diferenciados, incluidos modificadores, artículos, plurales y polisemia.
4. Capa: léxica, conceptual, cultural-simbólica, contextual-asociativa o narrativa.
5. Relación propuesta y tipo: identidad, sinonimia/proximidad, taxonomía, parte-todo, agente-actividad, objeto-función, atributo, oposición, cultural/religiosa, contextual o narrativa.
6. Fundamento específico y límites de alcance.
7. Estado adjudicativo, responsable y fecha de decisión.
8. Cambios/versiones y vínculo con la nota o bloque de respaldo.

No se exige fuente académica externa para una curaduría del investigador. Las fuentes externas solo se incorporan cuando documentan directamente el uso investigado, ofrecen un paralelo pertinente claramente rotulado o son solicitadas. No se introducen explicaciones científicas generales por semejanza temática.

## 5. Reglas de decisión

- No dividir ni normalizar una expresión de forma que se pierdan sus modificadores.
- No convertir coaparición en relación semántica.
- No confundir categoría compartida con relación específica.
- No convertir asociación cultural o narrativa en causalidad.
- Separar sentidos polisémicos cuando el contexto lo requiera.
- No importar automáticamente relaciones de WordNet ni considerar su ausencia como evidencia negativa.
- Preservar las curadurías del investigador con atribución.
- No modificar `source.json` ni `curation.json` sin autorización expresa.
- No formular condiciones iniciales, parámetros, ecuaciones, trayectorias, funciones de correspondencia, puntuaciones o rankings en A.1.

## 6. Inventario maestro de los 443 registros

Cada fila conserva la forma exacta de la fuente. La ruta indica el bloque documental en el que se encuentra el registro. Las dos últimas columnas informan estados diferentes: recepción de curaduría autoral y adjudicación relacional. La segunda no se deduce de la primera.

| ID | Número | Expresión original | Bloque documental | Estado de curaduría/procedencia | Estado A.1 |
|---|---:|---|---|---|
| 01-01 | 01 | caballo | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 01-02 | 01 | sol | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 01-03 | 01 | tintero | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 01-04 | 01 | camello | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 01-05 | 01 | pescado chico | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 02-01 | 02 | mariposa | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 02-02 | 02 | hombre | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 02-03 | 02 | cafetera | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 02-04 | 02 | caracol | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 03-01 | 03 | marinero | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 03-02 | 03 | luna | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 03-03 | 03 | taza | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 03-04 | 03 | ciempiés | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 03-05 | 03 | muerto | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 04-01 | 04 | gato | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 04-02 | 04 | boca | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 04-03 | 04 | soldado | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 04-04 | 04 | llave | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 04-05 | 04 | vela | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 04-06 | 04 | militar | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 05-01 | 05 | monja | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 05-02 | 05 | mar | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 05-03 | 05 | candado | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 05-04 | 05 | periódico | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 05-05 | 05 | fruta | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 05-06 | 05 | lombriz | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 06-01 | 06 | jicotea | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 06-02 | 06 | carta | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 06-03 | 06 | reverbero | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 06-04 | 06 | botella | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 07-01 | 07 | caracol | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 07-02 | 07 | sueño | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 07-03 | 07 | mierda | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 07-04 | 07 | medias | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 07-05 | 07 | caballero | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 08-01 | 08 | muerto | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 08-02 | 08 | león | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 08-03 | 08 | calabaza | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 08-04 | 08 | mesa | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 09-01 | 09 | elefante | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 09-02 | 09 | entierro | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 09-03 | 09 | lira | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 09-04 | 09 | cubo | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 09-05 | 09 | esqueleto | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 09-06 | 09 | buey | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 10-01 | 10 | pescado grande | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 10-02 | 10 | paseo | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 10-03 | 10 | malla | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 10-04 | 10 | cazuela | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 10-05 | 10 | dinero | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 10-06 | 10 | lancha | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 11-01 | 11 | gallo | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 11-02 | 11 | lluvia | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 11-03 | 11 | fósforo | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 11-04 | 11 | taller | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 11-05 | 11 | fábrica | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 12-01 | 12 | mujer mala | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 12-02 | 12 | viaje | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 12-03 | 12 | toallas | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 12-04 | 12 | cometa | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 12-05 | 12 | perro grande | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 13-01 | 13 | pavo real | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 13-02 | 13 | niño | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 13-03 | 13 | anafe | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 13-04 | 13 | chulo | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 14-01 | 14 | gato tigre | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 14-02 | 14 | matrimonio | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 14-03 | 14 | sartén y cementerio | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 15-01 | 15 | perro | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 15-02 | 15 | visita | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 15-03 | 15 | cuchara | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 16-01 | 16 | toro | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 16-02 | 16 | plancha | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 16-03 | 16 | vestido | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 16-04 | 16 | incendio | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 16-05 | 16 | funerales | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 16-06 | 16 | avispa | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 17-01 | 17 | luna | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 17-02 | 17 | mujer buena | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 17-03 | 17 | hule | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 17-04 | 17 | camisón | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 17-05 | 17 | armas | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 17-06 | 17 | opio | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 18-01 | 18 | pescado chiquito | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 18-02 | 18 | la iglesia | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 18-03 | 18 | sirena | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 18-04 | 18 | palma | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 18-05 | 18 | gato amarillo | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 19-01 | 19 | lombriz | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 19-02 | 19 | campesino | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 19-03 | 19 | tropa | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 19-04 | 19 | mesa grande | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 19-05 | 19 | armadura | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 20-01 | 20 | gato fino | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 20-02 | 20 | cañón | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 20-03 | 20 | camiseta | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 20-04 | 20 | tibor | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 20-05 | 20 | libro | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 20-06 | 20 | mujer | HSC_A1_BLOCK_11_20.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 21-01 | 21 | majá | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 21-02 | 21 | reloj de bolsillo | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 21-03 | 21 | cotorra | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 22-01 | 22 | sapo | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 22-02 | 22 | estrella | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 22-03 | 22 | chimenea | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 23-01 | 23 | vapor | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 23-02 | 23 | submarino | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 23-03 | 23 | escalera | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 23-04 | 23 | barco | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 23-05 | 23 | águila | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 24-01 | 24 | paloma | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 24-02 | 24 | música | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 24-03 | 24 | carpintero | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 24-04 | 24 | cocina | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 25-01 | 25 | piedra fina | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 25-02 | 25 | casa | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 25-03 | 25 | sol | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 26-01 | 26 | anguila | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 26-02 | 26 | calle | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 26-03 | 26 | médico | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 27-01 | 27 | avispa | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 27-02 | 27 | campana | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 27-03 | 27 | cuchara grande | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 27-04 | 27 | canario | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 28-01 | 28 | chivo | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 28-02 | 28 | bandera | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 28-03 | 28 | político | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 28-04 | 28 | uvas | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 28-05 | 28 | perro chico | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 29-01 | 29 | ratón | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 29-02 | 29 | nube | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 29-03 | 29 | venado | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 30-01 | 30 | camarón | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 30-02 | 30 | arco iris | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 30-03 | 30 | almanaque | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 30-04 | 30 | buey | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 30-05 | 30 | cangrejo | HSC_A1_BLOCK_21_30.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 31-01 | 31 | venado | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 31-02 | 31 | escuela | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 31-03 | 31 | zapatos | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 32-01 | 32 | cochino | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 32-02 | 32 | enemigo | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 32-03 | 32 | mulo | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 32-04 | 32 | demonio | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 33-01 | 33 | tiñosa | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 33-02 | 33 | baraja | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 33-03 | 33 | santa | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 33-04 | 33 | Jesucristo | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 33-05 | 33 | bofetón | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 34-01 | 34 | mono | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 34-02 | 34 | familia | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 34-03 | 34 | negro | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 34-04 | 34 | capataz | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 35-01 | 35 | araña | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 35-02 | 35 | novia | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 35-03 | 35 | bombillos | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 35-04 | 35 | mosquito | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 36-01 | 36 | cachimba | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 36-02 | 36 | teatro | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 36-03 | 36 | bodega | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 36-04 | 36 | coloso | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 37-01 | 37 | gallina prieta | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 37-02 | 37 | gitana | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 37-03 | 37 | hormiga | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 37-04 | 37 | carretera | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 38-01 | 38 | dinero | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 38-02 | 38 | carro | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 38-03 | 38 | goleta | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 38-04 | 38 | guantes | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 38-05 | 38 | barril | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 38-06 | 38 | macao | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 39-01 | 39 | conejo | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 39-02 | 39 | culebra | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 39-03 | 39 | rayo | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 39-04 | 39 | baile | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 39-05 | 39 | tintorero | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 40-01 | 40 | cura | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 40-02 | 40 | sangre | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 40-03 | 40 | bombero | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 40-04 | 40 | cantina | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 40-05 | 40 | estatua | HSC_A1_BLOCK_31_40.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 41-01 | 41 | lagartija | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 41-02 | 41 | prisión | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 41-03 | 41 | pato chico | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 41-04 | 41 | jubo | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 41-05 | 41 | capuchino | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 42-01 | 42 | pato | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 42-02 | 42 | país lejano | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 42-03 | 42 | carnero | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 42-04 | 42 | abismo | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 43-01 | 43 | alacrán | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 43-02 | 43 | amigo | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 43-03 | 43 | vaca | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 43-04 | 43 | puerta | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 43-05 | 43 | presidiario y jorobado | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 44-01 | 44 | Año del cuero | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 44-02 | 44 | infierno | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 44-03 | 44 | año malo | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 44-04 | 44 | temporal | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 44-05 | 44 | tormenta | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 45-01 | 45 | tiburón | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 45-02 | 45 | presidente | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 45-03 | 45 | traje | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 45-04 | 45 | tranvía | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 45-05 | 45 | estrella | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 46-01 | 46 | guagua | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 46-02 | 46 | humo | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 46-03 | 46 | hambre | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 46-04 | 46 | hurón | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 46-05 | 46 | baile | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 46-06 | 46 | chino | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 47-01 | 47 | El pájaro | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 47-02 | 47 | mala noticia | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 47-03 | 47 | mucha sangre | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 47-04 | 47 | escolta | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 47-05 | 47 | rosa | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 48-01 | 48 | cucaracha | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 48-02 | 48 | abanico | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 48-03 | 48 | barbería | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 48-04 | 48 | cubo | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 49-01 | 49 | borracho | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 49-02 | 49 | riqueza | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 49-03 | 49 | figurín | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 49-04 | 49 | percha | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 49-05 | 49 | tesoro | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 49-06 | 49 | fantasma | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 50-01 | 50 | policía | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 50-02 | 50 | alegría | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 50-03 | 50 | florero | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 50-04 | 50 | alcalde | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 50-05 | 50 | pícaro | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 50-06 | 50 | árbol | HSC_A1_BLOCK_41_50.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 51-01 | 51 | soldado | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 51-02 | 51 | sereno | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 51-03 | 51 | anteojos | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 51-04 | 51 | sed | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 51-05 | 51 | oro | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 51-06 | 51 | presillas | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 52-01 | 52 | bicicleta | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 52-02 | 52 | coche | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 52-03 | 52 | abogado | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 52-04 | 52 | libreta | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 53-01 | 53 | luz eléctrica | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 53-02 | 53 | prenda | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 53-03 | 53 | tragedia | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 53-04 | 53 | diamante | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 53-05 | 53 | beso | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 53-06 | 53 | alguacil | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 54-01 | 54 | Flores | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 54-02 | 54 | gallina blanca | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 54-03 | 54 | sueño | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 54-04 | 54 | timbre | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 54-05 | 54 | cañón | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 55-01 | 55 | cangrejo | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 55-02 | 55 | los Isleños | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 55-03 | 55 | caerse | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 55-04 | 55 | sellos | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 56-01 | 56 | reina | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 56-02 | 56 | merengue | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 56-03 | 56 | piedra | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 57-01 | 57 | cama | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 57-02 | 57 | ángeles | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 57-03 | 57 | telegrama | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 57-04 | 57 | puerta | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 58-01 | 58 | adulterio | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 58-02 | 58 | retrato | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 58-03 | 58 | cuchillo | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 58-04 | 58 | ferretero | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 59-01 | 59 | loco | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 59-02 | 59 | langosta | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 59-03 | 59 | anillo | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 59-04 | 59 | fonógrafo | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 59-05 | 59 | araña grande | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 60-01 | 60 | Sol Oscuro | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 60-02 | 60 | payaso | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 60-03 | 60 | cósmico | HSC_A1_BLOCK_51_60.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 61-01 | 61 | cañonazo | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 61-02 | 61 | revolver | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 61-03 | 61 | boticario | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 62-01 | 62 | matrimonio | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 62-02 | 62 | nieve | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 62-03 | 62 | lámpara | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 62-04 | 62 | visión | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 62-05 | 62 | academia | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 62-06 | 62 | carretilla | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 63-01 | 63 | asesino | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 63-02 | 63 | cuernos | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 63-03 | 63 | espada | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 63-04 | 63 | bandidos | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 64-01 | 64 | muerto grande | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 64-02 | 64 | muerto vivo | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 64-03 | 64 | tiro de rifle | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 64-04 | 64 | maromero | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 64-05 | 64 | relajo | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 65-01 | 65 | cárcel | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 65-02 | 65 | comida | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 65-03 | 65 | bruja | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 65-04 | 65 | ventana | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 65-05 | 65 | trueno | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 66-01 | 66 | divorcio | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 66-02 | 66 | los tarros | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 66-03 | 66 | la máscara | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 66-04 | 66 | el carnaval | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 67-01 | 67 | puñalada | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 67-02 | 67 | autoridad | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 67-03 | 67 | fonda | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 67-04 | 67 | aborto | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 67-05 | 67 | zapato | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 68-01 | 68 | Cementerio Grande | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 68-02 | 68 | globo | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 68-03 | 68 | cuchillo grande | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 68-04 | 68 | templo | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 68-05 | 68 | bolos | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 69-01 | 69 | pozo | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 69-02 | 69 | fiera | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 69-03 | 69 | la loma | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 69-04 | 69 | vagos | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 69-05 | 69 | polvorín | HSC_A1_BLOCK_61_70.md | EXCEPCION_DOCUMENTAL_CONTROLADA | EXCLUIDA_TEMPORALMENTE_POR_DATOS_INSUFICIENTES |
| 70-01 | 70 | teléfono | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 70-02 | 70 | coco | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 70-03 | 70 | tiro | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 70-04 | 70 | barril | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 70-05 | 70 | bala | HSC_A1_BLOCK_61_70.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 71-01 | 71 | Río | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 71-02 | 71 | sombrero | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 71-03 | 71 | perro mediano | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 71-04 | 71 | pantera y fusil | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 72-01 | 72 | ferrocarril | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 72-02 | 72 | buey viejo | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 72-03 | 72 | serrucho | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 72-04 | 72 | collar | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 72-05 | 72 | cetro | HSC_A1_BLOCK_71_80.md | EXCEPCION_DOCUMENTAL_CONTROLADA | EXCLUIDA_TEMPORALMENTE_POR_DATOS_INSUFICIENTES |
| 72-06 | 72 | relámpago | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 73-01 | 73 | parque | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 73-02 | 73 | navaja | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 73-03 | 73 | manzanas | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 73-04 | 73 | maleta | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 73-05 | 73 | ajedrez | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 73-06 | 73 | cigarrillo | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 74-01 | 74 | papalote | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 74-02 | 74 | coronel | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 74-03 | 74 | serpiente | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 74-04 | 74 | cólera | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 74-05 | 74 | tarima | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 75-01 | 75 | cine | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 75-02 | 75 | corbata | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 75-03 | 75 | viento | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 75-04 | 75 | guitarra | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 76-01 | 76 | bailarina | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 76-02 | 76 | el humo en cantidad | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 76-03 | 76 | la caja de hierro | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 76-04 | 76 | violín | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 77-01 | 77 | Banderas | HSC_A1_BLOCK_71_80.md | EXCEPCION_DOCUMENTAL_CONTROLADA | EXCLUIDA_TEMPORALMENTE_POR_DATOS_INSUFICIENTES |
| 77-02 | 77 | guerra | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 77-03 | 77 | colegio | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 77-04 | 77 | billetes de banco | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 77-05 | 77 | ánfora | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 78-01 | 78 | obispo | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 78-02 | 78 | sarcófago | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 78-03 | 78 | rey | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 78-04 | 78 | apetito | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 78-05 | 78 | lunares | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 79-01 | 79 | Coche de tren | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 79-02 | 79 | dulces | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 80-01 | 80 | médico | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 80-02 | 80 | la buena noticia | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 80-03 | 80 | la luna llena | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 80-04 | 80 | paraguas | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 80-05 | 80 | barba | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 80-06 | 80 | trompo | HSC_A1_BLOCK_71_80.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 81-01 | 81 | teatro | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 81-02 | 81 | ingeniero | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 81-03 | 81 | cuerda | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 81-04 | 81 | actriz | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 82-01 | 82 | madre | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 82-02 | 82 | la batea | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 82-03 | 82 | pleito | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 82-04 | 82 | muelle | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 83-01 | 83 | tragedia | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 83-02 | 83 | la procesión | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 83-03 | 83 | el limosnero | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 83-04 | 83 | el bastón | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 83-05 | 83 | la madera | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 84-01 | 84 | ciego | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 84-02 | 84 | sastre | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 84-03 | 84 | bohío | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 84-04 | 84 | banquero | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 84-05 | 84 | cofre | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 84-06 | 84 | la marcha atrás | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 85-01 | 85 | reloj | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 85-02 | 85 | espejo | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 85-03 | 85 | guano | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 86-01 | 86 | convento | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 86-02 | 86 | tijera | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 86-03 | 86 | desnudar | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 86-04 | 86 | manguera | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 87-01 | 87 | baúl | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 87-02 | 87 | fuego | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 87-03 | 87 | plátanos | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 88-01 | 88 | espejuelos | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 88-02 | 88 | gusano | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 88-03 | 88 | vaso | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 88-04 | 88 | hojas | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 89-01 | 89 | lotería | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 89-02 | 89 | agua | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 89-03 | 89 | la monja vieja | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 89-04 | 89 | melón | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 90-01 | 90 | viejo | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 90-02 | 90 | el espejo grande | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 90-03 | 90 | el caramelo | HSC_A1_BLOCK_81_90.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 91-01 | 91 | tranvía | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 91-02 | 91 | pájaro negro | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 91-03 | 91 | bolchevique | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 92-01 | 92 | Globo muy alto | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 92-02 | 92 | suicidio | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 92-03 | 92 | Cuba | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 93-01 | 93 | Revolución | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 93-02 | 93 | sortija | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 93-03 | 93 | general | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 93-04 | 93 | joyas | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 93-05 | 93 | libertad | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 94-01 | 94 | machete | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 94-02 | 94 | mariposa grande | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 94-03 | 94 | leontina | HSC_A1_BLOCK_91_99.md | EXCEPCION_DOCUMENTAL_CONTROLADA | EXCLUIDA_TEMPORALMENTE_POR_DATOS_INSUFICIENTES |
| 95-01 | 95 | guerra | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 95-02 | 95 | alacrán | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 96-01 | 96 | desafío | HSC_A1_BLOCK_91_99.md | EXCEPCION_DOCUMENTAL_CONTROLADA | EXCLUIDA_TEMPORALMENTE_POR_DATOS_INSUFICIENTES |
| 96-02 | 96 | periódico | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 96-03 | 96 | pícaro | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 96-04 | 96 | zapatos nuevos | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 97-01 | 97 | mosquito | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 97-02 | 97 | mono grande | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 97-03 | 97 | sinsonte | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 97-04 | 97 | grillo grande | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 98-01 | 98 | piano | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 98-02 | 98 | entierro grande | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 98-03 | 98 | santo | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 99-01 | 99 | serrucho | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 99-02 | 99 | carbonero | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 99-03 | 99 | lluvia | HSC_A1_BLOCK_91_99.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 00-01 | 00 | automóvil | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 00-02 | 00 | Dios | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |
| 00-03 | 00 | el inodoro | HSC_A1_BLOCK_00_10.md | RECIBIDA | CERRADA_EN_ALCANCE_A1 |

## 7. Condiciones verificables y resultado de cierre operativo

A.1 queda cerrada operativamente bajo el alcance de cuatro criterios para los 438 registros con curaduría recibida, con cinco excepciones controladas. Para conservar esta decisión y evitar una falsa sensación de exhaustividad, se aplican estas condiciones:

1. Las 443 filas conservan ID, número, expresión original y bloque documental.
2. Los 438 registros incluidos en el cierre A.1 tienen estado explícito `CERRADA_EN_ALCANCE_A1`.
3. Las cinco excepciones tienen causa, ID y condición de incorporación explícitos; no se codifican como relaciones ausentes.
4. Las correspondencias de charada se distinguen de sinonimia, taxonomía y otras relaciones lingüísticas.
5. Las expresiones polisémicas, coordinadas y culturalmente situadas conservan sus sentidos diferenciados.
6. Ninguna relación se infiere por coaparición.
7. Una auditoría automática debe verificar 443 IDs, cero pérdidas y cero alteraciones de la fuente antes de aceptar cualquier migración de datos.
8. La enumeración matemática de relaciones se registra en el registro canónico independiente; no se deduce del estado de cierre A.1.

**Resultado v1.2.0:** 438 registros cerrados en el alcance A.1; cinco excepciones documentales controladas y temporalmente excluidas de la modelización; 443/443 filas con estado explícito. La fase matemática puede comenzar con el subconjunto elegible, sin atribuir semántica no documentada a las cinco excepciones. La incorporación posterior de esas cinco requerirá una actualización versionada y verificable.
## 8. Inmutabilidad y reproducibilidad

Este documento es un artefacto de control separado. No modifica la fuente original, la curaduría JSON ni los diez bloques existentes. La futura adjudicación deberá registrarse en nuevas versiones o notas específicas, con cambios revisables y hashes verificables.


## 9. Trazabilidad de la actualización v1.2.0

- Versiones anteriores preservadas: `HSC_A1_ADJUDICATION_REGISTER_v1.0.0.md` y `HSC_A1_ADJUDICATION_REGISTER_v1.1.0.md`.
- Base documental consultada: blob `dc5eb0e3b60711b0eac712f3adad5049325a037c`.
- Decisiones metodológicas aplicadas: `HSC_A1_METHODOLOGICAL_DECISIONS_CURATORIAL_CLOSURE_WORDNET_v1.0.0.md`.
- Curadurías complementarias del investigador y decisión de cierre operativo bajo cuatro criterios, registradas en la conversación del 14 de diciembre de 2026.
- Integridad de filas en esta actualización: 443 IDs; no se alteraron ID, número, expresión original ni bloque documental.
- No se modificaron `data/semantic-dictionary/source.json` ni `data/semantic-dictionary/curation.json`.
- Esta actualización reconcilia el cierre operativo de A.1 en el alcance de cuatro criterios, mantiene cinco excepciones controladas y separa el registro canónico de instancias relacionales. No declara confirmadas relaciones que no estén documentadas.
