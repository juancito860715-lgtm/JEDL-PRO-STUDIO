# H-SC — Registro integral de adjudicación A.1 v1.0.0

**Fecha:** 2026-12-14  
**Estado:** registro creado y reconciliado; adjudicación semántica global **ABIERTA**.  
**Propósito:** controlar de forma trazable los 443 registros originales sin alterar los archivos fuente ni anticipar las fases matemáticas.

## 1. Dictamen de alcance

La reconciliación documental previa demostró que los 443 registros de la fuente están localizados en los diez bloques A.1. Eso acredita cobertura documental, no que cada acepción, sentido cultural o relación esté adjudicado. Los bloques existentes contienen descripciones de trabajo y algunas curadurías expresas; no todas las descripciones tienen procedencia de investigador identificada ni constituyen por sí mismas una decisión académica ratificada.

Por rigor, este registro **no declara cerrado A.1**. Marca cada registro como pendiente de adjudicación individual hasta que se revise su procedencia, sentidos, relaciones y estado. Es preferible dejar una incertidumbre explícita a convertir una descripción genérica o una inferencia previa en un hecho confirmado.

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

## 3. Estados controlados

El campo de estado del inventario usa inicialmente `PENDIENTE` para todos los registros. No significa que la expresión sea dudosa, falsa ni que carezca de sentido; significa que falta completar y registrar una decisión adjudicativa individual, con procedencia explícita.

Estados que podrán asignarse tras revisión:

- **CURADURÍA_PRESERVADA:** sentido o asociación aportado por el investigador; se conserva atribuido, sin exigir bibliografía externa para mantenerlo.
- **ADJUDICADO_DESCRIPTIVO:** sentido o distinción aceptado en el expediente por una razón documentada y delimitada.
- **RELACIÓN_CONFIRMADA:** relación concreta cuyo tipo y fundamento están establecidos; no se infiere por coaparición.
- **RELACIÓN_CONDICIONAL:** relación plausible, pero dependiente de contexto o alcance aún no resuelto.
- **NO_ADJUDICADO:** no se ha tomado una decisión analítica; no significa ausencia de relación.
- **EXCLUIDO_DEL_ANÁLISIS_DESCRIPTIVO:** solo para contenidos que no deban desarrollarse; se preserva la cadena fuente y se explica el límite sin detalles.

Estos estados no son intercambiables. En particular, conservar una curaduría no equivale a confirmar todas las relaciones que alguien pudiera inferir de ella.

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

Cada fila conserva la forma exacta de la fuente. La ruta indica el bloque documental en el que se encuentra el registro. El estado inicial `PENDIENTE` evita atribuirle una adjudicación que este inventario, por sí solo, no ha demostrado.

| ID | Número | Expresión original | Bloque documental | Estado A.1 |
|---|---:|---|---|---|
| 01-01 | 01 | caballo | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 01-02 | 01 | sol | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 01-03 | 01 | tintero | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 01-04 | 01 | camello | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 01-05 | 01 | pescado chico | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 02-01 | 02 | mariposa | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 02-02 | 02 | hombre | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 02-03 | 02 | cafetera | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 02-04 | 02 | caracol | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 03-01 | 03 | marinero | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 03-02 | 03 | luna | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 03-03 | 03 | taza | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 03-04 | 03 | ciempiés | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 03-05 | 03 | muerto | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 04-01 | 04 | gato | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 04-02 | 04 | boca | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 04-03 | 04 | soldado | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 04-04 | 04 | llave | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 04-05 | 04 | vela | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 04-06 | 04 | militar | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 05-01 | 05 | monja | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 05-02 | 05 | mar | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 05-03 | 05 | candado | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 05-04 | 05 | periódico | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 05-05 | 05 | fruta | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 05-06 | 05 | lombriz | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 06-01 | 06 | jicotea | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 06-02 | 06 | carta | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 06-03 | 06 | reverbero | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 06-04 | 06 | botella | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 07-01 | 07 | caracol | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 07-02 | 07 | sueño | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 07-03 | 07 | mierda | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 07-04 | 07 | medias | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 07-05 | 07 | caballero | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 08-01 | 08 | muerto | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 08-02 | 08 | león | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 08-03 | 08 | calabaza | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 08-04 | 08 | mesa | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 09-01 | 09 | elefante | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 09-02 | 09 | entierro | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 09-03 | 09 | lira | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 09-04 | 09 | cubo | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 09-05 | 09 | esqueleto | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 09-06 | 09 | buey | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 10-01 | 10 | pescado grande | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 10-02 | 10 | paseo | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 10-03 | 10 | malla | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 10-04 | 10 | cazuela | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 10-05 | 10 | dinero | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 10-06 | 10 | lancha | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 11-01 | 11 | gallo | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 11-02 | 11 | lluvia | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 11-03 | 11 | fósforo | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 11-04 | 11 | taller | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 11-05 | 11 | fábrica | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 12-01 | 12 | mujer mala | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 12-02 | 12 | viaje | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 12-03 | 12 | toallas | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 12-04 | 12 | cometa | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 12-05 | 12 | perro grande | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 13-01 | 13 | pavo real | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 13-02 | 13 | niño | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 13-03 | 13 | anafe | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 13-04 | 13 | chulo | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 14-01 | 14 | gato tigre | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 14-02 | 14 | matrimonio | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 14-03 | 14 | sartén y cementerio | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 15-01 | 15 | perro | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 15-02 | 15 | visita | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 15-03 | 15 | cuchara | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 16-01 | 16 | toro | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 16-02 | 16 | plancha | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 16-03 | 16 | vestido | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 16-04 | 16 | incendio | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 16-05 | 16 | funerales | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 16-06 | 16 | avispa | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 17-01 | 17 | luna | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 17-02 | 17 | mujer buena | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 17-03 | 17 | hule | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 17-04 | 17 | camisón | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 17-05 | 17 | armas | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 17-06 | 17 | opio | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 18-01 | 18 | pescado chiquito | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 18-02 | 18 | la iglesia | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 18-03 | 18 | sirena | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 18-04 | 18 | palma | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 18-05 | 18 | gato amarillo | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 19-01 | 19 | lombriz | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 19-02 | 19 | campesino | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 19-03 | 19 | tropa | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 19-04 | 19 | mesa grande | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 19-05 | 19 | armadura | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 20-01 | 20 | gato fino | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 20-02 | 20 | cañón | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 20-03 | 20 | camiseta | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 20-04 | 20 | tibor | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 20-05 | 20 | libro | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 20-06 | 20 | mujer | HSC_A1_BLOCK_11_20.md | PENDIENTE |
| 21-01 | 21 | majá | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 21-02 | 21 | reloj de bolsillo | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 21-03 | 21 | cotorra | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 22-01 | 22 | sapo | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 22-02 | 22 | estrella | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 22-03 | 22 | chimenea | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 23-01 | 23 | vapor | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 23-02 | 23 | submarino | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 23-03 | 23 | escalera | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 23-04 | 23 | barco | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 23-05 | 23 | águila | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 24-01 | 24 | paloma | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 24-02 | 24 | música | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 24-03 | 24 | carpintero | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 24-04 | 24 | cocina | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 25-01 | 25 | piedra fina | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 25-02 | 25 | casa | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 25-03 | 25 | sol | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 26-01 | 26 | anguila | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 26-02 | 26 | calle | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 26-03 | 26 | médico | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 27-01 | 27 | avispa | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 27-02 | 27 | campana | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 27-03 | 27 | cuchara grande | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 27-04 | 27 | canario | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 28-01 | 28 | chivo | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 28-02 | 28 | bandera | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 28-03 | 28 | político | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 28-04 | 28 | uvas | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 28-05 | 28 | perro chico | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 29-01 | 29 | ratón | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 29-02 | 29 | nube | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 29-03 | 29 | venado | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 30-01 | 30 | camarón | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 30-02 | 30 | arco iris | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 30-03 | 30 | almanaque | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 30-04 | 30 | buey | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 30-05 | 30 | cangrejo | HSC_A1_BLOCK_21_30.md | PENDIENTE |
| 31-01 | 31 | venado | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 31-02 | 31 | escuela | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 31-03 | 31 | zapatos | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 32-01 | 32 | cochino | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 32-02 | 32 | enemigo | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 32-03 | 32 | mulo | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 32-04 | 32 | demonio | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 33-01 | 33 | tiñosa | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 33-02 | 33 | baraja | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 33-03 | 33 | santa | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 33-04 | 33 | Jesucristo | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 33-05 | 33 | bofetón | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 34-01 | 34 | mono | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 34-02 | 34 | familia | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 34-03 | 34 | negro | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 34-04 | 34 | capataz | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 35-01 | 35 | araña | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 35-02 | 35 | novia | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 35-03 | 35 | bombillos | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 35-04 | 35 | mosquito | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 36-01 | 36 | cachimba | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 36-02 | 36 | teatro | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 36-03 | 36 | bodega | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 36-04 | 36 | coloso | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 37-01 | 37 | gallina prieta | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 37-02 | 37 | gitana | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 37-03 | 37 | hormiga | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 37-04 | 37 | carretera | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 38-01 | 38 | dinero | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 38-02 | 38 | carro | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 38-03 | 38 | goleta | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 38-04 | 38 | guantes | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 38-05 | 38 | barril | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 38-06 | 38 | macao | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 39-01 | 39 | conejo | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 39-02 | 39 | culebra | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 39-03 | 39 | rayo | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 39-04 | 39 | baile | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 39-05 | 39 | tintorero | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 40-01 | 40 | cura | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 40-02 | 40 | sangre | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 40-03 | 40 | bombero | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 40-04 | 40 | cantina | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 40-05 | 40 | estatua | HSC_A1_BLOCK_31_40.md | PENDIENTE |
| 41-01 | 41 | lagartija | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 41-02 | 41 | prisión | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 41-03 | 41 | pato chico | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 41-04 | 41 | jubo | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 41-05 | 41 | capuchino | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 42-01 | 42 | pato | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 42-02 | 42 | país lejano | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 42-03 | 42 | carnero | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 42-04 | 42 | abismo | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 43-01 | 43 | alacrán | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 43-02 | 43 | amigo | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 43-03 | 43 | vaca | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 43-04 | 43 | puerta | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 43-05 | 43 | presidiario y jorobado | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 44-01 | 44 | Año del cuero | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 44-02 | 44 | infierno | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 44-03 | 44 | año malo | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 44-04 | 44 | temporal | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 44-05 | 44 | tormenta | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 45-01 | 45 | tiburón | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 45-02 | 45 | presidente | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 45-03 | 45 | traje | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 45-04 | 45 | tranvía | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 45-05 | 45 | estrella | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 46-01 | 46 | guagua | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 46-02 | 46 | humo | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 46-03 | 46 | hambre | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 46-04 | 46 | hurón | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 46-05 | 46 | baile | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 46-06 | 46 | chino | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 47-01 | 47 | El pájaro | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 47-02 | 47 | mala noticia | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 47-03 | 47 | mucha sangre | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 47-04 | 47 | escolta | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 47-05 | 47 | rosa | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 48-01 | 48 | cucaracha | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 48-02 | 48 | abanico | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 48-03 | 48 | barbería | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 48-04 | 48 | cubo | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 49-01 | 49 | borracho | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 49-02 | 49 | riqueza | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 49-03 | 49 | figurín | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 49-04 | 49 | percha | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 49-05 | 49 | tesoro | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 49-06 | 49 | fantasma | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 50-01 | 50 | policía | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 50-02 | 50 | alegría | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 50-03 | 50 | florero | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 50-04 | 50 | alcalde | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 50-05 | 50 | pícaro | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 50-06 | 50 | árbol | HSC_A1_BLOCK_41_50.md | PENDIENTE |
| 51-01 | 51 | soldado | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 51-02 | 51 | sereno | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 51-03 | 51 | anteojos | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 51-04 | 51 | sed | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 51-05 | 51 | oro | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 51-06 | 51 | presillas | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 52-01 | 52 | bicicleta | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 52-02 | 52 | coche | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 52-03 | 52 | abogado | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 52-04 | 52 | libreta | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 53-01 | 53 | luz eléctrica | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 53-02 | 53 | prenda | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 53-03 | 53 | tragedia | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 53-04 | 53 | diamante | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 53-05 | 53 | beso | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 53-06 | 53 | alguacil | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 54-01 | 54 | Flores | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 54-02 | 54 | gallina blanca | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 54-03 | 54 | sueño | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 54-04 | 54 | timbre | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 54-05 | 54 | cañón | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 55-01 | 55 | cangrejo | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 55-02 | 55 | los Isleños | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 55-03 | 55 | caerse | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 55-04 | 55 | sellos | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 56-01 | 56 | reina | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 56-02 | 56 | merengue | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 56-03 | 56 | piedra | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 57-01 | 57 | cama | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 57-02 | 57 | ángeles | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 57-03 | 57 | telegrama | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 57-04 | 57 | puerta | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 58-01 | 58 | adulterio | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 58-02 | 58 | retrato | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 58-03 | 58 | cuchillo | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 58-04 | 58 | ferretero | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 59-01 | 59 | loco | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 59-02 | 59 | langosta | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 59-03 | 59 | anillo | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 59-04 | 59 | fonógrafo | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 59-05 | 59 | araña grande | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 60-01 | 60 | Sol Oscuro | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 60-02 | 60 | payaso | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 60-03 | 60 | cósmico | HSC_A1_BLOCK_51_60.md | PENDIENTE |
| 61-01 | 61 | cañonazo | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 61-02 | 61 | revolver | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 61-03 | 61 | boticario | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 62-01 | 62 | matrimonio | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 62-02 | 62 | nieve | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 62-03 | 62 | lámpara | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 62-04 | 62 | visión | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 62-05 | 62 | academia | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 62-06 | 62 | carretilla | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 63-01 | 63 | asesino | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 63-02 | 63 | cuernos | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 63-03 | 63 | espada | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 63-04 | 63 | bandidos | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 64-01 | 64 | muerto grande | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 64-02 | 64 | muerto vivo | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 64-03 | 64 | tiro de rifle | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 64-04 | 64 | maromero | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 64-05 | 64 | relajo | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 65-01 | 65 | cárcel | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 65-02 | 65 | comida | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 65-03 | 65 | bruja | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 65-04 | 65 | ventana | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 65-05 | 65 | trueno | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 66-01 | 66 | divorcio | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 66-02 | 66 | los tarros | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 66-03 | 66 | la máscara | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 66-04 | 66 | el carnaval | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 67-01 | 67 | puñalada | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 67-02 | 67 | autoridad | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 67-03 | 67 | fonda | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 67-04 | 67 | aborto | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 67-05 | 67 | zapato | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 68-01 | 68 | Cementerio Grande | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 68-02 | 68 | globo | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 68-03 | 68 | cuchillo grande | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 68-04 | 68 | templo | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 68-05 | 68 | bolos | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 69-01 | 69 | pozo | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 69-02 | 69 | fiera | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 69-03 | 69 | la loma | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 69-04 | 69 | vagos | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 69-05 | 69 | polvorín | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 70-01 | 70 | teléfono | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 70-02 | 70 | coco | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 70-03 | 70 | tiro | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 70-04 | 70 | barril | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 70-05 | 70 | bala | HSC_A1_BLOCK_61_70.md | PENDIENTE |
| 71-01 | 71 | Río | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 71-02 | 71 | sombrero | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 71-03 | 71 | perro mediano | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 71-04 | 71 | pantera y fusil | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 72-01 | 72 | ferrocarril | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 72-02 | 72 | buey viejo | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 72-03 | 72 | serrucho | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 72-04 | 72 | collar | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 72-05 | 72 | cetro | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 72-06 | 72 | relámpago | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 73-01 | 73 | parque | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 73-02 | 73 | navaja | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 73-03 | 73 | manzanas | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 73-04 | 73 | maleta | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 73-05 | 73 | ajedrez | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 73-06 | 73 | cigarrillo | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 74-01 | 74 | papalote | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 74-02 | 74 | coronel | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 74-03 | 74 | serpiente | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 74-04 | 74 | cólera | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 74-05 | 74 | tarima | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 75-01 | 75 | cine | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 75-02 | 75 | corbata | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 75-03 | 75 | viento | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 75-04 | 75 | guitarra | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 76-01 | 76 | bailarina | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 76-02 | 76 | el humo en cantidad | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 76-03 | 76 | la caja de hierro | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 76-04 | 76 | violín | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 77-01 | 77 | Banderas | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 77-02 | 77 | guerra | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 77-03 | 77 | colegio | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 77-04 | 77 | billetes de banco | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 77-05 | 77 | ánfora | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 78-01 | 78 | obispo | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 78-02 | 78 | sarcófago | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 78-03 | 78 | rey | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 78-04 | 78 | apetito | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 78-05 | 78 | lunares | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 79-01 | 79 | Coche de tren | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 79-02 | 79 | dulces | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 80-01 | 80 | médico | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 80-02 | 80 | la buena noticia | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 80-03 | 80 | la luna llena | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 80-04 | 80 | paraguas | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 80-05 | 80 | barba | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 80-06 | 80 | trompo | HSC_A1_BLOCK_71_80.md | PENDIENTE |
| 81-01 | 81 | teatro | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 81-02 | 81 | ingeniero | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 81-03 | 81 | cuerda | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 81-04 | 81 | actriz | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 82-01 | 82 | madre | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 82-02 | 82 | la batea | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 82-03 | 82 | pleito | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 82-04 | 82 | muelle | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 83-01 | 83 | tragedia | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 83-02 | 83 | la procesión | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 83-03 | 83 | el limosnero | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 83-04 | 83 | el bastón | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 83-05 | 83 | la madera | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 84-01 | 84 | ciego | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 84-02 | 84 | sastre | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 84-03 | 84 | bohío | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 84-04 | 84 | banquero | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 84-05 | 84 | cofre | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 84-06 | 84 | la marcha atrás | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 85-01 | 85 | reloj | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 85-02 | 85 | espejo | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 85-03 | 85 | guano | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 86-01 | 86 | convento | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 86-02 | 86 | tijera | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 86-03 | 86 | desnudar | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 86-04 | 86 | manguera | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 87-01 | 87 | baúl | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 87-02 | 87 | fuego | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 87-03 | 87 | plátanos | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 88-01 | 88 | espejuelos | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 88-02 | 88 | gusano | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 88-03 | 88 | vaso | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 88-04 | 88 | hojas | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 89-01 | 89 | lotería | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 89-02 | 89 | agua | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 89-03 | 89 | la monja vieja | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 89-04 | 89 | melón | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 90-01 | 90 | viejo | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 90-02 | 90 | el espejo grande | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 90-03 | 90 | el caramelo | HSC_A1_BLOCK_81_90.md | PENDIENTE |
| 91-01 | 91 | tranvía | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 91-02 | 91 | pájaro negro | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 91-03 | 91 | bolchevique | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 92-01 | 92 | Globo muy alto | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 92-02 | 92 | suicidio | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 92-03 | 92 | Cuba | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 93-01 | 93 | Revolución | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 93-02 | 93 | sortija | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 93-03 | 93 | general | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 93-04 | 93 | joyas | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 93-05 | 93 | libertad | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 94-01 | 94 | machete | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 94-02 | 94 | mariposa grande | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 94-03 | 94 | leontina | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 95-01 | 95 | guerra | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 95-02 | 95 | alacrán | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 96-01 | 96 | desafío | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 96-02 | 96 | periódico | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 96-03 | 96 | pícaro | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 96-04 | 96 | zapatos nuevos | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 97-01 | 97 | mosquito | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 97-02 | 97 | mono grande | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 97-03 | 97 | sinsonte | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 97-04 | 97 | grillo grande | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 98-01 | 98 | piano | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 98-02 | 98 | entierro grande | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 98-03 | 98 | santo | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 99-01 | 99 | serrucho | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 99-02 | 99 | carbonero | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 99-03 | 99 | lluvia | HSC_A1_BLOCK_91_99.md | PENDIENTE |
| 00-01 | 00 | automóvil | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 00-02 | 00 | Dios | HSC_A1_BLOCK_00_10.md | PENDIENTE |
| 00-03 | 00 | el inodoro | HSC_A1_BLOCK_00_10.md | PENDIENTE |

## 7. Condiciones verificables para cerrar A.1

A.1 solo podrá declararse cerrado cuando se cumplan conjuntamente estas condiciones:

1. Las 443 filas estén vinculadas a una ficha individual o a una decisión de grupo justificada sin borrar la identidad de cada registro.
2. Cada sentido tenga procedencia identificada: curaduría del investigador, fuente directa pertinente o análisis del equipo.
3. Las expresiones polisémicas, coordinadas y culturalmente situadas estén separadas cuando corresponda.
4. Toda relación propuesta tenga tipo, fundamento y alcance; la coaparición sola nunca bastará.
5. Los estados `NO_ADJUDICADO` restantes estén enumerados y justificados. No se ocultarán ni se contarán como relaciones ausentes.
6. Se realice una auditoría automática de integridad (443 IDs, cero pérdidas, cero alteraciones de la fuente) y una revisión humana del contenido adjudicado.
7. Se publique un informe de cierre con conteos por estado, excepciones, decisiones y hashes de los artefactos revisados.

**Resultado actual:** se ha creado el inventario maestro y se ha fijado el protocolo de adjudicación. La cobertura documental está reconciliada, pero el cierre semántico global todavía no está demostrado. Las fases B–E y cualquier modelización matemática permanecen en espera hasta que A.1 cumpla las condiciones anteriores.

## 8. Inmutabilidad y reproducibilidad

Este documento es un artefacto de control separado. No modifica la fuente original, la curaduría JSON ni los diez bloques existentes. La futura adjudicación deberá registrarse en nuevas versiones o notas específicas, con cambios revisables y hashes verificables.
