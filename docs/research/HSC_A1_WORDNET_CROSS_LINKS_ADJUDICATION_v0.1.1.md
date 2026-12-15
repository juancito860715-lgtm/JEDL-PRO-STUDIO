# H-SC — Adjudicación individual de enlaces cruzados WordNet
Versión: 0.1.1
Fecha: 2026-12-14
Estado: evaluación individual preliminar de 72/72 enlaces; verificación documental de los glosarios WordNet pendiente. No cierra A.1.

## 1. Propósito y límites

Este documento examina uno por uno los 72 enlaces cruzados detectados entre términos que aparecen en el corpus de la charada. La finalidad es decidir si el sentido charadero documentado es compatible con la relación atribuida por la curaduría automática y si la dirección del predicado está bien representada.

No se modifican:
- `data/semantic-dictionary/source.json`
- `data/semantic-dictionary/curation.json`
- Los 30 grupos de expresiones repetidas del corpus.

Las coincidencias textuales repetidas se conservan como parte de la estructura original. No se deduplican ni se convierten en relaciones semánticas por ese solo hecho.

Esta evaluación no constituye validación cultural charadera definitiva. Un enlace léxicamente compatible con WordNet no demuestra que la tradición de la charada lo use o lo reconozca.

## 2. Fuentes y limitación probatoria detectada

- Corpus: `data/semantic-dictionary/source.json`, blob SHA `88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40`.
- Curaduría automática: `data/semantic-dictionary/curation.json`, blob SHA `f610ea9753eab5b38c69748a2dbbdce339b7741e`.
- Auditoría transversal: `docs/research/HSC_A1_TRANSVERSAL_AUDIT_v1.0.0.md`, blob SHA `e6aed18a54aac995d8b5b0234686e09c5ac017c4`.
- Bloques A.1: `docs/research/HSC_A1_BLOCK_00_10.md` a `HSC_A1_BLOCK_91_99.md`.

La curaduría proporciona para cada enlace un identificador de synset (por ejemplo, `academy.n.03`) y un predicado, pero **no incorpora el glosario original, los lemas del synset ni el registro bruto de la relación en WordNet 3.0**. El campo `excerpt` repite una frase de plantilla del tipo «Relación IsA ... validada por Princeton»; no es un glosario ni evidencia documental suficiente de que Princeton haya validado la traducción española o su aplicación a la charada.

WordNet distingue sentidos concretos mediante synsets y cada synset tiene su propio glosario. Por tanto, el identificador permite localizar el sentido de origen, pero no sustituye la consulta de su glosa y de sus relaciones originales. Hasta incorporar esos datos primarios, las decisiones de abajo son una adjudicación de compatibilidad y transferencia, no una certificación filológica del contenido de WordNet.

## 3. Criterios de estado

- **Compatible-condicional**: la relación puede ser válida en un sentido delimitado, pero falta confirmar que ese sentido es el de la entrada charadera o que la relación forma parte del uso propio de la charada.
- **No transferible**: el sentido documentado de la entrada no coincide con el sentido que parece activar el synset, o la relación/predicado está invertido o mal tipado.
- **Pendiente de glosa primaria**: el registro disponible no permite decidir sin consultar el glosario y los lemas originales de WordNet 3.0.
- **No confirmado como charada**: incluso una relación léxica correcta no se convierte automáticamente en relación cultural, popular o narrativa del corpus.

Los estados no significan que una asociación popular no pueda existir. Significan que el enlace automático concreto no la demuestra.

## 4. Adjudicación individual

| # | ID relación | Enlace corpus | Synset indicado | Evaluación individual |
|---:|---|---|---|---|
| 1 | rel-wn-0015 | 62-05 academia → 77-03 colegio (`narrower_than`) | academy.n.03 | **Compatible-condicional**: academia puede ser institución educativa especializada y colegio una institución educativa; falta confirmar el sentido exacto de «academia» y «colegio» en estas entradas y la dirección jerárquica en el synset. No es relación charadera confirmada. |
| 2 | rel-wn-0016 | 62-05 academia → 31-02 escuela (`narrower_than`) | academy.n.03 | **Compatible-condicional**: posible inclusión institucional, pero «academia» puede designar institución, sociedad o establecimiento especializado. La relación no se traslada sin glosa y contexto de uso. |
| 3 | rel-wn-0035 | 89-02 agua → 65-02 comida (`narrower_than`) | water.n.06 | **No transferible con la evidencia actual**: el sentido ordinario documentado de agua es sustancia líquida; comida designa alimento. La relación no se sostiene por los sentidos charaderos disponibles. Requiere revisar el glosario para identificar qué acepción inusual activó el enlace. |
| 4 | rel-wn-0058 | 50-04 alcalde → 28-03 político (`narrower_than`) | mayor.n.01 | **Compatible-condicional**: alcalde es un cargo/autoridad municipal y puede ser una clase de político. Es una relación conceptual plausible, pero debe confirmarse que «alcalde» y «político» se usan en esos sentidos en el corpus. |
| 5 | rel-wn-0135 | 00-01 automóvil → 65-04 ventana (`part_of`) | car.n.01 | **No transferible: dirección invertida**. En un vehículo, la ventana es parte del automóvil; el automóvil no es parte de la ventana. La relación correcta, si se conserva, sería ventana → automóvil. |
| 6 | rel-wn-0161 | 67-02 autoridad → 20-05 libro (`narrower_than`) | authority.n.07 | **No transferible con el sentido documentado**: autoridad en el corpus refiere a poder, institución o persona que lo ejerce; libro es una publicación. El enlace parece depender de otra acepción léxica de «authority» y no debe aplicarse al sentido charadero sin prueba. |
| 7 | rel-wn-0181 | 33-02 baraja → 06-02 carta (`part_of`) | pack_of_cards.n.01 | **No transferible: dirección invertida**. Si carta significa naipe, la carta es miembro/parte de la baraja; la baraja no es parte de una carta. La relación conceptual puede conservarse en la dirección carta → baraja, pendiente de confirmar ese sentido de carta. |
| 8 | rel-wn-0183 | 33-02 baraja → 56-01 reina (`part_of`) | pack_of_cards.n.01 | **No transferible: dirección invertida y sentido condicional**. Una reina puede ser una carta de la baraja; la baraja no es parte de la reina. Solo sería aplicable si «reina» significa carta de naipes y no soberana. |
| 9 | rel-wn-0214 | 04-02 boca → 43-04/57-04 puerta (`narrower_than`) | mouth.n.02 | **No transferible con los sentidos documentados**: boca humana y puerta como acceso/abertura no constituyen por sí mismas una relación de hiponimia. Una analogía de abertura no demuestra identidad taxonómica. |
| 10 | rel-wn-0230 | 07-05 caballero → 02-02 hombre (`narrower_than`) | gentleman.n.01 | **Compatible-condicional**: si caballero significa hombre distinguido o bien educado, puede ser una subclase de hombre. No se aplica automáticamente a caballero armado, jinete u otros sentidos. |
| 11 | rel-wn-0239 | 01-01 caballo → 19-03 tropa (`narrower_than`) | cavalry.n.01 | **No transferible**: el synset indicado corresponde a caballería como cuerpo o grupo de tropas montadas, no al animal caballo individual. Confunde el animal con una formación/grupo. |
| 12 | rel-wn-0269 | 19-02 campesino → 13-02 niño (`narrower_than`) | farm_boy.n.01 | **No transferible como generalización**: campesino designa a una persona vinculada al trabajo o vida rural; no implica que sea niño. Solo una acepción específica equivalente a «muchacho campesino» podría activar ese synset, y no está documentada aquí. |
| 13 | rel-wn-0296 | 38-02 carro → 65-04 ventana (`part_of`) | car.n.01 | **No transferible: dirección invertida**. La ventana puede ser parte del carro; el carro no es parte de la ventana. |
| 14 | rel-wn-0307 | 06-02 carta → 65-02 comida (`narrower_than`) | menu.n.02 | **No transferible como hiponimia**: «carta» en sentido de menú es una lista de platos disponibles, no una clase de comida. Además, la entrada carta conserva sentidos de naipes, correspondencia y documento. |
| 15 | rel-wn-0313 | 06-02 carta → 33-02 baraja (`part_of`) | playing_card.n.01 | **Compatible-condicional**: la dirección es adecuada si carta significa naipe: el naipe forma parte de la baraja. No se aplica a carta como correspondencia o documento. |
| 16 | rel-wn-0318 | 25-02 casa → 24-04 cocina (`part_of`) | dwelling.n.01 | **No transferible: dirección invertida**. Si cocina es una habitación de la vivienda, cocina → casa es la dirección parte-todo; casa → cocina está invertida. |
| 17 | rel-wn-0336 | 25-02 casa → 34-02 familia (`narrower_than`) | house.n.06 | **Compatible-condicional, no confirmado**: solo podría sostenerse si casa se usa como hogar/unidad familiar o linaje. El sentido documentado de casa como construcción/vivienda no basta para transferir esta relación. |
| 18 | rel-wn-0375 | 75-01 cine → 36-02/81-01 teatro (`narrower_than`) | cinema.n.02 | **Compatible-condicional**: cine como sala de exhibición puede ser un tipo de teatro/establecimiento de espectáculos en una acepción amplia; cine como arte o industria no es un tipo de teatro. Debe desambiguarse el registro. |
| 19 | rel-wn-0384 | 52-02 coche → 65-04 ventana (`part_of`) | car.n.01 | **No transferible: dirección invertida**. Si se refiere a coche automóvil, la ventana es parte del coche, no al revés. |
| 20 | rel-wn-0388 | 52-02 coche → 72-01 ferrocarril (`part_of`) | car.n.02 | **Compatible-condicional**: coche puede significar vagón ferroviario, que sí es parte de un tren; la entrada charadera coche está descrita como vehículo y no confirma por sí sola el sentido ferroviario. |
| 21 | rel-wn-0398 | 24-04 cocina → 65-02 comida (`narrower_than`) | board.n.04 | **No transferible con el sentido documentado**: cocina como espacio o actividad culinaria no es una clase de comida. El synset parece activar un sentido distinto de «board». |
| 22 | rel-wn-0403 | 24-04 cocina → 25-02 casa (`part_of`) | kitchen.n.01 | **Compatible-condicional**: si cocina significa habitación destinada a preparar alimentos y casa significa vivienda, la cocina es parte de la casa. Es relación conceptual ordinaria, pero falta evidencia de que la charada la use como enlace propio. |
| 23 | rel-wn-0417 | 77-03 colegio → 31-02 escuela (`narrower_than`) | grade_school.n.01 | **Pendiente / relación jerárquica inconsistente**: colegio podría ser un tipo de escuela en ciertos usos, pero el mismo synset también origina el enlace inverso escuela → colegio (n.º 27). No se puede aceptar simultáneamente una jerarquía en ambas direcciones. |
| 24 | rel-wn-0466 | 92-03 Cuba → 09-04/48-04 cubo (`narrower_than`) | cannikin.n.01 | **No transferible: colisión de forma/sentido**. Cuba en el corpus es nombre geográfico; el synset indicado corresponde a un recipiente pequeño. No es relación geográfica ni semántica entre el país y cubo. |
| 25 | rel-wn-0515 | 53-04 diamante → 06-02 carta (`narrower_than`) | diamond.n.04 | **No transferible con el sentido documentado**: diamante en la entrada se describe como gema/mineral; el enlace parece depender del sentido de diamante como palo o símbolo de naipes. No aplicar sin evidencia de ese uso. |
| 26 | rel-wn-0521 | 10-05/38-01 dinero → 49-02 riqueza (`narrower_than`) | money.n.02 | **Compatible-condicional**: dinero y riqueza están relacionados, pero no son idénticos ni siempre guardan una relación simple de clase-subclase. Puede ser relación conceptual o instrumental; el predicado requiere confirmación de la glosa. |
| 27 | rel-wn-0571 | 31-02 escuela → 77-03 colegio (`narrower_than`) | grade_school.n.01 | **Pendiente / relación jerárquica inconsistente**: contradice la dirección del enlace n.º 23. Hasta verificar los synsets y los sentidos locales, ambos enlaces quedan sin validar como jerarquía. |
| 28 | rel-wn-0583 | 63-03 espada → 06-02 carta (`narrower_than`) | spade.n.01 | **No transferible con el sentido documentado**: espada en la entrada es el objeto histórico; el synset parece corresponder al palo de naipes «spades». No convertir el objeto en una carta por semejanza de nombre. |
| 29 | rel-wn-0626 | 34-02 familia → 40-02 sangre (`narrower_than`) | family.n.04 | **No transferible como hiponimia**: familia puede definirse por parentesco o ascendencia, pero sangre es un término fisiológico y también una metáfora de parentesco. No es un hiperónimo de familia en el sentido documentado. |
| 30 | rel-wn-0640 | 72-01 ferrocarril → 52-02 coche (`part_of`) | train.n.01 | **No transferible: dirección invertida**. El coche/vagón puede ser parte del tren; el ferrocarril como sistema o tren no es parte de un coche. |
| 31 | rel-wn-0650 | 87-02 fuego → 22-03 chimenea (`narrower_than`) | fire.n.04 | **No transferible con los sentidos documentados**: fuego como combustión no es una clase de chimenea. La relación confunde el fenómeno con la estructura que puede contenerlo. |
| 32 | rel-wn-0698 | 46-03 hambre → 78-04 apetito (`narrower_than`) | stomach.n.04 | **Pendiente de glosa / no confirmada como hiponimia**: hambre y apetito son estados/deseos relacionados, pero no equivalen automáticamente a una relación de clase-subclase. El synset debe verificarse antes de asignar predicado. |
| 33 | rel-wn-0715 | 02-02 hombre → 18-04 palma (`part_of`) | homo.n.02 | **No transferible: sentido y dirección incompatibles**. Hombre no es parte de palma. Además, palma en la entrada está documentada como planta/palmera y asociación cultural-religiosa, no como parte anatómica de la mano. |
| 34 | rel-wn-0741 | 46-02 humo → 23-01 vapor (`narrower_than`) | smoke.n.02 | **Compatible solo como proximidad física condicional, no como relación charadera confirmada**: humo y vapor son fenómenos/materiales distintos. La relación de inclusión requiere glosa y delimitación física exacta; no son sinónimos. |
| 35 | rel-wn-0743 | 16-04 incendio → 87-02 fuego (`narrower_than`) | conflagration.n.01 | **Compatible-condicional**: incendio es un acontecimiento de fuego no controlado y puede entenderse como una clase de fuego/incendio de gran intensidad. Se necesita confirmar la dirección y el sentido del synset; no es una asociación cultural de la charada por sí sola. |
| 36 | rel-wn-0817 | 05-02 mar → 89-02 agua (`narrower_than`) | sea.n.01 | **Compatible-condicional**: el mar es una gran extensión de agua salada; la relación conceptual de inclusión es plausible. No demuestra que la charada use el par como relación propia. |
| 37 | rel-wn-0819 | 03-01 marinero → 04-06 militar (`narrower_than`) | bluejacket.n.01 | **Compatible-condicional**: un marinero de una armada puede pertenecer a fuerzas militares; marinero también puede ser trabajador civil del mar. La entrada no limita el término a personal naval militar. |
| 38 | rel-wn-0822 | 14-02/62-01 matrimonio → 34-02 familia (`narrower_than`) | couple.n.02 | **Compatible-condicional**: matrimonio puede referirse a una pareja unida y relacionarse con familia, pero pareja y familia no son categorías equivalentes. Debe precisarse el sentido de cada registro. |
| 39 | rel-wn-0831 | 08-04 mesa → 65-02 comida (`narrower_than`) | board.n.04 | **No transferible con el sentido documentado**: mesa es mueble; comida es alimento. El synset parece activar «board» como manutención/comidas, no como mesa física. |
| 40 | rel-wn-0842 | 34-01 mono → 53-02 prenda (`narrower_than`) | jump_suit.n.01 | **No transferible con el sentido documentado**: el bloque A.1 adjudica mono como primate. El synset indicado corresponde a una prenda de una sola pieza. Es una colisión polisémica. |
| 41 | rel-wn-0847 | 34-01 mono → 16-03 vestido (`narrower_than`) | jump_suit.n.01 | **No transferible con el sentido documentado**: mismo conflicto del n.º 40; mono como animal no es vestido. Además, el mono/prenda no es necesariamente un vestido. |
| 42 | rel-wn-0850 | 82-04 muelle → 74-05 tarima (`narrower_than`) | pier.n.01 | **No transferible con los sentidos documentados**: muelle como estructura de embarque o pieza mecánica no es una tarima/escenario. La semejanza de plataforma no establece hiponimia. |
| 43 | rel-wn-0876 | 34-03 negro → 02-02 hombre (`narrower_than`) | black_man.n.01 | **Compatible-condicional y sensible al contexto**: solo si negro designa a una persona y no un color u otro sentido. La entrada es polisémica; no se adjudica una lectura racial sin evidencia contextual concreta. |
| 44 | rel-wn-0917 | 35-02 novia → 43-02 amigo (`narrower_than`) | girlfriend.n.01 | **Compatible-condicional, con desajuste de género/relación**: novia puede designar pareja romántica o prometida; amigo puede ser persona amiga sin relación romántica. No son categorías equivalentes. |
| 45 | rel-wn-0919 | 35-02 novia → 20-06 mujer (`narrower_than`) | girlfriend.n.02 | **Compatible-condicional**: si novia se usa como mujer vinculada afectivamente, puede ser una subclase de mujer; el sentido de novia como prometida/pareja debe verificarse. |
| 46 | rel-wn-0928 | 78-01 obispo → 40-01 cura (`narrower_than`) | bishop.n.01 | **Compatible-condicional**: obispo es una autoridad de la jerarquía cristiana y puede situarse dentro de la categoría general de clérigo/sacerdote, según tradición. «Cura» puede tener otros sentidos regionales. |
| 47 | rel-wn-0939 | 18-04 palma → 50-06 árbol (`narrower_than`) | palm.n.03 | **Compatible-condicional con apoyo en la glosa del bloque**: palma está documentada como planta/palmera; una palmera es un tipo de árbol. La asociación cultural-religiosa atribuida a Changó permanece separada y no se deriva de WordNet. |
| 48 | rel-wn-0942 | 18-04 palma → 02-02 hombre (`part_of`) | hand.n.01 | **No transferible con el sentido documentado**: el synset corresponde a la palma de la mano; la entrada palma está documentada como planta/palmera. Es una colisión polisémica, no una parte del cuerpo humano. |
| 49 | rel-wn-0956 | 10-02 paseo → 37-04 carretera (`narrower_than`) | drive.n.11 | **No transferible con la evidencia actual**: paseo puede ser acción de pasear o espacio público/avenida; carretera es vía para vehículos. El vínculo requiere un sentido específico no demostrado por la entrada. |
| 50 | rel-wn-0961 | 10-02 paseo → 12-02 viaje (`narrower_than`) | walk.n.04 | **Compatible-condicional**: paseo como caminata o excursión puede ser una modalidad de desplazamiento/viaje; paseo como espacio público no lo es. El sentido debe fijarse antes de aceptar la relación. |
| 51 | rel-wn-1020 | 28-03 político → 67-02 autoridad (`narrower_than`) | politician.n.02 | **No transferible como jerarquía general**: político es una persona que participa en política; autoridad puede ser poder, institución o persona que lo ejerce. No todo político es autoridad. |
| 52 | rel-wn-1041 | 45-02 presidente → 67-02 autoridad (`narrower_than`) | presiding_officer.n.01 | **Compatible-condicional**: presidente puede ser persona que preside una institución y ejercer autoridad; no todos los sentidos de presidente se limitan a autoridad pública. Confirmar el sentido de autoridad usado como objeto. |
| 53 | rel-wn-1055 | 43-04/57-04 puerta → 04-02 boca (`narrower_than`) | doorway.n.01 | **No transferible con los sentidos documentados**: puerta como acceso/abertura no es una subclase de boca. La analogía entre aberturas no equivale a hiponimia. |
| 54 | rel-wn-1071 | 56-01 reina → 33-02 baraja (`part_of`) | queen.n.07 | **Compatible-condicional**: la dirección puede ser correcta si reina significa carta de la baraja; no se aplica a reina como soberana. La entrada debe desambiguarse antes de conservar el enlace. |
| 55 | rel-wn-1123 | 47-05 rosa → 65-04 ventana (`narrower_than`) | rose_window.n.01 | **No transferible con el sentido documentado**: rosa como flor/color no es una ventana. El synset parece activar «rose window», una acepción arquitectónica distinta. |
| 56 | rel-wn-1140 | 98-03 santo → 00-02 Dios (`narrower_than`) | saint.n.01 | **No transferible como hiponimia**: santo designa una persona reconocida como sagrada dentro de una tradición; Dios designa una deidad. Una persona santa no es un tipo de Dios. |
| 57 | rel-wn-1165 | 01-02/25-03 sol → 22-02/45-05 estrella (`narrower_than`) | sun.n.04 | **Compatible-condicional con correspondencia léxica fuerte**: el Sol es una estrella en sentido astronómico. Esta relación no debe confundirse con usos figurados de sol o estrella ni elevarse automáticamente a asociación cultural de la charada. |
| 58 | rel-wn-1233 | 44-04 temporal → 75-03 viento (`narrower_than`) | gale.n.01 | **No transferible con el sentido documentado**: temporal se registra como fenómeno meteorológico/tormenta; viento es movimiento del aire. Un temporal puede incluir viento fuerte, pero no es simplemente un tipo de viento. |
| 59 | rel-wn-1241 | 49-05 tesoro → 10-05/38-01 dinero (`narrower_than`) | treasury.n.01 | **No transferible con el sentido documentado**: tesoro como conjunto de bienes valiosos no equivale a «treasury» como institución/departamento o lugar de custodia. El synset requiere revisión; no se acepta el enlace automático. |
| 60 | rel-wn-1245 | 49-05 tesoro → 49-02 riqueza (`narrower_than`) | treasure.n.01 | **Compatible-condicional**: tesoro como conjunto de bienes valiosos puede relacionarse con riqueza; no es necesariamente una subclase de riqueza en todos los usos. Relación conceptual posible, no charadera confirmada. |
| 61 | rel-wn-1286 | 16-01 toro → 02-02 hombre (`narrower_than`) | bull.n.02 | **No transferible con el sentido documentado**: toro en la entrada designa al animal bovino; el synset parece activar una acepción figurada/personificada de «bull». No se aplica al animal. |
| 62 | rel-wn-1296 | 45-03 traje → 53-02 prenda (`narrower_than`) | suit.n.01 | **Compatible-condicional**: traje como conjunto de prendas es una clase de indumentaria/prenda. Debe aclararse si prenda significa pieza individual o categoría general de vestir. |
| 63 | rel-wn-1299 | 45-03 traje → 16-03 vestido (`narrower_than`) | gown.n.01 | **No transferible con el sentido documentado**: traje se define como conjunto de prendas; vestido es una prenda concreta. El synset de gown no justifica tratar traje como vestido. |
| 64 | rel-wn-1311 | 65-05 trueno → 01-01 caballo (`narrower_than`) | big_h.n.01 | **No transferible: colisión de sentido**. Trueno es fenómeno sonoro atmosférico; caballo es animal. El identificador parece corresponder a un nombre propio/apodo equino, no al fenómeno meteorológico. |
| 65 | rel-wn-1322 | 23-01 vapor → 23-04 barco (`narrower_than`) | steamboat.n.01 | **Compatible-condicional**: «vapor» puede usarse metonímicamente para una embarcación de vapor, y esta sería un tipo de barco. La entrada vapor también puede significar gas/vapor; no transferir sin fijar la acepción. |
| 66 | rel-wn-1331 | 04-05 vela → 62-03 lámpara (`narrower_than`) | candle.n.01 | **Compatible-condicional**: si vela significa candela/cirio para iluminación, existe proximidad funcional con lámpara; la relación taxonómica exacta debe confirmarse en el glosario. No se aplica al sentido de vela de embarcación. |
| 67 | rel-wn-1343 | 65-04 ventana → 19-05 armadura (`narrower_than`) | window.n.01 | **No transferible con el sentido documentado**: ventana como abertura/elemento arquitectónico no es una clase de armadura. El enlace parece depender de una acepción de «frame» o estructura que no está acreditada en armadura. |
| 68 | rel-wn-1349 | 65-04 ventana → 00-01 automóvil (`part_of`) | window.n.02 | **Compatible-condicional**: ventana de vehículo como parte de automóvil; la dirección es adecuada. Debe confirmarse que la entrada ventana se refiere a ese sentido y no solo a abertura arquitectónica. |
| 69 | rel-wn-1350 | 65-04 ventana → 38-02 carro (`part_of`) | window.n.02 | **Compatible-condicional**: ventana como parte de carro/vehículo; dirección adecuada si carro significa automóvil. |
| 70 | rel-wn-1351 | 65-04 ventana → 52-02 coche (`part_of`) | window.n.02 | **Compatible-condicional**: ventana como parte de coche automóvil; si coche significa vagón ferroviario, debe usarse el sentido correspondiente y no el de automóvil. |
| 71 | rel-wn-1383 | 90-01 viejo → 02-02 hombre (`narrower_than`) | old_boy.n.01 | **Compatible-condicional**: viejo como hombre de edad avanzada puede ser una subclase de hombre; «viejo» también es adjetivo de antigüedad y puede tener otros usos. El contexto charadero no basta para fijar el sentido. |
| 72 | rel-wn-1405 | 15-02 visita → 53-03/83-01 tragedia (`narrower_than`) | visitation.n.02 | **No transferible con el sentido documentado**: visita se define como acto de visitar o llegada de alguien al hogar; tragedia como acontecimiento grave o género dramático. El synset puede corresponder a una acepción distinta de «visitation» y no se aplica a visita sin glosa y contexto explícitos. |

## 5. Resultado cuantitativo de esta pasada

La lectura correcta de la fuente y la curaduría reproduce **72 enlaces**, no 73. Durante el control se detectó un registro adicional `rel-wn-1248` (`timbre → canon`) que no pertenece a los 72 porque el objeto `canon` no coincide con `cañón`. La normalización que elimina la distinción entre `n` y `ñ` lo habría incorporado erróneamente; queda expresamente excluido.

En esta pasada:
- 72/72 enlaces recibieron evaluación individual.
- Recuento corregido de estados: 32 compatibles-condicionales (incluye un caso de proximidad que no es hiponimia confirmada), 37 no transferibles y 3 pendientes de glosa primaria.
- Se identificaron enlaces con dirección invertida, sentidos polisémicos incompatibles y relaciones de hiponimia dudosas.
- Los enlaces marcados compatible-condicional no quedan confirmados como relaciones propias de la charada.
- Ninguna relación se promovió a confirmada cultural o narrativamente.
- No se modificaron el corpus ni la curaduría automática.

## 6. Condición para cerrar la adjudicación WordNet

Para pasar de esta evaluación preliminar a una adjudicación documental definitiva se necesita añadir, para cada uno de los synsets distintos:
1. Glosa original de WordNet 3.0.
2. Lista de lemas originales del synset.
3. Relación original y dirección exacta entre los synsets.
4. Identificador estable de origen o desplazamiento del synset en la distribución 3.0.
5. Justificación de por qué la acepción coincide —o no— con el sentido charadero del registro concreto.

No se aceptará el campo `excerpt` de plantilla como evidencia primaria. Si el glosario contradice la evaluación preliminar, se corregirá el estado dejando constancia del motivo y de la versión anterior.

## 7. Decisiones que quedan fijadas

- Las repeticiones textuales del corpus se conservan sin cambios.
- No se importan automáticamente sinonimias, hiperonimias ni meronimias.
- Una relación general de diccionario no se convierte en relación charadera sin evidencia del uso.
- Una relación correcta en WordNet puede ser irrelevante para el sentido concreto de una entrada.
- Las relaciones parte-todo deben respetar la dirección; no se confunden meronimia y holonimia.
- La polisemia se resuelve por sentido, no por coincidencia ortográfica.
- Las relaciones culturales y narrativas siguen en una línea de investigación separada.
- «No adjudicado» no significa «no existe».

## 8. Límite respecto de la fase matemática

Este documento no formula ecuaciones, parámetros, trayectorias, puntuaciones ni ordenamientos. Tampoco produce predicciones ni selecciones de números. La investigación matemática posterior solo podrá abordar formulaciones abstractas, evaluación metodológica y propiedades de modelos, sin convertir el análisis en predicción de resultados de juegos de azar.

A.1 no se declara cerrada hasta completar la verificación primaria de los synsets y la documentación cultural/narrativa pendiente.


## 9. Referencias metodológicas primarias añadidas

- Princeton University, WordNet, **About WordNet**: define WordNet como una base léxica organizada en synsets de sentidos concretos, con glosas y relaciones semánticas; distingue la relación super-subordinada y la meronimia. https://wordnet.princeton.edu/
- Princeton University, **wndb(5WN)**: documenta los ficheros `index.pos` y `data.pos`, el formato de registro, los offsets de synset, los lemas, los punteros y la glosa de cada synset. https://wordnet.princeton.edu/documentation/wndb5wn
- Princeton University, **wninput(5WN)**: especifica cómo se definen synsets, glosas y punteros relacionales. https://wordnet.princeton.edu/documentation/wninput5wn

Estas fuentes confirman el estándar de identificación y lectura de WordNet, pero no sustituyen el cotejo de los 63 synsets concretos citados por la curaduría. La verificación primaria individual sigue abierta hasta incorporar, desde la distribución exacta 3.0, los lemas, glosas y punteros de cada synset. El identificador abreviado `lemma.pos.sense` no equivale por sí solo al offset numérico de `data.pos`.
