# H-SC A.1 — Reconciliación integral del inventario y de las curadurías del investigador v1.0.0

**Fecha de corte:** 2026-12-14  
**Estado:** reconciliación estructural completada para los 443 registros; inventario de curadurías explícitas recuperadas conciliado con los documentos existentes. A.1 global continúa abierta.  
**Repositorio:** `juancito860715-lgtm/JEDL-PRO-STUDIO`, rama `main`.

## 1. Objeto y límites

Esta auditoría comprueba la correspondencia entre `data/semantic-dictionary/source.json`, los diez bloques documentales A.1 y las notas/curadurías complementarias recuperadas del expediente del investigador.

La auditoría es lexicográfica y documental. No construye predicciones, probabilidades, puntuaciones ni ordenamientos; no inicia las fases B–E; no adjudica relaciones por mera coaparición.

La presencia de una expresión en el bloque correcto demuestra cobertura documental del registro, no que todas sus relaciones semánticas, culturales o narrativas estén resueltas.

## 2. Integridad del inventario fuente

- Archivo: `data/semantic-dictionary/source.json`
- Blob SHA verificado: `88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40`
- Registros declarados y leídos: **443**.
- Números distintos: **100** (00–99).
- Reglas de comparación: coincidencia del identificador cuando el bloque usa IDs; coincidencia de número y expresión original cuando el bloque presenta inventarios agrupados por número.
- Resultado: **443 de 443 registros localizados en la fila correspondiente de su bloque; cero registros ausentes**.

### Cobertura por bloque

| Bloque | Registros esperados | Registros localizados | Ausentes |
|---|---:|---:|---:|
| 00–10 | 54 | 54 | 0 |
| 11–20 | 48 | 48 | 0 |
| 21–30 | 38 | 38 | 0 |
| 31–40 | 44 | 44 | 0 |
| 41–50 | 51 | 51 | 0 |
| 51–60 | 44 | 44 | 0 |
| 61–70 | 47 | 47 | 0 |
| 71–80 | 47 | 47 | 0 |
| 81–90 | 40 | 40 | 0 |
| 91–99 | 30 | 30 | 0 |
| **Total** | **443** | **443** | **0** |

## 3. Identidad de los diez documentos y blobs verificados

| Documento | Blob SHA |
|---|---|
| `HSC_A1_BLOCK_00_10.md` | `8617ed23b0e01bcea1ffb44fae1e3d6a2a293e23` |
| `HSC_A1_BLOCK_11_20.md` | `80f99d078eb72547ee0c4e9f44266271e4004fcf` |
| `HSC_A1_BLOCK_21_30.md` | `606b6d9fc5849ab72aa16836864a59a1d11ee704` |
| `HSC_A1_BLOCK_31_40.md` | `58acafa99cdc642f827958ea8c7dc6a1c1311b42` |
| `HSC_A1_BLOCK_41_50.md` | `abcf381b334dbb3f698fc9b34242244ebb79d7e0` |
| `HSC_A1_BLOCK_51_60.md` | `d497fce6d381d7e8f8b273b449a971e0e973c86a` |
| `HSC_A1_BLOCK_61_70.md` | `1bcd45c19509bdc52094ec8571c66648cbc5a5c7` |
| `HSC_A1_BLOCK_71_80.md` | `eba501124ee9358cbb2f9b06945aa54acadb3db0` |
| `HSC_A1_BLOCK_81_90.md` | `564efae0fb6ecd9525e9eee27c7dce0d7b1eb5af` |
| `HSC_A1_BLOCK_91_99.md` | `125c0272940789f9750541a02b362c747063a853` |

## 4. Reconciliación de las curadurías explícitas del investigador

Se recuperaron **30 números con curadurías explícitas** en el contexto del proyecto. Cada una aparece en el bloque correspondiente; las entradas indicadas como «nota» o «suplemento» también tienen un documento adicional.

### 4.1. Curadurías contenidas en los bloques 00–30

| Entrada | Contenido que debe preservarse |
|---|---|
| 03 | «Marinero»: persona que trabaja en el mar. «Muerto»: fallecido/cadáver. |
| 05 | «Botella»: envase de vidrio o plástico para bebidas. «Fruta»: cualquier fruto. |
| 06 | «Jicotea»: tortuga de agua dulce. «Carta»: naipes, correspondencia y documento, como sentidos diferenciados. «Reverbero»: hornilla rústica, en el contexto popular aportado. |
| 07 | «Sueño»: experiencia durante el dormir. «Mierda»: sentido literal y uso popular para algo malo/inútil. «Medias»: prenda para los pies. «Caballero»: hombre y otros matices populares diferenciados. |
| 10 | «Paseo»: acción de pasear y espacio público/avenida. «Malla»: red de pesca de río o mar. «Lancha»: embarcación pequeña. |
| 11 | «Fósforo»: cerilla para producir fuego. «Taller»: lugar de reparación, fabricación o artesanía. |
| 12 | «Mujer mala»: clasificación popular de la fuente, con los sentidos aportados; no juicio objetivo. «Cometa»: objeto volador y cuerpo celeste, sentidos separados. |
| 13 | «Chulo»: sentidos populares diferenciados. «Anafe»: hornilla portátil. |
| 14 | «Gato tigre»: felino no identificado con precisión. «Sartén y cementerio»: dos conceptos independientes. |
| 15 | «Visita»: acto de visitar o persona que llega al hogar. |
| 17 | «Mujer buena»: etiqueta popular opuesta a «mujer mala», no valoración moral objetiva. «Hule»: nylon según curaduría. «Opio»: referencia léxica; sin desarrollar información de acceso o consumo. |
| 18 | «Palma»: palmera; asociación cultural-religiosa aportada con Changó. **También figura en el registro complementario.** |
| 19 | «Tropa»: grupo de soldados o de personas. «Mesa grande»: mueble con modificador. «Armadura»: protección de guerrero/estructura metálica. |
| 20 | «Gato fino»: animal de raza/pedigree. «Cañón»: sentidos diferenciados, sin detalle operativo. «Tibor»: recipiente rústico para necesidades fisiológicas. |
| 21 | «Reloj de bolsillo»: reloj clásico con cadena, distinto del reloj de muñeca. |
| 22 | «Estrella»: astro o figura notable, según contexto. |
| 24 | «Música»: arte/obra/músico, según los sentidos aportados. «Cocina»: espacio de cocinar. |
| 25 | «Piedra fina»: gema preciosa o semipreciosa. |

Las curadurías de estas entradas están incorporadas en los bloques 00–10, 11–20 y 21–30. La tabla resume las referencias recuperadas; no convierte automáticamente cada par de términos en una relación entre sí.

### 4.2. Curadurías de los bloques 31–99 y documentos complementarios

| Entrada | Curaduría preservada | Ubicación complementaria |
|---|---|---|
| 33 | Tiñosa: ave carroñera/rapaz, nativa de Cuba según el investigador; asociación con Oshún. Codorniz también asociada con Oshún. Taxonomía y asociaciones permanecen separadas. | Registro complementario. |
| 41 | Jubo: reptil cubano parecido a una serpiente, menor que el majá, según la descripción aportada. La semejanza descriptiva no equivale a identidad ni sinonimia. | Nota específica. |
| 43 | «Presidiario y jorobado»: dos conceptos coordinados. Presidiario: persona presa o que estuvo presa; asociaciones adicionales no son sinónimos automáticos. | Registro complementario. |
| 44 | «Año del cuero»: expresión histórico-cultural referida, según el investigador, al año en que se castigó a personas negras esclavizadas. | Bloque 41–50; contexto histórico documentado allí. |
| 46 | «Se quedó chino»: no entendió/se quedó sin entender; gentilicio y uso fraseológico se mantienen diferenciados. | Nota específica. |
| 47 | «El pájaro»: referente animal y uso popular cubano aportado para hombres homosexuales; localizado, atribuido y sensible al contexto pragmático. | Registro complementario. |
| 55 | «Los Isleños»: designación colectiva para personas que viven en islas, según la definición amplia del investigador. | Nota específica; distingue el uso histórico cubano-canario. |
| 60 | «Sol Oscuro»: cielo cubierto y eclipse, según la curaduría. No se importan explicaciones meteorológicas o astronómicas generales. | Nota específica v0.1.1. |
| 64 | «Muerto grande»: adulto fallecido. «Muerto vivo»: persona que se pensaba muerta pero vive, o sueño en que un fallecido aparece vivo. | Nota específica. |
| 71 | «Pantera y fusil»: dos conceptos coordinados independientes; no inferir vínculo por coaparición. | Registro complementario. |
| 76 | «El humo en cantidad»: humo abundante; se conserva la expresión completa. | Nota específica. |
| 82 | «La batea»: recipiente rústico para lavar ropa y recipiente asociado a la morada de la oricha Shangó, según el investigador; sentidos separados. | Nota específica. |

### 4.3. Cobertura de documentos complementarios

- **Siete notas específicas:** entradas 41, 46, 55, 60, 64, 76 y 82.
- **Un registro complementario:** entradas 18, 33, 43, 47 y 71.
- **Entrada 44:** curaduría incluida en el bloque 41–50 y contexto histórico consignado en el expediente.
- Las demás curadurías recuperadas aparecen en sus respectivos bloques.

No se detectó, en el conjunto de curadurías explícitas recuperadas para esta reconciliación, una entrada que carezca de representación documental. Esto no afirma que el investigador nunca pueda aportar nuevas precisiones o curadurías adicionales.

## 5. Archivos fuente y curación automática: preservación

Se verificaron los siguientes blobs:

- `source.json`: `88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40`.
- `curation.json`: `f610ea9753eab5b38c69748a2dbbdce339b7741e`.

Esta auditoría no modifica ninguno de los dos archivos. No altera las categorías, relaciones ni grupos automáticos de `curation.json`; tampoco reescribe, normaliza ni deduplica las 443 expresiones de `source.json`.

Las relaciones automáticas con etiqueta `approved` y `reviewed_by: WordNet-Auto` siguen siendo resultados de un flujo automatizado; esta reconciliación no las convierte en adjudicaciones humanas ni en relaciones propias de la charada.

## 6. Distinciones metodológicas que permanecen vigentes

1. La curaduría del investigador se conserva por su procedencia; no necesita una fuente académica externa para permanecer en el expediente.
2. La bibliografía externa es complementaria y solo se incorpora cuando documenta directamente el uso pertinente, constituye un paralelo contextual realmente útil o el investigador solicita el contraste.
3. La ausencia de bibliografía no transforma una curaduría en dudosa ni pendiente de validación.
4. No se infieren relaciones por coaparición, similitud superficial o categoría demasiado amplia.
5. Se preservan artículos, plurales, modificadores y expresiones completas.
6. Las relaciones léxicas, conceptuales, culturales, contextuales y narrativas se mantienen diferenciadas.
7. «No adjudicado» significa que el equipo no determinó una relación; no significa que la relación no exista.
8. Una coincidencia textual entre números no demuestra identidad de todos los sentidos.
9. Esta reconciliación no cierra A.1 ni autoriza el paso a las investigaciones B–E.

## 7. Resultado y trabajo pendiente

**Resultado documental:** cobertura de 443/443 registros en los diez bloques; cero omisiones de inventario detectadas. Las 30 entradas con curadurías explícitas recuperadas están representadas en los bloques, y las notas/suplementos adicionales están identificados.

**A.1 sigue abierta.** La cobertura documental no equivale a adjudicación completa de todas las relaciones culturales, populares, contextuales y narrativas de las 443 expresiones. Permanecen abiertas las relaciones que no han sido determinadas, la revisión individual de sentidos ambiguos y cualquier nueva curaduría que aporte el investigador.

No se selecciona ninguna ecuación ni se adelantan parámetros, trayectorias, correspondencias matemáticas o evaluaciones.
