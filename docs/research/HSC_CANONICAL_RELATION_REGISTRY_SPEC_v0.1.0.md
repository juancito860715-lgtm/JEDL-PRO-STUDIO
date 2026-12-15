# H-SC — Especificación del registro canónico de instancias relacionales v0.1.0

**Fecha:** 2026-12-14  
**Estado:** esquema conceptual y estructural inicial; piloto con ejemplos explícitos; validación automatizada y pruebas del corpus pendientes.  
**Ámbito:** arquitectura común para grafo multicapa, hipergrafo de incidencia y tensor relacional contextual.  
**No modifica:** `source.json` ni `curation.json`.

## 1. Propósito

Definir una única fuente canónica de instancias relacionales desde la que puedan generarse tres vistas matemáticas —grafo, hipergrafo y tensor— sin duplicar observaciones ni perder identidad, participantes, tipo, contexto, procedencia o aridad.

El registro canónico es el origen de los datos relacionales. Las estructuras matemáticas son proyecciones reproducibles de ese registro, no tres fuentes independientes.

## 2. Unidad fundamental: instancia relacional

Una instancia relacional se identifica mediante un ID persistente y representa una afirmación relacional específica. Su identidad no se reduce a la pareja de participantes.

Formalmente:

[
ho=(id_ho,P_ho,	au_ho,kappa_ho,pi_ho,a_ho,d_ho,s_ho)
]

donde:

- (id_ho): identificador único e inmutable de la instancia;
- (P_ho): conjunto ordenado de participantes con roles;
- (	au_ho): tipo de relación;
- (kappa_ho): uno o varios contextos;
- (pi_ho): procedencia y evidencia;
- (a_ho=|P_ho|): aridad, igual al número de participantes;
- (d_ho): direccionalidad;
- (s_ho): estado epistemológico.

Dos instancias pueden tener los mismos participantes y seguir siendo diferentes si cambia el tipo, contexto, procedencia o fundamento. No se fusionan por compartir extremos.

### 2.1 Identificadores

- Los registros de origen conservan su ID original, por ejemplo `entry:04-03`.
- Los conceptos o referentes no presentes como entradas reciben IDs propios, por ejemplo `concept:obba`.
- Cada instancia relacional recibe un ID único, por ejemplo `HSC-R-0001`.
- Los IDs no se reutilizan ni se regeneran al cambiar etiquetas o vistas.
- Las etiquetas visibles no son claves primarias; pueden corregirse sin alterar la identidad del registro.

### 2.2 Participantes y roles

Cada participante contiene una referencia a una entidad y un rol dentro de la relación. Ejemplos:

- `source_expression`: expresión charadera de origen;
- `assigned_referent`: referente al que se asigna una correspondencia;
- `record_a` y `record_b`: registros comparados en una identidad de correspondencia;
- `related_expression`: expresión funcionalmente relacionada;
- `contextual_referent`: referente que la expresión representa en un contexto concreto.

La aridad debe coincidir con el número de participantes. No se admite inferir participantes ausentes.

## 3. Tipos de relación y separación de dominios

El vocabulario inicial distingue, al menos:

- `identity_charadera`: dos registros conservan la misma expresión y correspondencia charadera;
- `cultural_religious_correspondence`: correspondencia cultural-religiosa atribuida dentro de la charada;
- `contextual_equivalence`: una expresión representa un referente dentro de un contexto delimitado;
- `functional_proximity`: dos expresiones comparten o solapan función/actividad sin ser necesariamente sinónimos;
- `linguistic_synonymy`, `linguistic_hypernymy`, `part_whole`, `agent_activity`, `object_function`, `attribute`, `opposition`, `narrative_association` y `other`.

Una correspondencia charadera no se etiqueta automáticamente como sinonimia. Una asociación cultural no se convierte automáticamente en causalidad, taxonomía o función ritual. La coaparición en un mismo número no crea una relación.

## 4. Contexto

El contexto es obligatorio. Si una relación pertenece al marco general de la charada común, se utiliza `charada_comun`. Si depende de un uso o situación concreta, se utiliza un identificador específico, por ejemplo:

- `context:taza_mierda`;
- `context:taza_bebida`;
- `context:camello_animal`;
- `context:camello_transporte`.

No se agregan contextos distintos en una única etiqueta genérica cuando esa agregación borra el sentido. Una relación puede pertenecer a más de un contexto, pero cada contexto debe quedar enumerado.

## 5. Procedencia y estado epistemológico

Cada instancia requiere una o más referencias de procedencia. La procedencia debe distinguir:

- curaduría directa del investigador;
- documento del expediente;
- fuente externa consultada y verificable;
- decisión analítica del equipo.

Estados epistemológicos iniciales:

- `documented_by_investigator`: afirmación explícita aportada por el investigador;
- `verified_external`: evidencia externa verificada con localizador;
- `analyst_hypothesis`: hipótesis analítica aún no confirmada;
- `unverified`: referencia incompleta o no comprobada;
- `excluded`: instancia descartada con justificación, conservada para trazabilidad.

Una relación automática de `curation.json` no se convierte en evidencia verificada solo por tener `status: approved`. Las entradas atribuidas a `WordNet-Auto` requieren revisión documental independiente antes de incorporarse como relaciones verificadas.

## 6. Aridad y representación

La aridad se calcula como el número de participantes de una instancia:

- aridad 2: relación binaria;
- aridad 3 o superior: relación n-aria, candidata a hiperarista;
- aridad 1 no se registra como relación; una propiedad de una entidad pertenece a un esquema de atributos separado.

No se crea una relación n-aria por el hecho de que varias expresiones aparezcan en el mismo número. Si el investigador indica que dos conceptos son coordinados e independientes, se conservan como dos entidades y no se crea una hiperarista entre ellas.

## 7. Generación de las tres representaciones

### 7.1 Grafo multicapa (G)

Cada instancia binaria genera una arista identificada por el mismo `relation_id`. La capa se determina por el tipo de relación y puede subdividirse por contexto. Se permiten aristas paralelas: dos relaciones con iguales extremos pero distinto tipo/contexto/procedencia no se colapsan.

Las instancias de aridad mayor que dos no se convierten automáticamente en aristas. Una proyección por pares, si se solicita, debe etiquetarse como derivada y conservar `derived_from_relation_id`; no cuenta como observación independiente.

### 7.2 Hipergrafo (H)

Cada instancia genera una hiperarista cuyo ID de origen es el mismo `relation_id`, y cuyos vértices son sus participantes. Una relación binaria es una hiperarista de tamaño dos; una relación n-aria mantiene todos sus participantes en una sola hiperarista.

La matriz de incidencia se deriva así:

[
B_{iho}=
egin{cases}
1,& 	ext{si la entidad }i	ext{ participa en }ho,\
0,& 	ext{en otro caso.}
end{cases}
]

No se crean hiperaristas por coaparición. El registro piloto actual contiene solo instancias binarias; por tanto, todavía no demuestra una relación n-aria de aridad mayor que dos.

### 7.3 Tensor relacional contextual (mathcal T)

Para las relaciones binarias puede generarse una vista dispersa indexada por:

[
(i,j,	au,kappa)
]

donde (i,j) son participantes, (	au) es el tipo y (kappa) el contexto. Cada coordenada conserva como carga útil el `relation_id` y la procedencia.

**Regla crítica:** no sumar ni colapsar registros con la misma coordenada si ello elimina IDs, multiplicidad o procedencia. Si se requiere una matriz/tensor numérico agregado para un modelo, se genera como vista derivada y se conserva un mapa reversible desde cada celda agregada hasta las instancias de origen.

Para relaciones n-arias se utiliza una vista tensorial de incidencia, con el índice de instancia relacional como dimensión propia, de forma que se conserven participantes, aridad, tipo y contexto. Un tensor de pares no sustituye esa representación.

## 8. Prevención del doble conteo

1. Una instancia primaria tiene un solo `relation_id`.
2. Grafo, hipergrafo y tensor referencian ese ID; no crean tres observaciones.
3. Las vistas derivadas no se suman entre sí como si fueran evidencia independiente.
4. La proyección de una hiperarista a pares conserva el ID de origen y se marca como derivada.
5. Las relaciones paralelas no se deduplican por coincidencia de participantes.
6. Una relación no se duplica por aparecer en varias capas de visualización.
7. Las variables de B deben declarar qué IDs de origen utilizan; una misma instancia no puede contribuir varias veces a una misma variable agregada salvo que el diseño estadístico justifique explícitamente ponderaciones distintas.

## 9. Datos desconocidos y excepciones

Los estados desconocidos o no verificados no se codifican como ausencia. Las cinco excepciones de A.1 —69-05 polvorín, 72-05 cetro, 77-01 Banderas, 94-03 leontina y 96-01 desafío— quedan fuera del registro piloto y de la generación de parámetros hasta satisfacer sus condiciones de incorporación en `HSC_A1_ADJUDICATION_REGISTER_v1.2.0.md`.

## 10. Piloto inicial y límites

El archivo `data/semantic-dictionary/relation_instances_v0.1.0.json` contiene instancias binarias explícitamente documentadas por el investigador: duplicaciones de correspondencia, proximidad funcional, correspondencias culturales y equivalencias contextuales.

Este piloto:

- no pretende enumerar todas las relaciones de las 438 entradas;
- no importa las 1.439 relaciones automáticas de `curation.json`;
- no convierte coapariciones en relaciones;
- no incluye las cinco excepciones controladas;
- no contiene aún una instancia n-aria con aridad mayor que dos;
- no ha sido sometido todavía a pruebas automatizadas ni a pruebas del corpus completo.

La ausencia actual de hiperaristas de aridad mayor que dos es un resultado del alcance del piloto, no una decisión de que las relaciones n-arias no existan.

## 11. Pruebas obligatorias antes de usarlo en B o C

- unicidad y estabilidad de IDs;
- aridad igual al número de participantes;
- existencia de todas las referencias a entidades y contextos;
- reconstrucción grafo→registro para las relaciones binarias;
- reconstrucción hipergrafo/incidencia→registro;
- reconstrucción tensor disperso→registro, conservando IDs y procedencia;
- detección de relaciones paralelas legítimas;
- comprobación de que ninguna proyección derivada se cuenta como evidencia primaria;
- prueba de que una misma instancia no se cuenta dos veces en B;
- exclusión efectiva de las cinco excepciones;
- preservación de contextos polisémicos.

Hasta completar estas pruebas, el registro es una base formal inicial y no una validación empírica del modelo.
