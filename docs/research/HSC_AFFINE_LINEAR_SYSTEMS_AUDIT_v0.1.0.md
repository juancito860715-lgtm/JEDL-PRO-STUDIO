# H-SC — Auditoría de sistemas lineales afines

**Versión:** 0.1.0  
**Fecha:** 2026-12-15  
**Estado:** desarrollo teórico archivado y verificación algebraica automatizada ejecutada en GitHub Actions; compatibilidad con H-SC no demostrada.  
**Alcance:** teoría general de sistemas diferenciales lineales afines de dimensión finita. No selecciona una familia para H-SC, no estima parámetros y no procesa secuencias ni candidatos.

## 1. Pregunta y objeto matemático

Se estudia el sistema autónomo

\[
\dot X=AX+b,\qquad A\in\mathbb R^{n\times n},\quad b\in\mathbb R^n.
\]

Un equilibrio es un estado constante \(X^*\) que satisface

\[
AX^*+b=0\quad\Longleftrightarrow\quad AX^*=-b.
\]

La cuestión de existencia es algebraica y está separada de la existencia de soluciones del problema de valor inicial. Para toda condición inicial, el sistema afín con matriz y vector constantes tiene una solución global única; que exista o no un equilibrio es otra pregunta.

## 2. Teorema de clasificación de equilibrios

El sistema tiene equilibrio si y solo si \(-b\in\operatorname{Im}(A)\). Si es compatible, el conjunto de equilibrios es

\[
\mathcal E=X_p+\ker(A),
\]

donde \(X_p\) es cualquier solución particular de \(AX=-b\).

Consecuencias:
- Si \(\operatorname{rank}(A)=n\), entonces \(A\) es invertible y existe un único equilibrio \(X^*=-A^{-1}b\).
- Si \(\operatorname{rank}(A)<n\) y el sistema es compatible, existen infinitos equilibrios; su dimensión es \(n-\operatorname{rank}(A)\).
- Si el sistema es incompatible, no existe equilibrio, aunque el problema de valor inicial sigue teniendo solución global única.

**Justificación.** La ecuación de equilibrio es un sistema lineal. El criterio de compatibilidad es el teorema de Rouché–Capelli. Si \(X_p\) es una solución, cualquier otra solución \(X\) satisface \(A(X-X_p)=0\), por lo que \(X-X_p\in\ker(A)\). Recíprocamente, todo \(X_p+v\), con \(v\in\ker(A)\), es equilibrio. La dimensión del núcleo se obtiene del teorema rango–nulidad.

## 3. Traslación a un sistema homogéneo

Cuando existe un equilibrio \(X^*\), definir \(Y=X-X^*\) da

\[
\dot Y=AY,\qquad
X(t)=X^*+e^{A(t-t_0)}(X_0-X^*).
\]

La dinámica relativa al equilibrio depende de \(A\); el término constante \(b\) desplaza el conjunto de equilibrios, pero no cambia la matriz de la dinámica trasladada.

Si hay varios equilibrios, la traslación respecto de uno cualquiera sigue siendo válida. Los otros quedan representados por los vectores del núcleo de \(A\).

## 4. Estabilidad: condiciones y límites

Para un equilibrio de un sistema lineal autónomo, la estabilidad se determina mediante el espectro de \(A\), teniendo en cuenta las multiplicidades y los bloques de Jordan:

- Si todos los autovalores tienen parte real estrictamente negativa, el equilibrio es exponencialmente asintóticamente estable.
- Si existe un autovalor con parte real positiva, el equilibrio es inestable.
- Si todos tienen parte real no positiva y los autovalores con parte real cero son semisimples (sin bloques de Jordan no triviales), el equilibrio es estable en el sentido de Lyapunov. Si hay autovalores con parte real cero, no es asintóticamente estable.
- Un bloque de Jordan no trivial asociado a un autovalor del eje imaginario produce términos polinomiales no acotados y, por tanto, inestabilidad.

Para una familia afín singular con conjunto de equilibrios, debe distinguirse estabilidad de cada punto, estabilidad del conjunto y atracción transversal. Si el autovalor cero es semisimple y los restantes autovalores tienen parte real negativa, las trayectorias cercanas convergen a algún punto del conjunto de equilibrios; no necesariamente al punto de equilibrio inicialmente elegido. Si hay bloques de Jordan defectivos en cero, puede aparecer crecimiento polinomial.

No debe llamarse “estable” a un equilibrio solo porque no haya autovalores positivos sin revisar los bloques de Jordan del eje imaginario. Tampoco debe confundirse estabilidad matemática con estabilidad numérica de un algoritmo.

## 5. Sistema afín no autónomo y equilibrio móvil

Considérese

\[
\dot X=A(t)X+b(t).
\]

Un equilibrio instantáneo \(X^*(t)\), si existe, satisface la ecuación algebraica

\[
A(t)X^*(t)+b(t)=0.
\]

Pero al definir \(Y=X-X^*(t)\), la derivada del desplazamiento importa:

\[
\dot Y=A(t)Y-\dot X^*(t).
\]

Por tanto, el equilibrio algebraico móvil no es automáticamente una solución de la EDO. Es solución solo si también satisface la ecuación diferencial completa. En cambio, si \(P(t)\) es una solución particular real y se define \(Y=X-P(t)\), entonces \(\dot Y=A(t)Y\).

El residuo de una curva propuesta \(X(t)\) es

\[
r(t)=\dot X(t)-A(t)X(t)-b(t).
\]

La curva satisface el sistema exactamente cuando \(r(t)=0\) en todo su dominio. El módulo de verificación devuelve este residuo en aritmética racional exacta para entradas racionales; no aproxima derivadas ni evalúa funciones temporales.

## 6. Ejemplos analíticos

### 6.1 Equilibrio único

\[
A=\begin{pmatrix}-1&0\\0&-2\end{pmatrix},
\qquad b=\begin{pmatrix}1\\2\end{pmatrix}.
\]

La solución de \(AX=-b\) es \(X^*=(1,1)^T\). Los autovalores son \(-1,-2\), así que el equilibrio es exponencialmente asintóticamente estable.

### 6.2 Conjunto afín de equilibrios

\[
A=\begin{pmatrix}-1&0\\0&0\end{pmatrix},
\qquad b=\begin{pmatrix}1\\0\end{pmatrix}.
\]

El conjunto de equilibrios es \(\{(1,c)^T:c\in\mathbb R\}\). La dirección del núcleo es neutra y la dirección transversal decae exponencialmente.

### 6.3 Ausencia de equilibrio, con solución global

\[
A=\begin{pmatrix}-1&0\\0&0\end{pmatrix},
\qquad b=\begin{pmatrix}1\\1\end{pmatrix}.
\]

La segunda ecuación algebraica requeriría \(0=-1\), por lo que no hay equilibrio. Sin embargo, el sistema diferencial tiene solución global única para cada condición inicial.

### 6.4 Equilibrio instantáneo móvil que no es solución

Para \(x'=x-t\), la raíz algebraica instantánea del campo es \(x^*(t)=t\). Su derivada es 1, mientras que el campo en esa curva vale 0; por tanto no es una trayectoria solución. En cambio, \(P(t)=t+1\) satisface \(P'=P-t=1\).

## 7. Compatibilidad con la línea base A.1 y H-SC

La línea base matemática conciliada conserva la estructura semántica adjudicada como contenido principal del estado y deja pendientes las funciones \(\Phi,\Psi,\Gamma,H,F\). El análisis afín no demuestra que:

1. la representación semántica de A.1 deba pertenecer a un espacio vectorial real;
2. exista una operación de suma o multiplicación escalar semánticamente justificada;
3. el término \(b\) tenga una interpretación H-SC;
4. un equilibrio algebraico corresponda a un estado semántico relevante;
5. la estabilidad espectral represente persistencia, coherencia o transformación semántica.

La elección de un espacio vectorial, de coordenadas, de métrica o de una matriz \(A\) requiere justificación independiente. Si características lingüísticas intervienen en parámetros, esa pregunta pertenece a la investigación B y no se resuelve en este bloque.

**Dictamen:** los sistemas lineales afines quedan desarrollados en el plano matemático general; su compatibilidad con H-SC permanece sin demostrar. Este documento no modifica A.1, la curaduría autoral ni el estado de las funciones pendientes.

## 8. Implementación de verificación y alcance

El módulo scripts/hsc/affine_linear_systems.py implementa únicamente:
- clasificación exacta de la existencia de equilibrios para matrices cuadradas racionales;
- rango, nulidad, una solución particular y una base del núcleo cuando corresponde;
- residuo algebraico de una curva y su derivada en un instante.

Se rechazan entradas flotantes para evitar que la clasificación de rango dependa de tolerancias numéricas no especificadas. La herramienta no estima autovalores, no simula trayectorias, no ajusta parámetros y no consume datos H-SC. La estabilidad se documenta como resultado teórico, no se automatiza.

## 9. Pruebas

La suite unitaria cubre:
- matriz invertible y equilibrio único;
- matriz singular compatible y familia infinita de equilibrios;
- matriz singular incompatible y ausencia de equilibrio;
- aritmética racional exacta;
- diferencia entre raíz algebraica móvil y solución particular;
- dimensiones inválidas y rechazo de flotantes.

Las pruebas son verificaciones algebraicas del módulo. No constituyen validación semántica ni evidencia empírica sobre H-SC.

## 10. Indicadores D/H/T/P/E/L/C/R

| Indicador | Estado | Evidencia / límite |
|---|---|---|
| D — Definición | VERIFICADO | Sistema, equilibrio y conjunto solución definidos. |
| H — Hipótesis | VERIFICADO para el caso finito autónomo | Matriz constante cuadrada y vector constante; la extensión no autónoma se trata por separado. |
| T — Teoría | VERIFICADO en el nivel de resultados lineales expuestos | Rango–nulidad, compatibilidad, traslación y criterio espectral con cautelas de Jordan. |
| P — Pruebas | PARCIAL | Se incluye demostración de la clasificación algebraica; la teoría de estabilidad se respalda mediante referencias, no se reproduce toda su demostración. |
| E — Ejemplos | VERIFICADO | Casos único, infinito, ninguno y equilibrio móvil. |
| L — Límites | VERIFICADO | No cubre dimensión infinita, matrices singulares no regulares, estimación espectral numérica ni interpretación semántica. |
| C — Comparación | PARCIAL | Contrasta homogéneo/afín y autónomo/no autónomo; la comparación transversal con todas las familias sigue en el programa de investigación. |
| R — Referencias | PARCIAL | Bibliografía base identificada; falta auditoría por capítulo y teorema. |

## 11. Referencias académicas

1. Coddington, E. A., & Levinson, N. *Theory of Ordinary Differential Equations*. McGraw-Hill, 1955. Referencia clásica para sistemas lineales, problemas de valor inicial y teoría de EDO.
2. Teschl, G. *Ordinary Differential Equations and Dynamical Systems*. Graduate Studies in Mathematics 140, American Mathematical Society, 2012. https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ . Referencia para existencia, unicidad, sistemas lineales y estabilidad.
3. Axler, S. *Linear Algebra Done Right*, 3rd ed. Springer, 2015. Referencia para rango, núcleo, sistemas lineales y estructura espectral.
4. Hirsch, M. W., Smale, S., & Devaney, R. L. *Differential Equations, Dynamical Systems, and an Introduction to Chaos*, 3rd ed. Academic Press, 2013. Referencia para sistemas lineales y estabilidad.

La asignación exacta de páginas o teoremas a cada afirmación queda pendiente de la auditoría bibliográfica capítulo-teorema; por ello R no se marca como completo.

## 12. Reproducibilidad

Desde la raíz del repositorio:

```bash
PYTHONPATH=scripts/hsc python -m unittest discover -s tests/hsc -p "test_affine_linear_systems.py" -v
```

La integración continua ejecuta además el preflight y el validador de Skills. El resultado definitivo de las pruebas y del gate se consigna únicamente después de que GitHub Actions los ejecute.


## 13. Evidencia de ejecución CI

- Workflow: H-SC affine linear systems audit.
- GitHub Actions run: 49634346019 (run #5), conclusión SUCCESS.
- Commit comprobado por el runner: 1c4575978c31b19fe60458a420a60b13cda09dbc.
- Skill Gate: salida exacta SKILL_GATE_OK; tarea hsc-affine-linear-systems-audit-v0-1-0; 3 Skills consultadas.
- Pruebas unitarias: 7 ejecutadas, 7 aprobadas (unittest, Python 3.11.18).
- Pasos de preparación aislada, validación del preflight y pruebas finalizaron en SUCCESS.

Esta evidencia verifica la implementación algebraica y su gobernanza en el commit indicado. No demuestra compatibilidad con H-SC, no constituye validación semántica y no selecciona un modelo.
