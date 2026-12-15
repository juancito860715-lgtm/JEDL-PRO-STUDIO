# H-SC — Profundización de EDO: existencia, unicidad y dependencia de datos iniciales

**Versión:** 0.1.0  
**Fecha:** 2026-12-15  
**Estado:** desarrollo teórico inicial; demostración de Picard–Lindelöf por contracción incluida.  
**Etapa precedente:** revisión comparativa inicial de las 17 familias/estructuras cerrada y archivada.  
**Alcance:** matemáticas generales y educación; no se aplica a pronósticos ni selección de resultados futuros.

## 1. Pregunta central

Para el problema de valor inicial
\[
\dot{x}(t)=f(t,x(t)),\qquad x(t_0)=x_0,
\]
¿qué hipótesis garantizan existencia, unicidad, dependencia continua de los datos iniciales y prolongación de la solución?

Son preguntas distintas: existencia no implica unicidad; existencia local no implica existencia global; buena formulación no implica estabilidad asintótica.

## 2. Definiciones

Sea \(D\subseteq\mathbb R\times\mathbb R^n\) abierto y \((t_0,x_0)\in D\). Una solución clásica en un intervalo \(I\ni t_0\) es una función diferenciable \(x:I\to\mathbb R^n\) que permanece en \(D\), satisface la ecuación y cumple \(x(t_0)=x_0\).

- **Existencia local:** existe una solución en algún intervalo alrededor de \(t_0\).
- **Unicidad local:** todas las soluciones con los mismos datos coinciden en el intervalo común suficientemente próximo a \(t_0\).
- **Existencia global hacia adelante:** la solución puede definirse para todo \(t\ge t_0\).
- **Dependencia continua:** cambios pequeños en los datos iniciales generan cambios controlados de la solución en el intervalo considerado.
- **Solución maximal:** solución que no admite prolongación como solución del mismo problema dentro del dominio fijado.

## 3. Existencia: teorema de Peano

Si \(f(t,x)\) es continua en un entorno compacto apropiado de \((t_0,x_0)\), el problema de valor inicial tiene al menos una solución local.

La continuidad permite concluir existencia local en dimensión finita bajo las hipótesis del teorema, pero no garantiza unicidad. El resultado tampoco implica existencia global.

**Demostración:** queda pendiente desarrollar la prueba completa mediante aproximaciones poligonales, equicontinuidad y compacidad, especificando las hipótesis de la versión utilizada.

## 4. Existencia y unicidad: Picard–Lindelöf

Supóngase que \(f\) es continua en un rectángulo alrededor de \((t_0,x_0)\) y localmente Lipschitz respecto del estado: existe \(L\) tal que
\[
\|f(t,x)-f(t,y)\|\le L\|x-y\|.
\]
Entonces existe una solución local única.

Lipschitz local es una hipótesis suficiente, no una condición necesaria para todos los problemas que tienen solución única.

## 5. Demostración educativa de Picard–Lindelöf por contracción

Sea \(M\) una cota de \(\|f\|\) en un rectángulo compacto. Se elige un intervalo \([t_0-h,t_0+h]\) tan pequeño que la integral no saque a las funciones del rectángulo y que \(hL<1\).

En el espacio completo de funciones continuas con norma uniforme, considérese la aplicación
\[
(\mathcal Tu)(t)=x_0+\int_{t_0}^{t}f(s,u(s))\,ds.
\]

**Paso 1 — conservación de la bola.** Si \(\|f\|\le M\), entonces
\[
\|\mathcal Tu(t)-x_0\|\le hM.
\]
La elección de \(h\) asegura que \(\mathcal Tu\) permanece en la bola cerrada de funciones considerada.

**Paso 2 — contracción.** Para dos funciones \(u,v\),
\[
\begin{aligned}
\|\mathcal Tu-\mathcal Tv\|_\infty
&\le \sup_t\int_{t_0}^{t}
\|f(s,u(s))-f(s,v(s))\|\,ds\\
&\le hL\|u-v\|_\infty.
\end{aligned}
\]
Como \(hL<1\), la aplicación es contractiva.

**Paso 3 — punto fijo.** Por el teorema del punto fijo de Banach existe un único punto fijo \(x=\mathcal Tx\). Por continuidad del integrando, satisface
\[
x(t)=x_0+\int_{t_0}^{t}f(s,x(s))\,ds
\]
y, por tanto, la EDO y la condición inicial. La unicidad del punto fijo da unicidad local de la solución.

Esto demuestra existencia y unicidad local bajo las hipótesis declaradas. No demuestra existencia global ni estabilidad asintótica.

## 6. Unicidad y dependencia continua: Grönwall

Para dos soluciones en una región donde \(f\) es Lipschitz con constante \(L\), la forma integral da
\[
\|x(t)-y(t)\|
\le \|x(t_0)-y(t_0)\|
+L\int_{t_0}^{t}\|x(s)-y(s)\|\,ds.
\]
La desigualdad de Grönwall conduce a
\[
\|x(t)-y(t)\|
\le \|x(t_0)-y(t_0)\|e^{L|t-t_0|}
\]
en el intervalo considerado.

Si los datos iniciales coinciden, la cota implica unicidad. Si son próximos, la cota da dependencia continua en intervalos finitos. El factor puede crecer con el tiempo: dependencia continua no significa que las trayectorias permanezcan próximas para siempre.

## 7. Contraejemplos: tres distinciones esenciales

### 7.1 Existencia sin unicidad

\[
\dot{x}=\sqrt{|x|},\qquad x(0)=0.
\]
El campo es continuo pero no localmente Lipschitz en el origen. Hay la solución nula y, para cada \(c\ge0\), soluciones que permanecen en cero hasta \(c\) y luego siguen \(x(t)=(t-c)^2/4\) para \(t\ge c\).

**Conclusión:** puede haber existencia sin unicidad.

### 7.2 Existencia local sin existencia global

\[
\dot{x}=x^2,\qquad x(0)=1,
\qquad x(t)=\frac{1}{1-t},\quad t<1.
\]
La solución es única localmente, pero no puede prolongarse como función finita a través de \(t=1\).

**Conclusión:** existencia y unicidad local no implican existencia global.

### 7.3 Dependencia continua sin estabilidad asintótica

Una cota de Grönwall puede crecer como \(e^{Lt}\). Controlar perturbaciones en un intervalo finito no implica convergencia al equilibrio ni estabilidad asintótica.

## 8. Prolongación y existencia global

Una solución maximal puede dejar de existir en tiempo finito si su norma crece sin límite, se aproxima a la frontera del dominio o pierde la regularidad requerida. Un principio de continuación frecuente establece que, si una trayectoria maximal permanece en un compacto contenido en el dominio del campo hasta un tiempo finito, puede prolongarse más allá de ese tiempo.

Condiciones suficientes habituales para evitar explosión en intervalos finitos incluyen Lipschitz global o cotas de crecimiento a lo sumo lineal con integrabilidad apropiada. No son condiciones necesarias en todos los problemas.

## 9. Autónomas y no autónomas

Para una EDO autónoma \(\dot{x}=f(x)\), con existencia y unicidad en los tiempos considerados, la evolución puede organizarse como un flujo \(\varphi_t\):
\[
\varphi_0=\operatorname{id},\qquad
\varphi_{t+s}=\varphi_t\circ\varphi_s.
\]
Para una EDO no autónoma se usa generalmente una familia de evolución \(U(t,s)\), dependiente del tiempo inicial y final. Puede ampliarse el estado con una variable temporal o de fase para autonomizar ciertos modelos, pero la construcción debe justificarse.

## 10. Matriz de hipótesis y conclusiones

| Hipótesis | Resultado típico | No garantiza por sí sola |
|---|---|---|
| Continuidad local de \(f\) | Existencia local (Peano) | Unicidad |
| Continuidad + Lipschitz local en \(x\) | Existencia y unicidad local | Existencia global |
| Lipschitz global | Existencia y unicidad global en la formulación estándar | Estabilidad asintótica |
| Crecimiento a lo sumo lineal apropiado | Control que puede evitar explosión finita | Convergencia a equilibrio |
| \(\dot V\le0\) | Monotonía de \(V\) | Convergencia a un único punto sin hipótesis adicionales |

## 11. Evaluación D/H/T/P/E/L/C/R

| Indicador | Estado | Evidencia y pendiente |
|---|---|---|
| D — Definición | VERIFICADO | Problema inicial, solución, existencia local/global, unicidad y maximalidad definidos. |
| H — Hipótesis | PARCIAL | Hipótesis principales expuestas; faltan variantes y condiciones óptimas. |
| T — Teoría | PARCIAL | Peano, Picard–Lindelöf, Grönwall y continuación; falta teoría paramétrica y de regularidad. |
| P — Pruebas | PARCIAL | Prueba de Picard–Lindelöf por contracción; faltan pruebas completas de Peano, Grönwall y continuación. |
| E — Ejemplos | VERIFICADO | Ejemplos de no unicidad y explosión en tiempo finito. |
| L — Límites | VERIFICADO | Se distinguen existencia, unicidad, globalidad y estabilidad. |
| C — Comparación | PARCIAL | Comparación de hipótesis y resultados; falta contraste completo con nociones de solución más generales. |
| R — Referencias | PARCIAL | Fuentes trazables; falta asignar sección/página primaria a cada enunciado. |

## 12. Bibliografía inicial

1. Hartman, P. *Ordinary Differential Equations*. SIAM, capítulo 2, “Existence”, Picard–Lindelöf. https://doi.org/10.1137/1.9780898719222.ch2
2. J. Luk, Stanford University. *Notes on Existence and Uniqueness Theorems for ODEs*. Incluye Peano, Picard–Lindelöf y extensión. https://web.stanford.edu/~jluk/math63CMspring17/Existence.170408.pdf
3. MIT OpenCourseWare, 18.100B, Lecture 23: “Existence & Uniqueness for ODEs: Picard–Lindelöf Theorem”. https://ocw.mit.edu/courses/18-100b-real-analysis-spring-2025/resources/ocw_18100b-lec23-2025may08_mp4/
4. University of Arizona, *Mathematical Modeling*, apéndice de EDO. https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/appendix-ordinary-differential-equations/

## 13. Dictamen

Esta entrega desarrolla existencia, unicidad, dependencia continua y continuación para EDO e incluye una demostración educativa de Picard–Lindelöf por el teorema del punto fijo.

No se declara concluida toda la teoría de EDO. Permanecen pendientes la prueba completa de Peano, el desarrollo formal de Grönwall y continuación, dependencia paramétrica, condiciones globales, estabilidad y la comparación detallada de las EDO lineales/no lineales con otras familias.

La revisión comparativa de las 17 entradas permanece cerrada en el nivel documentado. Este documento inicia la profundización por EDO sin modificar A.1, los archivos fuente ni los informes previos.
