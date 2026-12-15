# H-SC — Auditoría transversal A.1
Versión: 1.0.0
Fecha: 2026-12-14
Estado: auditoría estructural y relacional inicial; A.1 requiere adjudicación cultural/narrativa adicional.

## 1. Alcance y fuentes congeladas
Esta auditoría cruza los 443 registros de los números 00–99 y revisa la estructura de la curaduría semántica existente. No modifica los archivos fuente ni la curaduría original.

- Fuente léxica: `data/semantic-dictionary/source.json`
- SHA del blob fuente: `88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40`
- Curaduría: `data/semantic-dictionary/curation.json`
- SHA del blob de curaduría: `f610ea9753eab5b38c69748a2dbbdce339b7741e`
- Registros fuente: **443**
- Expresiones normalizadas distintas: **413**
- Números representados: **100 de 100**

La normalización para detectar repeticiones ignora mayúsculas, acentos diacríticos y variaciones de espacios/puntuación, pero **preserva la distinción entre n y ñ**. Por ello, «cañón» no se confunde con «canon».

## 2. Coincidencias textuales exactas normalizadas
Se detectaron **30 grupos** de expresiones repetidas, con **60 apariciones** en total. Los grupos son coincidencias de forma léxica, no una afirmación de que todos los sentidos coincidan.

| Forma normalizada | Registros | Interpretación |
|---|---|---|
| sol | 01-02 (sol); 25-03 (sol) | Identidad textual normalizada; revisar sentido de cada aparición |
| caracol | 02-04 (caracol); 07-01 (caracol) | Identidad textual normalizada; revisar sentido de cada aparición |
| luna | 03-02 (luna); 17-01 (luna) | Identidad textual normalizada; revisar sentido de cada aparición |
| muerto | 03-05 (muerto); 08-01 (muerto) | Identidad textual normalizada; revisar sentido de cada aparición |
| soldado | 04-03 (soldado); 51-01 (soldado) | Identidad textual normalizada; revisar sentido de cada aparición |
| periodico | 05-04 (periódico); 96-02 (periódico) | Identidad textual normalizada; revisar sentido de cada aparición |
| lombriz | 05-06 (lombriz); 19-01 (lombriz) | Identidad textual normalizada; revisar sentido de cada aparición |
| sueño | 07-02 (sueño); 54-03 (sueño) | Identidad textual normalizada; revisar sentido de cada aparición |
| cubo | 09-04 (cubo); 48-04 (cubo) | Identidad textual normalizada; revisar sentido de cada aparición |
| buey | 09-06 (buey); 30-04 (buey) | Identidad textual normalizada; revisar sentido de cada aparición |
| dinero | 10-05 (dinero); 38-01 (dinero) | Identidad textual normalizada; revisar sentido de cada aparición |
| lluvia | 11-02 (lluvia); 99-03 (lluvia) | Identidad textual normalizada; revisar sentido de cada aparición |
| matrimonio | 14-02 (matrimonio); 62-01 (matrimonio) | Identidad textual normalizada; revisar sentido de cada aparición |
| avispa | 16-06 (avispa); 27-01 (avispa) | Identidad textual normalizada; revisar sentido de cada aparición |
| cañon | 20-02 (cañón); 54-05 (cañón) | Identidad textual normalizada; revisar sentido de cada aparición |
| estrella | 22-02 (estrella); 45-05 (estrella) | Identidad textual normalizada; revisar sentido de cada aparición |
| medico | 26-03 (médico); 80-01 (médico) | Identidad textual normalizada; revisar sentido de cada aparición |
| venado | 29-03 (venado); 31-01 (venado) | Identidad textual normalizada; revisar sentido de cada aparición |
| cangrejo | 30-05 (cangrejo); 55-01 (cangrejo) | Identidad textual normalizada; revisar sentido de cada aparición |
| mosquito | 35-04 (mosquito); 97-01 (mosquito) | Identidad textual normalizada; revisar sentido de cada aparición |
| teatro | 36-02 (teatro); 81-01 (teatro) | Identidad textual normalizada; revisar sentido de cada aparición |
| barril | 38-05 (barril); 70-04 (barril) | Identidad textual normalizada; revisar sentido de cada aparición |
| baile | 39-04 (baile); 46-05 (baile) | Identidad textual normalizada; revisar sentido de cada aparición |
| alacran | 43-01 (alacrán); 95-02 (alacrán) | Identidad textual normalizada; revisar sentido de cada aparición |
| puerta | 43-04 (puerta); 57-04 (puerta) | Identidad textual normalizada; revisar sentido de cada aparición |
| tranvia | 45-04 (tranvía); 91-01 (tranvía) | Identidad textual normalizada; revisar sentido de cada aparición |
| picaro | 50-05 (pícaro); 96-03 (pícaro) | Identidad textual normalizada; revisar sentido de cada aparición |
| tragedia | 53-03 (tragedia); 83-01 (tragedia) | Identidad textual normalizada; revisar sentido de cada aparición |
| serrucho | 72-03 (serrucho); 99-01 (serrucho) | Identidad textual normalizada; revisar sentido de cada aparición |
| guerra | 77-02 (guerra); 95-01 (guerra) | Identidad textual normalizada; revisar sentido de cada aparición |

Resultado: 30 pares de repetición. No hay grupos de tres o más apariciones en esta versión de la fuente. Las apariciones repetidas deben mantenerse como registros distintos, enlazados por identidad textual, y sus sentidos se cotejan por separado.

## 3. Estado de la curaduría existente
### 3.1 Categorías
- Registros de categoría: **534**
- Entradas fuente cubiertas: **443 de 443**
- Entradas con más de una categoría: **89**
- Asignaciones duplicadas idénticas (misma entrada + misma categoría): **0**
- La curaduría registra las 534 asignaciones como `approved` y `reviewed_by: JEDL-curator`; la evidencia textual usada en estos registros dice «Clasificación en lote». Esto documenta una clasificación aprobada, pero no demuestra por sí solo que cada sentido polisémico esté desambiguado.

Distribución de asignaciones:
- objetos_herramientas: 115
- animales: 82
- personas_roles: 77
- conceptos_culturales: 58
- acciones_eventos: 39
- naturaleza_fenomenos: 36
- lugares_espacios: 35
- vestimenta_accesorios: 20
- alimentos_sustancias: 19
- transporte: 17
- cuerpo_salud: 16
- plantas: 12
- emociones_estados: 4
- tiempo_cantidad: 4

Las categorías múltiples pueden ser legítimas cuando una expresión tiene varios sentidos, pero deben vincularse al sentido concreto y no solo a la cadena ortográfica. No se eliminan ni fusionan en esta auditoría.

### 3.2 Grupos de sinónimos
- Grupos: **176**
- Todos están marcados `approved` y `reviewed_by: WordNet-Auto`.
- Son candidatos léxicos extraídos de WordNet 3.0; no son adjudicaciones charaderas manuales.

La auditoría identifica riesgo de mezcla de sentidos/synsets en grupos con expresiones polisémicas. Ejemplos de control:
- «Cuba» aparece vinculada en un grupo a sentidos de recipiente, además del nombre geográfico. No puede trasladarse esa equivalencia al registro 92-03 sin desambiguar.
- «Cangrejo» aparece asociado a términos de piojo/cangrejo parásito en un synset específico; eso no equivale automáticamente al crustáceo de la entrada popular.
- «Baúl» aparece agrupado con términos relativos al vientre en una acepción léxica distinta; no debe aplicarse al recipiente sin prueba.
- «Cólera», «carta», «coco», «coche», «vela» y otras formas polisémicas requieren conservar synset y acepción por separado.

Conclusión: no usar los 176 grupos como sinónimos globales. Cada variante debe validarse contra el sentido exacto del registro charadero.

### 3.3 Relaciones WordNet
- Relaciones: **1439**
- Predicados `narrower_than`: **964**
- Predicados `part_of`: **475**
- Todas están marcadas `approved` y `reviewed_by: WordNet-Auto`.

Al cruzar los extremos de cada relación con las expresiones del diccionario, aparecen **72 enlaces** cuyos dos términos existen en la fuente. Los otros 1367 registros conectan un término de la fuente con un término general que no aparece como entrada en el diccionario. Ninguno de estos datos, por estar aprobado automáticamente en WordNet, demuestra por sí solo una relación propia de la charada.

## 4. Enlaces cruzados WordNet que requieren revisión
La siguiente lista es un inventario de candidatos detectados por coincidencia de términos, no una lista de relaciones charaderas confirmadas. Se conserva el synset de origen para que cada enlace pueda ser adjudicado, rechazado o condicionado sin perder procedencia.

| # | Sujeto (ID + expresión) | Predicado | Objeto (ID + expresión) | Referencia de synset | Estado H-SC |
|---:|---|---|---|---|---|
| 1 | 62-05 academia | narrower_than | 77-03 colegio | WordNet: Hypernym (academy.n.03) | Pendiente de adjudicación charadera |
| 2 | 62-05 academia | narrower_than | 31-02 escuela | WordNet: Hypernym (academy.n.03) | Pendiente de adjudicación charadera |
| 3 | 89-02 agua | narrower_than | 65-02 comida | WordNet: Hypernym (water.n.06) | Pendiente de adjudicación charadera |
| 4 | 50-04 alcalde | narrower_than | 28-03 político | WordNet: Hypernym (mayor.n.01) | Pendiente de adjudicación charadera |
| 5 | 00-01 automóvil | part_of | 65-04 ventana | WordNet: PartMeronym (car.n.01) | Pendiente de adjudicación charadera |
| 6 | 67-02 autoridad | narrower_than | 20-05 libro | WordNet: Hypernym (authority.n.07) | Pendiente de adjudicación charadera |
| 7 | 33-02 baraja | part_of | 06-02 carta | WordNet: MemberMeronym (pack_of_cards.n.01) | Pendiente de adjudicación charadera |
| 8 | 33-02 baraja | part_of | 56-01 reina | WordNet: MemberMeronym (pack_of_cards.n.01) | Pendiente de adjudicación charadera |
| 9 | 04-02 boca | narrower_than | 43-04, 57-04 puerta | WordNet: Hypernym (mouth.n.02) | Pendiente de adjudicación charadera |
| 10 | 07-05 caballero | narrower_than | 02-02 hombre | WordNet: Hypernym (gentleman.n.01) | Pendiente de adjudicación charadera |
| 11 | 01-01 caballo | narrower_than | 19-03 tropa | WordNet: Hypernym (cavalry.n.01) | Pendiente de adjudicación charadera |
| 12 | 19-02 campesino | narrower_than | 13-02 niño | WordNet: Hypernym (farm_boy.n.01) | Pendiente de adjudicación charadera |
| 13 | 38-02 carro | part_of | 65-04 ventana | WordNet: PartMeronym (car.n.01) | Pendiente de adjudicación charadera |
| 14 | 06-02 carta | narrower_than | 65-02 comida | WordNet: Hypernym (menu.n.02) | Pendiente de adjudicación charadera |
| 15 | 06-02 carta | part_of | 33-02 baraja | WordNet: MemberHolonym (playing_card.n.01) | Pendiente de adjudicación charadera |
| 16 | 25-02 casa | part_of | 24-04 cocina | WordNet: PartMeronym (dwelling.n.01) | Pendiente de adjudicación charadera |
| 17 | 25-02 casa | narrower_than | 34-02 familia | WordNet: Hypernym (house.n.06) | Pendiente de adjudicación charadera |
| 18 | 75-01 cine | narrower_than | 36-02, 81-01 teatro | WordNet: Hypernym (cinema.n.02) | Pendiente de adjudicación charadera |
| 19 | 52-02 coche | part_of | 65-04 ventana | WordNet: PartMeronym (car.n.01) | Pendiente de adjudicación charadera |
| 20 | 52-02 coche | part_of | 72-01 ferrocarril | WordNet: MemberHolonym (car.n.02) | Pendiente de adjudicación charadera |
| 21 | 24-04 cocina | narrower_than | 65-02 comida | WordNet: Hypernym (board.n.04) | Pendiente de adjudicación charadera |
| 22 | 24-04 cocina | part_of | 25-02 casa | WordNet: PartHolonym (kitchen.n.01) | Pendiente de adjudicación charadera |
| 23 | 77-03 colegio | narrower_than | 31-02 escuela | WordNet: Hypernym (grade_school.n.01) | Pendiente de adjudicación charadera |
| 24 | 92-03 Cuba | narrower_than | 09-04, 48-04 cubo | WordNet: Hypernym (cannikin.n.01) | Pendiente de adjudicación charadera |
| 25 | 53-04 diamante | narrower_than | 06-02 carta | WordNet: Hypernym (diamond.n.04) | Pendiente de adjudicación charadera |
| 26 | 10-05, 38-01 dinero | narrower_than | 49-02 riqueza | WordNet: Hypernym (money.n.02) | Pendiente de adjudicación charadera |
| 27 | 31-02 escuela | narrower_than | 77-03 colegio | WordNet: Hypernym (grade_school.n.01) | Pendiente de adjudicación charadera |
| 28 | 63-03 espada | narrower_than | 06-02 carta | WordNet: Hypernym (spade.n.01) | Pendiente de adjudicación charadera |
| 29 | 34-02 familia | narrower_than | 40-02 sangre | WordNet: Hypernym (family.n.04) | Pendiente de adjudicación charadera |
| 30 | 72-01 ferrocarril | part_of | 52-02 coche | WordNet: MemberMeronym (train.n.01) | Pendiente de adjudicación charadera |
| 31 | 87-02 fuego | narrower_than | 22-03 chimenea | WordNet: Hypernym (fire.n.04) | Pendiente de adjudicación charadera |
| 32 | 46-03 hambre | narrower_than | 78-04 apetito | WordNet: Hypernym (stomach.n.04) | Pendiente de adjudicación charadera |
| 33 | 02-02 hombre | part_of | 18-04 palma | WordNet: PartMeronym (homo.n.02) | Pendiente de adjudicación charadera |
| 34 | 46-02 humo | narrower_than | 23-01 vapor | WordNet: Hypernym (smoke.n.02) | Pendiente de adjudicación charadera |
| 35 | 16-04 incendio | narrower_than | 87-02 fuego | WordNet: Hypernym (conflagration.n.01) | Pendiente de adjudicación charadera |
| 36 | 05-02 mar | narrower_than | 89-02 agua | WordNet: Hypernym (sea.n.01) | Pendiente de adjudicación charadera |
| 37 | 03-01 marinero | narrower_than | 04-06 militar | WordNet: Hypernym (bluejacket.n.01) | Pendiente de adjudicación charadera |
| 38 | 14-02, 62-01 matrimonio | narrower_than | 34-02 familia | WordNet: Hypernym (couple.n.02) | Pendiente de adjudicación charadera |
| 39 | 08-04 mesa | narrower_than | 65-02 comida | WordNet: Hypernym (board.n.04) | Pendiente de adjudicación charadera |
| 40 | 34-01 mono | narrower_than | 53-02 prenda | WordNet: Hypernym (jump_suit.n.01) | Pendiente de adjudicación charadera |
| 41 | 34-01 mono | narrower_than | 16-03 vestido | WordNet: Hypernym (jump_suit.n.01) | Pendiente de adjudicación charadera |
| 42 | 82-04 muelle | narrower_than | 74-05 tarima | WordNet: Hypernym (pier.n.01) | Pendiente de adjudicación charadera |
| 43 | 34-03 negro | narrower_than | 02-02 hombre | WordNet: Hypernym (black_man.n.01) | Pendiente de adjudicación charadera |
| 44 | 35-02 novia | narrower_than | 43-02 amigo | WordNet: Hypernym (girlfriend.n.01) | Pendiente de adjudicación charadera |
| 45 | 35-02 novia | narrower_than | 20-06 mujer | WordNet: Hypernym (girlfriend.n.02) | Pendiente de adjudicación charadera |
| 46 | 78-01 obispo | narrower_than | 40-01 cura | WordNet: Hypernym (bishop.n.01) | Pendiente de adjudicación charadera |
| 47 | 18-04 palma | narrower_than | 50-06 árbol | WordNet: Hypernym (palm.n.03) | Pendiente de adjudicación charadera |
| 48 | 18-04 palma | part_of | 02-02 hombre | WordNet: PartHolonym (hand.n.01) | Pendiente de adjudicación charadera |
| 49 | 10-02 paseo | narrower_than | 37-04 carretera | WordNet: Hypernym (drive.n.11) | Pendiente de adjudicación charadera |
| 50 | 10-02 paseo | narrower_than | 12-02 viaje | WordNet: Hypernym (walk.n.04) | Pendiente de adjudicación charadera |
| 51 | 28-03 político | narrower_than | 67-02 autoridad | WordNet: Hypernym (politician.n.02) | Pendiente de adjudicación charadera |
| 52 | 45-02 presidente | narrower_than | 67-02 autoridad | WordNet: Hypernym (presiding_officer.n.01) | Pendiente de adjudicación charadera |
| 53 | 43-04, 57-04 puerta | narrower_than | 04-02 boca | WordNet: Hypernym (doorway.n.01) | Pendiente de adjudicación charadera |
| 54 | 56-01 reina | part_of | 33-02 baraja | WordNet: MemberHolonym (queen.n.07) | Pendiente de adjudicación charadera |
| 55 | 47-05 rosa | narrower_than | 65-04 ventana | WordNet: Hypernym (rose_window.n.01) | Pendiente de adjudicación charadera |
| 56 | 98-03 santo | narrower_than | 00-02 dios | WordNet: Hypernym (saint.n.01) | Pendiente de adjudicación charadera |
| 57 | 01-02, 25-03 sol | narrower_than | 22-02, 45-05 estrella | WordNet: Hypernym (sun.n.04) | Pendiente de adjudicación charadera |
| 58 | 44-04 temporal | narrower_than | 75-03 viento | WordNet: Hypernym (gale.n.01) | Pendiente de adjudicación charadera |
| 59 | 49-05 tesoro | narrower_than | 10-05, 38-01 dinero | WordNet: Hypernym (treasury.n.01) | Pendiente de adjudicación charadera |
| 60 | 49-05 tesoro | narrower_than | 49-02 riqueza | WordNet: Hypernym (treasure.n.01) | Pendiente de adjudicación charadera |
| 61 | 16-01 toro | narrower_than | 02-02 hombre | WordNet: Hypernym (bull.n.02) | Pendiente de adjudicación charadera |
| 62 | 45-03 traje | narrower_than | 53-02 prenda | WordNet: Hypernym (suit.n.01) | Pendiente de adjudicación charadera |
| 63 | 45-03 traje | narrower_than | 16-03 vestido | WordNet: Hypernym (gown.n.01) | Pendiente de adjudicación charadera |
| 64 | 65-05 trueno | narrower_than | 01-01 caballo | WordNet: Hypernym (big_h.n.01) | Pendiente de adjudicación charadera |
| 65 | 23-01 vapor | narrower_than | 23-04 barco | WordNet: Hypernym (steamboat.n.01) | Pendiente de adjudicación charadera |
| 66 | 04-05 vela | narrower_than | 62-03 lámpara | WordNet: Hypernym (candle.n.01) | Pendiente de adjudicación charadera |
| 67 | 65-04 ventana | narrower_than | 19-05 armadura | WordNet: Hypernym (window.n.01) | Pendiente de adjudicación charadera |
| 68 | 65-04 ventana | part_of | 00-01 automóvil | WordNet: PartHolonym (window.n.02) | Pendiente de adjudicación charadera |
| 69 | 65-04 ventana | part_of | 38-02 carro | WordNet: PartHolonym (window.n.02) | Pendiente de adjudicación charadera |
| 70 | 65-04 ventana | part_of | 52-02 coche | WordNet: PartHolonym (window.n.02) | Pendiente de adjudicación charadera |
| 71 | 90-01 viejo | narrower_than | 02-02 hombre | WordNet: Hypernym (old_boy.n.01) | Pendiente de adjudicación charadera |
| 72 | 15-02 visita | narrower_than | 53-03, 83-01 tragedia | WordNet: Hypernym (visitation.n.02) | Pendiente de adjudicación charadera |

Ejemplos de alerta de desambiguación:
- `agua → comida` procede de una acepción específica de «water» y no se debe generalizar a cualquier uso de agua.
- `autoridad → libro` y `boca → puerta` requieren comprobar el synset y el sentido, no aceptar la relación por coincidencia de palabra.
- `Cuba → cubo` es una colisión de acepciones léxicas, no una relación geográfica.
- `sol → estrella` puede ser una relación taxonómica válida en sentido astronómico, pero la entrada charadera debe conservar su propia acepción.
- `mar → agua` puede ser una inclusión conceptual en sentido geográfico/físico; su relevancia para la charada debe quedar separada de la relación WordNet.
- `baraja ↔ carta/reina` puede reflejar una relación parte-todo en el dominio de naipes, pero exige confirmar que «carta» y «reina» se usan en ese sentido en los registros correspondientes.

La dirección y el significado de `narrower_than` y `part_of` se deben verificar contra el synset original antes de usar estas relaciones. La tabla no debe incorporarse como grafo confirmado sin adjudicación.

## 5. Relaciones culturales y curadurías del investigador
Se mantienen como curadurías aportadas y revisadas por el investigador, sin sustituirlas por WordNet ni universalizarlas:
- 41 «jubo»: reptil cubano parecido a serpiente; la relación con majá se conserva como semejanza zoológica, no sinonimia.
- 43 «presidiario y jorobado»: dos conceptos coordinados e independientes.
- 44 «Año del cuero»: expresión histórico-cultural que requiere conservar su atribución y documentar su contexto histórico.
- 47 «el pájaro»: uso popular cubano atribuido por el investigador; no generalizarlo a todos los hablantes.
- 60 «Sol Oscuro»: expresión completa con los sentidos aportados por el investigador; no fragmentarla.
- 64 «muerto grande» y «muerto vivo»: expresiones distintas; preservar modificadores y lecturas adjudicadas.
- 71 «pantera y fusil»: dos conceptos coordinados; no deducir relación por coaparición.
- 82 «la batea»: mantener separados el recipiente doméstico y el sentido cultural-religioso aportado.
- 33 «tiñosa» y las asociaciones religiosas atribuidas: conservar por separado taxonomía zoológica y vínculo cultural-religioso.

Estas curadurías tienen un estatuto distinto de las importaciones automáticas. Su procedencia es la adjudicación del investigador; si se desea validación histórico-cultural externa, debe añadirse evidencia documental concreta sin borrar la atribución original.

## 6. Secuencias narrativas: resultado de la auditoría
No se declara ninguna secuencia narrativa global como confirmada a partir de la mera coaparición de palabras en un número o de una historia posible construida retrospectivamente.

Para adjudicar una secuencia se necesitará, como mínimo:
1. Identificar los elementos/roles que intervienen y conservar sus sentidos precisos.
2. Aportar evidencia de que la asociación pertenece al uso popular o a una tradición documentada de la charada.
3. Distinguir orden narrativo, asociación temática, simultaneidad y causalidad.
4. Registrar variantes regionales y versiones divergentes.
5. Marcar el resultado como confirmado, condicional o no adjudicado.

Una secuencia ilustrativa propuesta por el investigador no se convierte por ello en una cadena universal, causal ni validada. Tampoco se descarta por falta de registro en WordNet.

## 7. Hallazgos estructurales y decisiones de auditoría
1. La fuente contiene 443 registros distribuidos en los 100 números.
2. Hay 30 pares de expresiones repetidas; la repetición textual no equivale a identidad semántica total.
3. La curaduría contiene 534 asignaciones de categorías para 443 entradas; 89 entradas reciben más de una categoría.
4. Los 176 grupos de sinónimos y las 1,439 relaciones se atribuyen a `WordNet-Auto`; el estado técnico `approved` no equivale a aprobación charadera manual.
5. Se identifican 72 enlaces entre términos que aparecen en la fuente, pero permanecen como candidatos pendientes de adjudicación H-SC.
6. Las relaciones culturales aportadas por el investigador se preservan con su procedencia y no se reemplazan por taxonomías genéricas.
7. No se confirma una secuencia narrativa general sin evidencia propia de la charada.
8. No se modifica `source.json` ni `curation.json`.

## 8. Qué queda pendiente dentro de A.1
- Adjudicar individualmente los 72 enlaces cruzados candidatos, revisando el sentido y el synset original.
- Separar formalmente sinonimia, taxonomía, parte-todo, función, atributo, oposición, asociación cultural y secuencia narrativa.
- Completar la evidencia de las asociaciones culturales e históricas con fuentes adecuadas, manteniendo la atribución del investigador.
- Auditar las expresiones polisémicas y las variantes regionales de forma registro por registro.
- Construir un inventario de secuencias narrativas solo cuando exista evidencia de uso, sin inferir causalidad.

## 9. Límite metodológico
Esta auditoría sigue dentro de A.1. No convierte relaciones semánticas en condiciones iniciales; no decide si rasgos lingüísticos intervienen en parámetros; no define trayectorias; no formula correspondencia dinámica; no evalúa ni ordena candidatos. No se escoge ninguna ecuación ni familia ganadora.

La directiva matemática establecida permanece intacta y reservada para las etapas posteriores, en el orden acordado.
