# H-SC — Comparación de representaciones matemáticas: grafo multicapa, hipergrafo y tensor relacional contextual

**Versión:** 0.1.0  
**Fecha:** 2026-12-14  
**Estado:** comparación conceptual y formal inicial completada; pruebas con el corpus pendientes.  
**Ámbito:** investigación matemática de las fases A–C; documento de comparación, no selección definitiva de modelo.  
**Fuente de trabajo:** desarrollo metodológico realizado en conversación y archivado aquí para preservar continuidad.  
**Restricción:** no modifica `source.json`, `curation.json` ni los registros de adjudicación A.1.

## 1. Pregunta de investigación

Determinar si tres estructuras —(i) grafo multicapa, (ii) hipergrafo de incidencia y (iii) tensor relacional contextual— pueden integrarse en una representación matemática común que:

1. conserve la identidad y el tipo de cada relación;
2. preserve las relaciones de dos elementos y las relaciones grupales de orden superior;
3. mantenga los contextos en los que una relación fue establecida;
4. evite duplicar una misma evidencia al convertirla entre estructuras;
5. permita construir variables y parámetros para B sin contar dos veces la misma información;
6. permita definir y comparar trayectorias dinámicas para C;
7. distinga datos observados, relaciones derivadas, hipótesis y valores desconocidos.

La pregunta no presupone que las tres estructuras deban fusionarse en un único objeto matricial. La integración puede consistir en una representación común con vistas matemáticas diferentes.

## 2. Convenciones y unidades de información

Sea (V) el conjunto de unidades o conceptos del corpus. No se debe asumir que cada cadena textual equivale siempre a un único concepto: una expresión puede tener sentidos distintos según el contexto, y una correspondencia de charada no es necesariamente una relación lingüística.

Cada relación documentada debe tener una identidad persistente. Como mínimo, una instancia relacional requiere:

[
ho=(id_ho,S_ho,	au_ho,kappa_ho,pi_ho,sigma_ho)
]

donde:

- (id_ho): identificador único de la relación;
- (S_hosubseteq V): participantes de la relación;
- (	au_ho): tipo de relación (identidad charadera, equivalencia contextual, funcional, cultural-religiosa, lingüística u otro tipo adjudicado);
- (kappa_ho): contexto o conjunto de contextos;
- (pi_ho): procedencia/evidencia (por ejemplo, curaduría autoral, fuente externa verificable o decisión analítica);
- (sigma_ho): estado epistemológico (documentada, derivada, hipótesis, desconocida, descartada con fundamento).

La tupla es una propuesta de esquema formal para comparar representaciones; no declara que todas las relaciones del corpus ya estén adjudicadas.

### 2.1 Estados que no deben confundirse

- **Presente/documentado:** existe una relación con procedencia identificable.
- **Ausente/adjudicado:** se examinó el caso y se decidió que esa relación no existe bajo el criterio aplicado.
- **Desconocido/no adjudicado:** no hay decisión suficiente.

Un valor desconocido no se codifica como cero. La ausencia de evidencia no es evidencia de ausencia.

## 3. Estructura I: grafo multicapa

Un grafo multicapa puede expresarse como:

[
G=(V,E,mathcal T,mathcal K)
]

donde (E) contiene relaciones binarias y cada arista se etiqueta por tipo (	au) y contexto (kappa). Para cada capa (r), se define una matriz de adyacencia:

[
A^{(r,kappa)}in{0,1}^{n	imes n}
]

La matriz binaria es suficiente solo si no se necesita distinguir múltiples instancias paralelas con la misma pareja de nodos. Si se requiere identidad, procedencia o multiplicidad, la matriz debe ser una vista derivada del registro de relaciones, no el único almacenamiento de la evidencia.

### 3.1 Normalización

Para una matriz simétrica no negativa (A), con (D_{ii}=sum_j A_{ij}), pueden compararse:

**Normalización simétrica:**

[
S=D^{-1/2}AD^{-1/2}
]

En grafos no dirigidos, simétricos y no negativos, esta transformación controla parcialmente la dominancia de nodos de alto grado. Los nodos aislados requieren una convención explícita, por ejemplo contribución nula.

**Normalización por filas:**

[
P=D^{-1}A
]

En nodos con grado positivo, cada fila suma uno. Es interpretable como transición local, pero generalmente no es simétrica y no conserva la misma geometría espectral que (S).

**Forma sin normalizar:**

[
X_0=F+sum_ralpha_r A^{(r)}F
]

Es sencilla, pero puede favorecer capas o nodos de alta conectividad. Los coeficientes (alpha_r) deben estimarse o someterse a análisis de sensibilidad; no deben elegirse para producir un resultado deseado.

### 3.2 Ventajas y límites

**Ventajas:** estructura intuitiva; inspección y visualización; operadores de difusión y Laplacianos; separación de tipos mediante capas.

**Límites:** una arista representa una relación binaria; expandir un grupo a pares puede perder la identidad del grupo original; una matriz agregada puede ocultar contextos, procedencia y relaciones paralelas.

## 4. Estructura II: hipergrafo de incidencia

Un hipergrafo se define como:

[
H=(V,mathcal E)
]

donde cada hiperarista (einmathcal E) puede conectar dos o más vértices. La matriz de incidencia es:

[
Bin{0,1}^{n	imes m},qquad
B_{ie}=1 iff v_iin e
]

La columna identifica una hiperarista concreta y conserva qué conjunto de participantes pertenece a ella.

### 4.1 Pérdida al convertir hiperaristas en pares

La hiperarista ({A,B,C}) puede convertirse en un triángulo de aristas. Pero ese triángulo también puede proceder de tres relaciones binarias independientes ({A,B}), ({A,C}), ({B,C}). Por tanto, la proyección a pares no es inyectiva: distintas estructuras de hipergrafo pueden producir el mismo grafo.

Una proyección ponderada posible es:

[
A_{mathrm{pair}}=BWB^T-operatorname{diag}(BWB^T)
]

donde (W) pondera hiperaristas. Esta operación es útil como vista derivada, pero no reemplaza la incidencia original.

### 4.2 Operadores normalizados

Sean (D_v) la matriz diagonal de grados de vértices y (D_e) la matriz diagonal de tamaños/grados de hiperaristas, con las convenciones correspondientes para pesos y cardinalidades. Una forma de operador normalizado es:

[
Theta=D_v^{-1/2}BWD_e^{-1}B^TD_v^{-1/2}
]

y una forma de transición por filas:

[
P_H=D_v^{-1}BWD_e^{-1}B^T
]

Estas expresiones deben implementarse con convenciones explícitas para vértices o hiperaristas aislados y para hiperaristas de tamaño uno, si se admiten.

### 4.3 Ventajas y límites

**Ventajas:** conserva grupos como unidades relacionales; evita reducir de entrada una relación n-aria a una colección de pares; permite operadores de difusión de orden superior.

**Límites:** requiere justificar qué constituye una relación grupal; puede ser más difícil de interpretar; si se construye una hiperarista solo porque varias expresiones aparecen bajo un mismo número, se confunde coaparición con relación. La coaparición por sí sola no autoriza una hiperarista.

## 5. Estructura III: tensor relacional contextual

Un tensor puede conservar dimensiones explícitas para participantes, tipo de relación y contexto. Una codificación orientada a pares es:

[
mathcal Tinmathbb R^{n	imes n	imes m	imes c}
]

donde las dimensiones representan nodo de origen, nodo de destino, tipo relacional y contexto. Si las relaciones son dirigidas, el orden de los dos primeros ejes importa; si son no dirigidas, la simetría debe imponerse o documentarse.

Para preservar relaciones grupales, se requiere además una codificación de incidencia tensorial, por ejemplo:

[
mathcal Hin{0,1}^{n	imes q	imes m	imes c}
]

donde (q) indexa instancias de hiperaristas y cada columna/incidencia conserva participantes, tipo y contexto. La forma concreta puede variar; lo importante es no confundir un tensor de pares con una representación genuinamente n-aria.

### 5.1 Descomposición tensorial

**CP/PARAFAC:**

[
mathcal Tapproxsum_{k=1}^{R}lambda_k,
a_kcirc b_kcirc c_kcirc d_k
]

Representa el tensor como suma de productos externos de factores. La elección de rango (R) afecta la complejidad; la solución puede no ser única bajo determinadas condiciones y una aproximación de bajo rango puede atenuar relaciones raras.

**Tucker:**

[
mathcal Tapproxmathcal G
	imes_1 U_1	imes_2 U_2	imes_3 U_3	imes_4 U_4
]

Permite rangos diferenciados por dimensión y un núcleo (mathcal G) que representa interacciones entre factores. Ofrece flexibilidad, pero aumenta la complejidad de interpretación y selección de rangos.

Ninguna descomposición debe interpretarse automáticamente como descubrimiento de una relación cultural o lingüística. Los factores latentes son patrones matemáticos que requieren interpretación independiente y validación.

### 5.2 Matricización y agregación

La matricización puede ser reversible si se conservan el orden de los ejes, sus etiquetas y el mapeo de índices. Si se eliminan las etiquetas de tipo o contexto, la recuperación de identidad puede ser imposible.

La suma de contextos:

[
T_{mathrm{total}}=sum_{kappa}T_{kappa}
]

puede ocultar qué contexto originó cada valor. Por ello, la agregación debe ser una vista analítica, nunca la única copia de los datos.

### 5.3 Ventajas y límites

**Ventajas:** representación conjunta de participantes, tipos y contextos; análisis de patrones multivariados; posibilidad de descomposición y reducción dimensional.

**Límites:** alto costo de almacenamiento/cómputo en representaciones dispersas mal implementadas; selección de rango y estabilidad; pérdida de interpretación al colapsar ejes; un tensor de relaciones por pares no conserva por sí solo la identidad de hiperaristas n-arias.

## 6. ¿Puede existir una representación común?

### 6.1 Criterio de integración

La integración es viable conceptualmente si las tres estructuras se derivan de un mismo conjunto canónico de instancias relacionales, sin convertir las vistas derivadas en nuevas observaciones independientes.

Se propone evaluar una arquitectura de tres niveles:

1. **Registro canónico de relaciones:** conjunto de instancias (mathcal R={ho_1,ldots,ho_s}), con ID persistente, participantes, tipo, contexto, procedencia, estado y aridad.
2. **Representación estructural:** grafo multicapa para las relaciones binarias; hipergrafo de incidencia para las relaciones grupales; ambas vistas conservan el mismo ID de origen.
3. **Representación tensorial:** codificación numérica contextual derivada del registro canónico, con mapeos explícitos entre cada coordenada tensorial y las instancias relacionales de origen.

En forma esquemática:

[
mathfrak R=(mathcal R,Phi_G,Phi_H,Phi_T)
]

donde (Phi_G,Phi_H,Phi_T) son transformaciones/vistas documentadas. La estructura común no es la suma de tres matrices; es el registro tipado que permite reconstruir cada vista y rastrear su procedencia.

### 6.2 Condiciones para no duplicar información

- Cada instancia de relación tiene un único ID canónico.
- Toda arista, hiperarista o entrada tensorial derivada conserva una referencia al ID de origen.
- Una proyección de una hiperarista a pares se etiqueta como **derivada**, no como nuevas relaciones observadas.
- Si una misma relación aparece en más de una vista, no se suma dos veces al calcular parámetros o puntuaciones.
- Las relaciones con participantes iguales pero tipos o contextos distintos mantienen IDs distintos.
- Las relaciones con la misma etiqueta superficial pero distinta procedencia no se fusionan sin regla explícita.
- Las relaciones desconocidas no se codifican como ceros.
- Toda agregación debe ser reversible o declarar formalmente qué información pierde.

### 6.3 Condiciones para preservar la identidad relacional

La identidad no se reduce a los nodos participantes. Debe conservarse al menos la combinación de participantes, tipo, contexto, procedencia y estado. Por ejemplo, una asociación cultural-religiosa y una relación lingüística entre los mismos dos términos no son la misma relación.

La equivalencia entre dos registros relacionales solo puede establecerse mediante una regla de adjudicación explícita. La coincidencia de extremos no basta.

### 6.4 Posibles diseños a comparar

**Diseño A — Tres estructuras independientes, con referencias cruzadas.** Máxima separación; integración analítica posterior. Reduce el riesgo de fusión prematura, pero aumenta el trabajo de sincronización.

**Diseño B — Registro canónico tipado con tres vistas derivadas.** Mantiene una sola fuente de verdad y permite construir grafo, hipergrafo y tensor según la pregunta. Es el candidato conceptual más directo para evitar duplicación, pero depende de un esquema relacional robusto y de transformaciones auditables.

**Diseño C — Tensor unificado como almacenamiento principal.** Puede codificar varias dimensiones, pero corre el riesgo de volver opaca la identidad de hiperaristas y de confundir datos observados con proyecciones. Solo sería admisible si el tensor retiene índices, IDs, aridad y procedencia sin pérdida.

**Diseño D — Complejo relacional tipado/híbrido.** Conserva simultáneamente entidades, relaciones binarias, hiperaristas, contextos y sus mapas. Es expresivo, pero más complejo de implementar y validar.

Ningún diseño queda seleccionado en esta versión.

## 7. Compatibilidad con B: construcción de parámetros

La fase B deberá estudiar si las variables y parámetros pueden derivarse de cada representación sin contar dos veces la misma evidencia. Una familia de comparación inicial es:

[
	heta=	heta_0+
B_Gphi_G(G)+
B_Hphi_H(H)+
B_Tphi_T(mathcal T)
]

Esta expresión es solo una plantilla para comparar familias de variables. No presupone que las tres contribuciones sean independientes ni que deban sumarse.

Se deben comparar al menos:

- **B0:** parámetros base sin información relacional;
- **B1:** características derivadas de capas del grafo;
- **B2:** características derivadas de incidencia/participación en hiperaristas;
- **B3:** características derivadas del tensor contextual;
- **B4:** combinación de vistas con control de duplicación por ID de relación;
- **B5:** esquema canónico tipado que estima parámetros directamente desde (mathcal R), sin sumar vistas redundantes.

Para cada diseño se deben documentar identificabilidad, escala, sensibilidad a pesos, colinealidad, redundancia, datos faltantes y capacidad de explicar qué evidencia contribuyó a cada parámetro.

## 8. Compatibilidad con C: trayectorias dinámicas

Las representaciones pueden inducir operadores dinámicos distintos. Ejemplos que deben compararse, no adoptarse anticipadamente:

**Operador de grafo:**

[
rac{dX}{dt}=-kappa L_GX,qquad L_G=D-A
]

**Operador hipergrafal:**

[
rac{dX}{dt}=-kappa L_HX,qquad L_H=I-Theta
]

**Operadores por tipo y contexto:**

[
rac{dX}{dt}=-sum_{r,kappa}kappa_{rkappa}
L_{rkappa}X
]

**Interacciones de orden superior:**

[
rac{dX_i}{dt}=f_i(X,	heta)+
sum_{j,k}mathcal K_{ijk}X_jX_k
]

Estas ecuaciones representan familias posibles. Antes de usarlas se deben estudiar dominio, unidades, condiciones iniciales, existencia/unicidad cuando corresponda, estabilidad, conservación, sensibilidad y significado de los parámetros. No se ha demostrado que ninguna describa el fenómeno investigado.

La trayectoria de C debe compararse con la estructura semántica y contextual de los candidatos sin asumir que proximidad matemática equivale a correspondencia cultural.

## 9. Protocolo de comparación y pruebas pendientes

Las pruebas con el corpus aún no se han ejecutado en el marco de esta comparación. Se propone el siguiente protocolo:

| ID | Prueba | Pregunta que debe resolver |
|---|---|---|
| A-T01 | Reconstrucción de grafo desde el registro canónico | ¿Se recuperan todas las relaciones binarias con tipo y procedencia? |
| A-T02 | Reconstrucción de hipergrafo | ¿Se conservan exactamente participantes y aridad de cada relación grupal? |
| A-T03 | Tensorización y des-tensorización | ¿Se recuperan IDs, tipos, contextos y valores sin pérdida? |
| A-T04 | Proyección hipergrafo→grafo | ¿Se cuantifica qué identidad grupal se pierde al proyectar? |
| A-T05 | Colisión de representaciones | ¿Pueden dos estructuras distintas producir la misma vista agregada? |
| A-T06 | Detección de doble conteo | ¿Una misma relación derivada aparece más de una vez en las variables de B? |
| A-T07 | Preservación contextual | ¿La agregación mezcla contextos diferentes? |
| A-T08 | Relaciones paralelas | ¿Se distinguen relaciones entre los mismos participantes con tipos/contextos distintos? |
| B-T01 | Comparación de variables | ¿Qué variables son redundantes o colineales entre vistas? |
| B-T02 | Sensibilidad de parámetros | ¿Cambian los parámetros al variar pesos y normalizaciones? |
| B-T03 | Ablación por estructura | ¿Qué aporta cada vista cuando las otras se mantienen constantes? |
| C-T01 | Comparación de operadores | ¿Las trayectorias inducidas por grafo e hipergrafo difieren de forma interpretable? |
| C-T02 | Estabilidad y sensibilidad | ¿Qué condiciones producen estabilidad, divergencia o sensibilidad excesiva? |
| C-T03 | Coherencia semántica | ¿La trayectoria conserva las distinciones de tipo y contexto adjudicadas? |

### Evidencia mínima para declarar una prueba completada

Cada prueba deberá incluir: versión de datos, código/commit, configuración, resultado reproducible, métricas, casos límite, pérdidas detectadas y conclusión acotada. Una demostración algebraica o ejemplo sintético no cuenta como prueba del corpus.

## 10. Orden de trabajo posterior

1. Formalizar el esquema canónico de instancias relacionales y su diccionario de tipos.
2. Definir reglas de aridad, dirección, simetría, contexto, procedencia y estado.
3. Especificar transformaciones reproducibles (Phi_G,Phi_H,Phi_T).
4. Diseñar pruebas sintéticas de reversibilidad, colisión y doble conteo.
5. Ejecutar las pruebas estructurales con el corpus, una vez que los datos y estados de A.1 estén suficientemente adjudicados.
6. Comparar familias de variables y parámetros de B.
7. Comparar familias de operadores y trayectorias de C.
8. Solo después evaluar qué representaciones pasan a validación empírica y bajo qué criterios.

## 11. Conclusión provisional

La integración conceptual es posible si se adopta una fuente canónica de instancias relacionales y se tratan el grafo, el hipergrafo y el tensor como representaciones o vistas con transformaciones explícitas. Esta solución ofrece una vía para evitar duplicación y conservar identidad, pero su viabilidad efectiva depende de que las transformaciones sean auditables y de que las pruebas demuestren reversibilidad donde se afirma que existe.

La conclusión es **provisional**: no se ha ejecutado la batería de pruebas con el corpus, no se ha elegido una representación definitiva y no se ha seleccionado una ecuación para B o C.

## 12. Registro de estado

- Comparación conceptual inicial entre grafo multicapa y normalizaciones: desarrollada en conversación.
- Comparación conceptual/formal entre grafo e hipergrafo: desarrollada en conversación.
- Comparación conceptual/formal entre hipergrafo y tensor relacional: desarrollada en conversación.
- Pregunta de integración común sin doble conteo ni pérdida de identidad: desarrollada en este documento.
- Pruebas sintéticas implementadas: pendientes.
- Pruebas con el corpus: pendientes.
- Selección de representación: no realizada.
- Selección de parámetros B: no realizada.
- Selección de dinámica C: no realizada.
