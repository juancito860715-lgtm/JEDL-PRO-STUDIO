# H-SC — Auditoría de demostraciones fundamentales de EDO: Peano, Grönwall y continuación

**Versión:** 0.1.0  
**Fecha:** 2026-12-15  
**Estado:** auditoría matemática sustantiva de tres resultados fundamentales; no constituye cierre de la familia EDO ni de las 17 entradas.  
**Documento base relacionado:** `HSC_ODE_EXISTENCE_UNIQUENESS_v0.1.0.md`  
**Alcance:** matemáticas generales y educación. No contiene ajuste de modelos, pronósticos ni selección de resultados futuros.

## 1. Propósito y delimitación

La monografía inicial de EDO dejó pendientes las demostraciones completas de Peano, Grönwall y el principio de continuación. Esta entrega desarrolla esas tres pruebas, explicita sus hipótesis y distingue con precisión qué conclusión permite cada teorema.

Se conserva la separación entre:
- existencia local;
- unicidad;
- dependencia continua;
- prolongación de soluciones;
- estabilidad asintótica.

Ninguna de estas propiedades debe usarse como sinónimo de otra.

## 2. Teorema de existencia de Peano: formulación y demostración

### 2.1 Formulación local

Sean (t_0\in\mathbb R), (x_0\in\mathbb R^n), (a,b>0), y
\[
K=[t_0,t_0+a]\times\overline B(x_0,b).
\]
Supóngase que (f:K\to\mathbb R^n) es continua. Como (K) es compacto, existe (M\ge0) tal que
\[
\|f(t,x)\|\le M\qquad ((t,x)\in K).
\]
Entonces existe al menos una solución clásica del problema
\[
x'(t)=f(t,x(t)),\qquad x(t_0)=x_0
\]
en el intervalo
\[
[t_0,t_0+T],\qquad T=\min\left\{a,\frac{b}{M+1}\right\}.
\]
La versión hacia atrás se obtiene aplicando el mismo argumento al tiempo invertido. La continuidad de (f) no asegura unicidad.

### 2.2 Construcción de aproximaciones poligonales

Para cada entero (N\ge1), sea (h=T/N) y (t_k=t_0+kh). Se define la sucesión de nodos mediante el esquema explícito
\[
x_{k+1}=x_k+h f(t_k,x_k),\qquad x_0=x_0,
\]
y entre nodos se interpola linealmente:
\[
x_N(t)=x_k+(t-t_k)f(t_k,x_k),\quad t\in[t_k,t_{k+1}].
\]
En el último intervalo se restringe la definición a (t\le t_0+T).

Como la pendiente de cada tramo tiene norma a lo sumo (M), se obtiene
\[
\|x_N(t)-x_0\|\le M(t-t_0)\le MT
\le \frac{Mb}{M+1}<b.
\]
Por tanto, los nodos y los segmentos permanecen en (K); la construcción no abandona el dominio donde se conoce la cota de (f). Además,
\[
\|x_N(t)-x_N(s)\|\le M|t-s|.
\]
La familia ((x_N)) es uniformemente acotada y equicontinua en el intervalo compacto ([t_0,t_0+T]).

### 2.3 Extracción de un límite

Por el teorema de Arzelà–Ascoli existe una subsucesión, que se denota de nuevo por (x_N), y una función continua (x) tales que
\[
x_N\longrightarrow x
\quad\text{uniformemente en }[t_0,t_0+T].
\]
La convergencia uniforme preserva la condición inicial: (x(t_0)=x_0).

### 2.4 Paso al límite en la ecuación integral

Defínase (\tau_N(s)=t_k) cuando (s\in[t_k,t_{k+1})), y (\xi_N(s)=x_N(t_k)). La definición poligonal da
\[
x_N(t)=x_0+\int_{t_0}^{t}
 f(\tau_N(s),\xi_N(s))\,ds.
\]
En cada subintervalo,
\[
|\tau_N(s)-s|\le h,\qquad
\|\xi_N(s)-x_N(s)\|\le Mh.
\]
Así, ((\tau_N(s),\xi_N(s))) se aproxima uniformemente a ((s,x(s))): para la segunda coordenada se usa
\[
\|\xi_N(s)-x(s)\|
\le Mh+\|x_N(s)-x(s)\|\longrightarrow0.
\]
La continuidad de (f) sobre el compacto (K) implica uniformidad de su continuidad. En consecuencia,
\[
f(\tau_N(s),\xi_N(s))
\longrightarrow f(s,x(s))
\]
uniformemente en (s). Se puede pasar al límite en la integral y obtener
\[
x(t)=x_0+\int_{t_0}^{t}f(s,x(s))\,ds.
\]
El integrando es continuo; por el teorema fundamental del cálculo, (x\in C^1) y
\[
x'(t)=f(t,x(t)),\qquad x(t_0)=x_0.
\]
Esto demuestra existencia local.

### 2.5 Qué no demuestra Peano

La prueba no produce unicidad: Arzelà–Ascoli extrae una subsucesión convergente, pero no demuestra que todos los límites posibles sean iguales. El ejemplo
\[
x'=\sqrt{|x|},\qquad x(0)=0
\]
tiene la solución nula y, para cada (c\ge0), la solución que vale cero hasta (c) y luego vale ((t-c)^2/4) para (t\ge c). Por tanto, continuidad basta para existencia local bajo las condiciones del teorema, pero no basta para unicidad.

## 3. Desigualdad de Grönwall: formulación y demostración

### 3.1 Forma integral elemental

Sean (u:[t_0,T]\to[0,\infty)) continua y (C,L\ge0). Si
\[
u(t)\le C+L\int_{t_0}^{t}u(s)\,ds,
\]
entonces
\[
u(t)\le C e^{L(t-t_0)}
\qquad(t\in[t_0,T]).
\]

### 3.2 Demostración por factor integrante

Primero supóngase (C>0). Defínase
\[
v(t)=C+L\int_{t_0}^{t}u(s)\,ds.
\]
Entonces (u(t)\le v(t)), (v(t_0)=C), y
\[
v'(t)=Lu(t)\le Lv(t).
\]
Por tanto,
\[
\frac{d}{dt}\left(e^{-L(t-t_0)}v(t)\right)
=e^{-L(t-t_0)}(v'(t)-Lv(t))\le0.
\]
La función entre paréntesis es no creciente, de modo que
\[
v(t)\le v(t_0)e^{L(t-t_0)}
=Ce^{L(t-t_0)}.
\]
Como (u\le v), queda probada la cota.

Si (C=0), la hipótesis también se cumple al sustituir (C) por cualquier (\varepsilon>0). La prueba anterior da (u(t)\le\varepsilon e^{L(t-t_0)}). Haciendo (\varepsilon\downarrow0), se concluye (u(t)=0). El caso (L=0) queda incluido.

### 3.3 Aplicación a unicidad y dependencia continua

Sean (x,y) dos soluciones de la misma EDO en un intervalo común hacia adelante, y supóngase que (f) es Lipschitz en el estado con constante (L) en la región recorrida. De las ecuaciones integrales:
\[
\|x(t)-y(t)\|
\le \|x(t_0)-y(t_0)\|
+L\int_{t_0}^{t}\|x(s)-y(s)\|\,ds.
\]
Grönwall implica
\[
\|x(t)-y(t)\|
\le \|x(t_0)-y(t_0)\|e^{L(t-t_0)}.
\]
Si los datos iniciales coinciden, el lado derecho es cero y se obtiene unicidad en el intervalo común. Si los datos son distintos, la desigualdad cuantifica dependencia continua en cualquier intervalo finito donde se mantenga la hipótesis Lipschitz.

La cota no afirma que las soluciones converjan entre sí cuando (t\to\infty): si (L>0), el factor exponencial puede crecer. Dependencia continua en tiempo finito no equivale a estabilidad asintótica.

## 4. Principio de continuación: formulación y demostración

### 4.1 Formulación

Sean (I\subset\mathbb R) un intervalo, (U\subset\mathbb R^n) abierto y (f:I\times U\to\mathbb R^n) continua y localmente Lipschitz en la variable de estado. Sea (x:[t_0,\beta)\to U) una solución maximal hacia adelante, con (\beta<\infty) y (\beta\) interior a (I).

Si existe (t_1<\beta) y un compacto (K\subset U) tales que
\[
x(t)\in K\qquad(t_1\le t<\beta),
\]
entonces la solución puede prolongarse más allá de (\beta). Por contraposición, una solución maximal cuyo extremo derecho finito es interior al intervalo temporal no puede permanecer en un compacto del dominio cerca de ese extremo.

### 4.2 Demostración

Como ([t_1,\beta]\times K) es compacto y (f) es continua, existe (M\ge0) tal que
\[
\|f(t,x(t))\|\le M\qquad(t_1\le t<\beta).
\]
Para (t_1\le s<t<\beta), la ecuación integral implica
\[
\|x(t)-x(s)\|
\le\int_s^t\|f(r,x(r))\|\,dr
\le M(t-s).
\]
Por tanto, (x) es Lipschitz en ([t_1,\beta)). En particular, cuando (t\uparrow\beta), (x(t)) es una sucesión de Cauchy y tiene un límite (x_\beta\in K), porque (K) es compacto y cerrado.

La condición (\beta\in I), junto con (x_\beta\in U), permite aplicar el teorema local de existencia a los datos ((\beta,x_\beta)). Sea (y) la solución local hacia adelante. Se define la prolongación asignando (x(\beta)=x_\beta) y usando (y) para tiempos posteriores a (\beta).

La ecuación integral anterior y la continuidad de (f) muestran que la solución original extendida satisface la ecuación también en el punto de empalme; la solución local satisface la misma condición inicial en ((\beta,x_\beta)). La unicidad local —garantizada por la hipótesis Lipschitz— hace compatibles las soluciones en el intervalo común. Así se obtiene una solución que prolonga estrictamente a (x), en contradicción con su maximalidad. Queda probado el principio.

### 4.3 Alcance y cautelas

- La hipótesis de que (K\) esté contenido en el interior del dominio es esencial: acercarse a la frontera de (U) puede impedir prolongar la solución dentro de (U).
- La acotación de la trayectoria por sí sola no basta si el dominio es abierto y la trayectoria se aproxima a su frontera.
- El criterio es suficiente y caracteriza una obstrucción de continuación; no dice que toda solución maximal finita deba explotar en norma. También puede escapar de todo compacto del dominio por aproximación a la frontera.
- El teorema requiere existencia local en el punto límite y unicidad local para el empalme bajo la formulación usada.

## 5. Contraste de los tres resultados

| Resultado | Hipótesis central | Conclusión | Lo que no concluye |
|---|---|---|---|
| Peano | Continuidad de (f) en un compacto local y cota local | Al menos una solución local | Unicidad o existencia global |
| Grönwall | Desigualdad integral con coeficientes no negativos | Cota exponencial explícita | Decaimiento o estabilidad asintótica |
| Continuación | Solución maximal, extremo finito interior, trayectoria contenida en compacto del dominio | Prolongabilidad; contradicción con maximalidad | Que toda solución acotada en cualquier dominio se prolongue sin revisar la frontera |

Los tres resultados cumplen funciones distintas y se conectan de esta manera: Peano aporta existencia sin unicidad; Lipschitz local permite unicidad; Grönwall cuantifica unicidad y dependencia; continuación convierte control compacto de la trayectoria en prolongabilidad.

## 6. Auditoría de la monografía EDO previa

Esta auditoría confirma que la demostración de Picard–Lindelöf por contracción ya archivada es coherente con el esquema estándar. Se agregan aquí pruebas desarrolladas de Peano, Grönwall y continuación.

Se precisan dos límites de formulación:
1. La afirmación de Peano debe acompañarse de un rectángulo/compacto local, continuidad y una cota (M); el intervalo de existencia se elige para mantener la trayectoria dentro de ese compacto.
2. El principio de continuación no debe reducirse a «la solución no explota»: también puede fallar la prolongación por aproximación a la frontera del dominio. La formulación correcta es escape de todo compacto contenido en el dominio cuando el extremo maximal es finito e interior.

No se modifica el documento monográfico v0.1.0; esta auditoría es un suplemento versionado para preservar su estado anterior.

## 7. Estado D/H/T/P/E/L/C/R de este suplemento

| Indicador | Estado en este suplemento | Evidencia |
|---|---|---|
| D — Definición | VERIFICADO | Formulaciones con espacios, intervalos, dominios e hipótesis explícitos en §§2–4. |
| H — Hipótesis | VERIFICADO para los tres enunciados aquí fijados | Compacto local y continuidad para Peano; continuidad de (u) y constantes no negativas para Grönwall; continuidad, Lipschitz local y compacto interior para continuación. No equivale a agotar todas las variantes. |
| T — Teoría | PARCIAL | Se prueban tres resultados fundamentales y sus conexiones; faltan variantes óptimas, regularidad y dependencia paramétrica. |
| P — Pruebas | VERIFICADO para las tres formulaciones aquí fijadas | Pruebas completas en §§2.2–2.4, 3.2 y 4.2. |
| E — Ejemplos | VERIFICADO a nivel de contraejemplo básico | No unicidad en §2.5; ejemplos adicionales y familias de contraejemplos quedan pendientes. |
| L — Límites | VERIFICADO para el alcance de estos resultados | Distinción entre existencia, unicidad, globalidad, frontera del dominio y estabilidad en §§2.5, 3.3 y 4.3. |
| C — Comparación | PARCIAL | Comparación directa de los tres resultados en §5; falta comparación amplia con soluciones débiles, Carathéodory y marcos funcionales. |
| R — Referencias | PARCIAL | Se identifican fuentes académicas y secciones pertinentes; falta auditoría bibliográfica integral de toda la teoría EDO. |

## 8. Referencias de verificación

1. Simon Brendle, *Ordinary Differential Equations*, Stanford University, capítulo 3: §3.1 «Peano’s existence theorem»; §3.3 «Uniqueness and the maximal time interval of existence»; §3.4 «Continuous dependence on the initial data». PDF: https://web.stanford.edu/class/math63cm/ode.pdf
2. EPFL, *Lecture 3*, §1 «The Peano existence theorem», en particular Theorem 1.1 y la prueba por regularización/compacidad; también presenta Arzelà–Ascoli. PDF: https://www.epfl.ch/labs/pde/wp-content/uploads/2022/10/ODE10Lecture3.pdf
3. Ralph Howard, *The Gronwall Inequality*, Department of Mathematics, University of South Carolina, Theorem 2.1 y Corollary 2.4, con prueba mediante factor integrante. PDF: https://people.math.sc.edu/howard/Notes/gronwall.pdf
4. Gautam Iyer, Carnegie Mellon University, *Existence, Uniqueness, etc.*, Theorem 1, Lemma 9 y Theorem 8; notas de curso sobre Picard–Lindelöf, Grönwall y dependencia continua. https://www.math.cmu.edu/~gautam/c/2026-632/notes/existence.html

## 9. Dictamen

Quedan desarrolladas y verificadas las demostraciones de Peano, Grönwall y continuación bajo las formulaciones explícitas de este suplemento. Esto resuelve tres pendientes probatorios concretos de la monografía inicial.

**No se declara cerrada la investigación de EDO.** Siguen pendientes, entre otros, la teoría de dependencia paramétrica, condiciones globales más generales, nociones de solución menos regulares, estabilidad local/global, análisis cualitativo y comparación profunda con las otras entradas del inventario de 17.

**Tampoco se declara cerrada la investigación de las 17 entradas.** La siguiente fase debe continuar el ciclo profundo de las restantes entradas, sin saltar a las demás líneas matemáticas heredadas hasta superar la puerta de cierre fijada en el índice v0.2.13.
