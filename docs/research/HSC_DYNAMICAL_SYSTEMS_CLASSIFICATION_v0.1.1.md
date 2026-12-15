# Investigación matemática general — Clasificación de los sistemas dinámicos

**Versión:** 0.1.1  
**Fecha:** 2026-12-15  
**Estado:** marco de clasificación inicial documentado; revisión exhaustiva, demostraciones desarrolladas y evaluación de cada subfamilia pendientes.  
**Alcance:** matemáticas generales y educación; no contiene ajuste de modelos a secuencias históricas ni procedimientos de pronóstico.  
**Repositorio:** `juancito860715-lgtm/JEDL-PRO-STUDIO`, rama `main`.

## 1. Propósito y regla metodológica

Este documento inicia una investigación matemática general de los sistemas dinámicos. Su objetivo es construir un mapa organizado de las principales clases, describir sus definiciones, propiedades y teoremas fundamentales, y establecer un protocolo verificable para evaluar cada metodología.

No se elige de antemano una ecuación, una familia ni una arquitectura. Las categorías siguientes son ejes de clasificación que pueden combinarse: un sistema puede ser, por ejemplo, continuo, autónomo, no lineal, determinista y de dimensión finita al mismo tiempo. Por ello, las tablas no deben interpretarse como particiones mutuamente excluyentes.

La clasificación es deliberadamente amplia, pero no se afirma que sea una lista matemáticamente exhaustiva de todos los sistemas dinámicos existentes. Nuevas clases se añadirán cuando exista fundamento matemático y bibliografía identificable.

## 2. Definición general

Un sistema dinámico es una regla matemática que describe la evolución de un estado a través de un parámetro temporal o de iteración.

En términos abstractos puede representarse mediante un espacio de estados (X) y una familia de transformaciones que llevan un estado inicial a estados posteriores.

### 2.1 Tiempo continuo

Una formulación ordinaria de dimensión finita es

[
\dot{x}(t)=f(t,x(t)),\qquad x(t_0)=x_0,
]

donde (x(t)\in\mathbb R^n), (f) determina la evolución y (x_0) es la condición inicial.

Si (f) no depende explícitamente de (t), el sistema es autónomo:

[
\dot{x}=f(x).
]

### 2.2 Tiempo discreto

Una formulación discreta es

[
x_{k+1}=F(k,x_k),\qquad x_0\in X.
]

Si (F) no depende explícitamente del índice (k), se tiene una iteración autónoma (x_{k+1}=F(x_k)).

### 2.3 Flujo y mapa

En tiempo continuo, cuando las soluciones existen y son únicas, pueden organizarse en un flujo (\varphi_t), sujeto a la propiedad de composición (\varphi_{t+s}=\varphi_t\circ\varphi_s) en los intervalos donde esté definido. En tiempo discreto, la evolución se representa mediante iteraciones (F^k). No debe confundirse un flujo continuo con un mapa discreto, aunque ciertos mapas pueden obtenerse mediante muestreo o secciones de una dinámica continua.

## 3. Ejes principales de clasificación

### 3.1 Según el tiempo

| Clase | Forma representativa | Rasgo |
|---|---|---|
| Continuo | (\dot{x}=f(t,x)) | El tiempo varía en un intervalo continuo. |
| Discreto | (x_{k+1}=F(k,x_k)) | La evolución se expresa por iteraciones. |
| Híbrido | combinación de flujos y saltos | Alterna evolución continua con cambios discretos o eventos. |

### 3.2 Según la dependencia temporal

| Clase | Definición |
|---|---|
| Autónomo | La ley de evolución no depende explícitamente del tiempo. |
| No autónomo | La ley depende explícitamente del tiempo o del índice. |
| Periódicamente forzado | La dependencia temporal tiene un período especificado. |
| Impulsivo o con saltos | El estado puede experimentar cambios en instantes o eventos definidos. |

### 3.3 Según la forma matemática

| Clase | Forma general | Observación |
|---|---|---|
| Lineal | (\dot{x}=A(t)x+b(t)) | La superposición se aplica al sistema homogéneo; el término (b) lo hace afín. |
| Afín | (\dot{x}=A(t)x+b(t)) | Combina una transformación lineal con un desplazamiento. |
| No lineal | (\dot{x}=f(t,x)) con (f) no lineal | No rige, en general, el principio de superposición. |
| Bilineal/multilineal | términos lineales en ciertos argumentos y productos entre variables | Requiere declarar qué variables o argumentos son lineales. |
| Algebraico-diferencial | ecuaciones diferenciales junto con restricciones algebraicas | La evolución está sujeta a restricciones. |

### 3.4 Según la incertidumbre

| Clase | Descripción |
|---|---|
| Determinista | El estado futuro queda determinado por el estado y la ley, mientras exista una solución única. |
| Estocástico | Incorpora variables aleatorias, procesos aleatorios o ruido. |
| Markoviano | La distribución del futuro condicionado al presente no depende adicionalmente del pasado, según la filtración y el estado definidos. |
| No Markoviano | La evolución depende de información histórica adicional o de memoria. |

La palabra «determinista» no garantiza por sí sola existencia global ni unicidad. Estas propiedades dependen de hipótesis matemáticas concretas.

### 3.5 Según la dimensión y el espacio de estados

- **Dimensión finita:** el estado pertenece, por ejemplo, a (\mathbb R^n).
- **Dimensión infinita:** el estado puede pertenecer a un espacio funcional, como un espacio de funciones.
- **Ecuaciones diferenciales parciales:** la evolución depende de variables temporales y espaciales; con frecuencia se estudian como sistemas en espacios funcionales.
- **Ecuaciones con retardo:** la evolución puede depender de un segmento de historia, no solo del valor instantáneo.
- **Sistemas sobre grafos o redes:** la estructura de interacción se codifica mediante nodos, aristas u objetos de orden superior; la definición del operador de evolución sigue siendo necesaria.

### 3.6 Según propiedades geométricas y físicas

| Clase | Criterio de estudio |
|---|---|
| Conservativo | Existe una o más cantidades conservadas bajo la evolución. |
| Disipativo | Alguna magnitud apropiada decrece o el sistema presenta contracción/atracción bajo hipótesis especificadas. |
| Reversible | La evolución admite una transformación inversa compatible con la dinámica. |
| Irreversible | No existe tal reversibilidad en el marco considerado. |
| Hamiltoniano | La dinámica tiene estructura simpléctica y forma hamiltoniana. |
| Gradiente | La evolución sigue un campo gradiente, con signo y métrica especificados. |
| Preservador de volumen | La evolución conserva una medida o volumen bajo condiciones determinadas. |

Estas etiquetas requieren definiciones precisas. Por ejemplo, «disipativo» no significa simplemente que una variable observada disminuya; debe identificarse la función, norma, medida o propiedad que se disipa.

## 4. Familias matemáticas que deben incluirse en el mapa

El programa de clasificación incluirá, como mínimo, las familias siguientes:

1. Ecuaciones diferenciales ordinarias (EDO).
2. Sistemas lineales de ecuaciones diferenciales.
3. Sistemas no lineales de ecuaciones diferenciales.
4. Ecuaciones en diferencias y mapas iterados.
5. Sistemas periódicamente forzados.
6. Sistemas híbridos y conmutados.
7. Ecuaciones diferenciales estocásticas.
8. Cadenas de Markov en tiempo discreto y continuo.
9. Ecuaciones diferenciales parciales evolutivas.
10. Ecuaciones diferenciales funcionales y con retardo.
11. Sistemas hamiltonianos y simplécticos.
12. Sistemas de gradiente y flujos de gradiente.
13. Sistemas conservativos y disipativos.
14. Sistemas definidos sobre grafos, hipergrafos y redes.
15. Sistemas con restricciones algebraicas (DAE).
16. Sistemas con eventos, impulsos o saltos.
17. Sistemas en espacios de dimensión infinita y semigrupos de operadores.

Esta enumeración es un inventario de trabajo, no una selección de modelos ni una declaración de equivalencia entre las familias.

## 5. Teoremas y resultados fundamentales que organizan el estudio

### 5.1 Existencia de soluciones: Peano

Bajo continuidad de (f(t,x)) en un entorno apropiado de la condición inicial, el teorema de Peano proporciona existencia local de al menos una solución para el problema de valor inicial. La continuidad por sí sola no garantiza unicidad.

**Evaluación:** se debe especificar el dominio, la continuidad requerida, el carácter local del resultado y ejemplos donde la unicidad falle.

### 5.2 Existencia y unicidad: Picard–Lindelöf

Si (f) es continua en el tiempo y localmente Lipschitz respecto del estado en un entorno de ((t_0,x_0)), el problema de valor inicial tiene una solución local única.

La condición Lipschitz es suficiente, no necesaria en todos los problemas. No debe afirmarse que toda función continua produce solución única.

### 5.3 Dependencia continua y desigualdad de Grönwall

La desigualdad de Grönwall permite controlar cotas de soluciones y fundamenta resultados de unicidad y dependencia continua. Bajo hipótesis adecuadas, pequeñas variaciones en datos iniciales o parámetros producen variaciones controladas en la solución durante intervalos considerados.

### 5.4 Extensión de soluciones

Una solución local puede prolongarse mientras permanezca en regiones donde se mantengan las condiciones necesarias. En espacios finito-dimensionales, una condición típica de continuación es que la trayectoria no escape de todo conjunto compacto contenido en el dominio del campo antes del extremo del intervalo. La formulación exacta depende del teorema y del dominio.

### 5.5 Sistemas lineales

Para el sistema homogéneo con matriz constante

[
\dot{x}=Ax,
]

la solución se expresa mediante la exponencial matricial:

[
x(t)=e^{A(t-t_0)}x_0.
]

Para sistemas no homogéneos se utiliza la fórmula de variación de constantes. La estabilidad del equilibrio depende de la estructura espectral de (A), con distinciones importantes cuando hay autovalores sobre el eje imaginario.

### 5.6 Estabilidad de Lyapunov

Una función candidata (V) permite estudiar estabilidad si se verifican condiciones apropiadas de positividad y el signo de su derivada a lo largo de las trayectorias. La estabilidad asintótica puede concluirse bajo hipótesis adicionales, por ejemplo, una derivada estrictamente negativa fuera del equilibrio y condiciones adecuadas de dominio.

No toda función escalar es una función de Lyapunov; sus propiedades deben demostrarse.

### 5.7 Hartman–Grobman

Cerca de un equilibrio hiperbólico de un sistema suficientemente regular, la dinámica no lineal es localmente topológicamente conjugada a la de su linealización. El resultado es local y no afirma igualdad global de trayectorias ni equivalencia métrica.

### 5.8 Teoría de mapas discretos

Para (x_{k+1}=F(x_k)), los puntos fijos satisfacen (F(x^*)=x^*). La estabilidad local puede estudiarse mediante la derivada o matriz jacobiana de (F) en el punto fijo; en dimensión finita, la condición de que todos los autovalores tengan módulo menor que uno es una condición suficiente de estabilidad asintótica local para un mapa diferenciable.

### 5.9 Resultados para sistemas estocásticos

Las ecuaciones diferenciales estocásticas requieren especificar el tipo de integral (por ejemplo, Itô o Stratonovich), la filtración, el proceso de ruido y las hipótesis de crecimiento/regularidad. Los teoremas deterministas de EDO no se trasladan automáticamente sin ajustes.

## 6. Conceptos dinámicos transversales

El estudio de las familias deberá distinguir cuidadosamente:

- Estado, trayectoria y órbita.
- Equilibrio y punto fijo.
- Conjunto invariante.
- Órbita periódica y ciclo límite.
- Estabilidad de Lyapunov, estabilidad asintótica y estabilidad exponencial.
- Estabilidad local y global.
- Atractor y cuenca de atracción.
- Bifurcación.
- Sensibilidad a condiciones iniciales.
- Caos y sus definiciones matemáticas precisas.
- Conservación y disipación.
- Reversibilidad.
- Robustez y estabilidad estructural.

No son sinónimos. Cada concepto tendrá una ficha independiente con sus hipótesis y contraejemplos pertinentes.

## 7. Indicadores obligatorios de evaluación

Cada familia, teorema, metodología, función u operador investigado tendrá un registro con los siguientes indicadores:

| Código | Indicador | Criterio mínimo para marcarlo VERIFICADO |
|---|---|---|
| D | Definición | Definición formal, notación y dominio/codominio cuando corresponda. |
| H | Hipótesis | Supuestos explícitos y alcance del resultado. |
| T | Teoría | Propiedades y teoremas relevantes identificados correctamente. |
| P | Prueba | Demostración propia revisada o demostración académica identificada y contrastada. |
| E | Ejemplos | Ejemplos reproducibles y, cuando proceda, contraejemplos. |
| L | Límites | Restricciones, fallos, excepciones y casos no cubiertos. |
| C | Comparación | Comparación con alternativas mediante criterios comunes. |
| R | Referencias | Fuentes académicas trazables y datos bibliográficos comprobados. |

Estados permitidos:

- `PENDIENTE`: no investigado.
- `PARCIAL`: existe material, pero no satisface todavía el criterio completo.
- `VERIFICADO`: se satisface el criterio y existe evidencia archivada.
- `NO_APLICA`: el indicador no corresponde; se debe justificar.

No se asignará una puntuación numérica agregada mientras no exista una regla de ponderación justificada. Un promedio podría ocultar una carencia esencial: por ejemplo, muchas referencias no compensan una definición incorrecta. El tablero conservará el vector de estados y los enlaces a las evidencias.

### 7.1 Registro mínimo por elemento

Cada ficha futura debe contener:

- ID estable y versión.
- Nombre de familia, teorema, función u operador.
- Categoría y subcategoría.
- Definición y notación.
- Hipótesis.
- Propiedades demostradas.
- Indicadores D/H/T/P/E/L/C/R y estado de cada uno.
- Evidencia asociada a cada indicador.
- Referencias bibliográficas.
- Fecha y responsable de revisión.
- Diferencias respecto de la versión anterior.

## 8. Matriz inicial de estado

Esta matriz refleja el estado documental de esta versión; no pretende evaluar el valor científico de cada familia.

| Elemento | D | H | T | P | E | L | C | R |
|---|---|---|---|---|---|---|---|---|
| Definición general de sistema dinámico | PARCIAL | PARCIAL | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PARCIAL |
| EDO: existencia y unicidad | PARCIAL | PARCIAL | PARCIAL | PENDIENTE | PENDIENTE | PARCIAL | PENDIENTE | PARCIAL |
| Sistemas lineales | PARCIAL | PARCIAL | PARCIAL | PENDIENTE | PARCIAL | PENDIENTE | PENDIENTE | PARCIAL |
| Mapas discretos | PARCIAL | PARCIAL | PARCIAL | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PARCIAL |
| Sistemas estocásticos | PARCIAL | PARCIAL | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PARCIAL |
| Sistemas híbridos | PARCIAL | PARCIAL | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE |
| EDP evolutivas | PARCIAL | PARCIAL | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PARCIAL |
| Sistemas con retardo | PARCIAL | PARCIAL | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE |
| Hamiltonianos y gradiente | PARCIAL | PARCIAL | PARCIAL | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PARCIAL |

**Nota:** esta matriz es un inventario inicial de brechas. Ningún indicador P se marca VERIFICADO en esta primera versión porque todavía no se ha desarrollado una demostración propia ni se ha auditado formalmente una prueba completa para cada entrada.

## 9. Separación entre clases de evidencia

Toda conclusión futura deberá etiquetarse según su naturaleza:

1. **Resultado teórico:** se deriva de definiciones y teoremas bajo hipótesis explícitas.
2. **Demostración:** prueba matemática de un enunciado.
3. **Ejemplo analítico:** caso construido y resuelto matemáticamente.
4. **Experimento numérico:** simulación que ilustra un comportamiento, sin reemplazar una demostración.
5. **Prueba computacional:** comprobación automatizada de propiedades finitas o invariantes de implementación.
6. **Evidencia empírica:** observación de datos reales; no demuestra por sí sola un teorema general.

Estas categorías no son intercambiables. Una simulación no prueba estabilidad global; una prueba unitaria no demuestra pertinencia de un modelo; una referencia bibliográfica no sustituye la verificación de que el teorema se aplica bajo las hipótesis del caso.

## 10. Bibliografía inicial verificable

1. Hartman, P. (2002, reimpresión SIAM de la segunda edición de 1982). *Ordinary Differential Equations*. SIAM. DOI: 10.1137/1.9780898719222. Fuente editorial y extracto del teorema de Picard–Lindelöf: https://epubs.siam.org/doi/book/10.1137/1.9780898719222
2. Hirsch, M. W., Smale, S., & Devaney, R. L. (2013). *Differential Equations, Dynamical Systems, and an Introduction to Chaos* (3rd ed.). Academic Press. DOI: 10.1016/C2009-0-61160-0. https://www.sciencedirect.com/science/book/9780123820105
3. Strogatz, S. H. (2015). *Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering* (2nd ed.). CRC Press. https://www.routledge.com/rsc/downloads/STE_Catalogue.pdf
4. Khalil, H. K. (2002). *Nonlinear Systems* (3rd ed.). Prentice Hall. https://www.pearson.com/en-us/subject-catalog/p/Khalil-Nonlinear-Systems-3rd-Edition/P200000003306
5. Sideris, T. C. (2013). *Ordinary Differential Equations and Dynamical Systems*. Atlantis Press, Atlantis Studies in Differential Equations, vol. 2. DOI: 10.2991/978-94-6239-021-8. La ficha editorial confirma capítulos sobre sistemas lineales, teoría de existencia, dependencia respecto de condiciones iniciales y parámetros, linealización, variedades invariantes y bifurcaciones. https://link.springer.com/book/10.2991/978-94-6239-021-8

La bibliografía es inicial. Las referencias se ampliarán por subfamilia y se comprobará qué capítulos respaldan cada resultado antes de elevar el indicador R a VERIFICADO.

### Historial de versiones

- **v0.1.0:** primera clasificación e indicadores.
- **v0.1.1:** corrección bibliográfica de la quinta referencia: la ficha editorial identifica a Thomas C. Sideris como autor; no a Gerald Teschl. La versión anterior se conserva como antecedente.

## 11. Pendientes de esta línea de investigación

1. Desarrollar fichas separadas para cada familia del inventario.
2. Auditar enunciados e hipótesis de los teoremas antes de marcarlos como verificados.
3. Desarrollar demostraciones educativas paso a paso, empezando por existencia/unicidad, sistemas lineales y estabilidad.
4. Incorporar contraejemplos que muestren por qué las hipótesis importan.
5. Comparar familias con una matriz común de propiedades, sin elegir una ganadora anticipadamente.
6. Ampliar el catálogo de funciones, funcionales y operadores con el mismo sistema de indicadores.
7. Crear validadores automáticos de estructura documental y cobertura de indicadores; estos validadores no certificarán la verdad matemática de los contenidos.
8. Mantener este trabajo separado de los documentos A.1, del informe formal de reevaluación de familias y de cualquier análisis empírico.

## 12. Dictamen de versión

Esta versión logra establecer el mapa inicial de clasificación, el vocabulario de los principales ejes, un inventario mínimo de familias, una selección inicial de teoremas y el protocolo de evaluación D/H/T/P/E/L/C/R.

No declara completa la clasificación, no certifica demostraciones que aún no se han desarrollado y no selecciona una familia dinámica. La siguiente versión deberá ampliar las fichas y aportar evidencias verificables indicador por indicador.
