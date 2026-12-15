# H-SC — Auditoría profunda de sistemas lineales de EDO: evolución, matrices fundamentales y estabilidad

**Versión:** 0.1.0  
**Fecha:** 2026-12-15  
**Estado:** entrega profunda parcial; teoremas de existencia lineal, matriz fundamental, fórmula de Liouville, variación de constantes y criterio espectral para coeficientes constantes desarrollados. No cierra todavía toda la entrada 2.  
**Inventario:** entrada 2 de 17 — sistemas lineales de EDO.  
**Alcance:** matemáticas generales y educación. Sin ajuste de modelos, pronósticos ni selección de resultados futuros.

## 1. Preguntas matemáticas

Para un sistema lineal
\[
x'(t)=A(t)x(t)+b(t),\qquad x(t_0)=x_0,
\]
se investigan:
1. existencia, unicidad y dependencia continua;
2. construcción e invertibilidad de la matriz fundamental;
3. conservación de independencia lineal mediante la fórmula de Liouville;
4. representación de soluciones no homogéneas;
5. estructura de la solución cuando (A) es constante;
6. relación exacta entre espectro, bloques de Jordan y estabilidad.

Se distingue entre coeficientes variables (A(t)) y coeficientes constantes (A). Sus teorías no deben confundirse.

## 2. Definición, espacios y buena formulación

Sea (I\subseteq\mathbb R) un intervalo, (A:I\to\mathbb R^{n\times n}) continua y (b:I\to\mathbb R^n) continua. El estado pertenece a (mathbb R^n), y el dato inicial es un vector (x_0\in\mathbb R^n) en un tiempo (t_0\in I).

El sistema es **homogéneo** si (b\equiv0), y **no homogéneo** si existe forzamiento (b(t)). Es lineal en el estado porque la aplicación (x\mapsto A(t)x+b(t)) es afín; el sistema homogéneo sí define una aplicación lineal en el estado.

En cualquier subintervalo compacto (J\subset I), la continuidad de (A,b) implica que son acotadas. El campo (F(t,x)=A(t)x+b(t)) es globalmente Lipschitz en (x) uniformemente sobre (J), pues
\[
\|F(t,x)-F(t,y)\|\le \|A(t)\|\,\|x-y\|
\le M_J\|x-y\|.
\]
Por el teorema de existencia y unicidad para EDO, cada dato inicial determina una solución única local. La cota lineal
\[
\|x'(t)\|\le M_J\|x(t)\|+B_J
\]
y Grönwall impiden explosión en un subintervalo compacto. La solución se prolonga a todo el intervalo (I). Así, para coeficientes continuos, el problema lineal finito-dimensional tiene existencia y unicidad en todo el intervalo temporal dado.

La dependencia respecto de los datos también es continua. Para dos soluciones con el mismo (A,b),
\[
\|x(t)-y(t)\|\le
\|x(t_0)-y(t_0)\|e^{M_J|t-t_0|}
\]
en el sentido temporal correspondiente dentro de (J).

## 3. Matriz fundamental

### 3.1 Definición

Una matriz (\Phi(t)\in\mathbb R^{n\times n}) es una matriz fundamental del sistema homogéneo
\[
x'=A(t)x
\]
en (I) si
\[
\Phi'(t)=A(t)\Phi(t),\qquad \det\Phi(t)\ne0
\]
para todo (t\in I).

La matriz fundamental normalizada en (t_0), denotada (U(t,t_0)), satisface
\[
U'(t,t_0)=A(t)U(t,t_0),\qquad U(t_0,t_0)=I.
\]

### 3.2 Existencia

Sean (e_1,\ldots,e_n) los vectores de la base canónica. Para cada (j), se resuelve el problema
\[
x_j'=A(t)x_j,\qquad x_j(t_0)=e_j.
\]
La existencia y unicidad del apartado 2 proporciona las (n) soluciones. Se forma
\[
U(t,t_0)=(x_1(t)|\cdots|x_n(t)).
\]
Por construcción,
\[
U'=AU,\qquad U(t_0,t_0)=I.
\]
La fórmula de Liouville del apartado siguiente implica que su determinante nunca se anula; por tanto es una matriz fundamental.

### 3.3 Representación de toda solución homogénea

Sea (x(t)) cualquier solución y defínase (c(t)=U(t,t_0)^{-1}x(t)). Como (U) es invertible y (U'=AU), se obtiene
\[
\begin{aligned}
c'(t)
&=-U^{-1}U'U^{-1}x+U^{-1}x'\\
&=-U^{-1}A x+U^{-1}A x=0.
\end{aligned}
\]
Luego (c(t)) es constante e igual a (x_0). Así,
\[
\boxed{x(t)=U(t,t_0)x_0.}
\]
La evolución queda representada por una aplicación lineal invertible del estado inicial al estado en el tiempo (t).

## 4. Teorema de Liouville

### 4.1 Enunciado

Si (\Phi'=A(t)\Phi), con (A) continua y (\Phi) diferenciable, entonces
\[
\boxed{
\det\Phi(t)=\det\Phi(t_0)
\exp\left(\int_{t_0}^{t}\operatorname{tr}A(s)\,ds\right).
}
\]
En particular, si (\det\Phi(t_0)\ne0), el determinante no se anula en ningún tiempo del intervalo.

### 4.2 Demostración

En los puntos donde (\Phi) es invertible, la regla de Jacobi para la derivada del determinante da
\[
\frac{d}{dt}\det\Phi
=\det\Phi\,\operatorname{tr}(\Phi^{-1}\Phi').
\]
Al sustituir (\Phi'=A\Phi) y usar la invariancia cíclica de la traza,
\[
\operatorname{tr}(\Phi^{-1}A\Phi)=\operatorname{tr}(A),
\]
se obtiene
\[
(\det\Phi)'=\operatorname{tr}(A)\det\Phi.
\]
Esta ecuación escalar se integra y produce la fórmula en cualquier intervalo donde (\Phi) sea invertible. Si el determinante parte de un valor no nulo, la fórmula integrada impide que alcance cero en el primer tiempo en que pudiera dejar de ser invertible; por continuidad y continuación, la identidad vale en todo el intervalo.

Para la matriz normalizada (U(t,t_0)), resulta
\[
\det U(t,t_0)=
\exp\left(\int_{t_0}^{t}\operatorname{tr}A(s)\,ds\right)>0.
\]
Por tanto (U) es invertible.

**Interpretación limitada:** la traza controla el factor de cambio del volumen orientado infinitesimal del flujo lineal. La fórmula no afirma que se conserve volumen; eso ocurre cuando la traza es cero en todo instante.

## 5. Propiedades de la matriz de evolución

La unicidad de soluciones implica las identidades:
\[
U(t,t)=I,
\qquad
U(t,s)U(s,r)=U(t,r),
\qquad
U(t,s)^{-1}=U(s,t).
\]
La segunda identidad se verifica observando que ambos lados, como funciones de (t), resuelven el mismo problema matricial con el mismo dato inicial en (t=s). La tercera se obtiene al tomar (r=t) en la identidad de composición.

Estas propiedades hacen de (U(t,s)) una familia de operadores de evolución. En el caso no autónomo depende de ambos tiempos; no es, en general, una función de la diferencia (t-s).

## 6. Fórmula de variación de constantes

### 6.1 Enunciado

Si (A,b) son continuas y (U(t,t_0)) es la matriz fundamental normalizada del sistema homogéneo, la solución única de
\[
x'=A(t)x+b(t),\qquad x(t_0)=x_0
\]
es
\[
\boxed{
x(t)=U(t,t_0)x_0+
\int_{t_0}^{t}U(t,s)b(s)\,ds.
}
\]
Con una matriz fundamental no normalizada (\Phi(t)), la fórmula equivalente es
\[
x(t)=\Phi(t)\Phi(t_0)^{-1}x_0+
\Phi(t)\int_{t_0}^{t}\Phi(s)^{-1}b(s)\,ds.
\]

### 6.2 Demostración

Escríbase (x(t)=U(t,t_0)c(t)). Derivando:
\[
x'=A(t)U(t,t_0)c(t)+U(t,t_0)c'(t).
\]
Al comparar con (x'=A(t)x+b(t)), se cancela el primer término y queda
\[
c'(t)=U(t,t_0)^{-1}b(t),\qquad c(t_0)=x_0.
\]
Integrando,
\[
c(t)=x_0+\int_{t_0}^{t}U(s,t_0)^{-1}b(s)\,ds.
\]
La propiedad de composición implica
\[
U(t,t_0)U(s,t_0)^{-1}=U(t,s),
\]
y se obtiene la fórmula anunciada. La unicidad proviene del teorema de existencia y unicidad del apartado 2.

### 6.3 Separación conceptual

El término (U(t,t_0)x_0) es la evolución libre del dato inicial. La integral acumula la contribución del forzamiento aplicado en cada instante (s), transportada desde (s) hasta (t) por (U(t,s)). Esta interpretación no convierte las contribuciones en observaciones independientes: es una descomposición lineal exacta de la solución.

## 7. Coeficientes constantes y exponencial matricial

Sea ahora (A(t)=A\in\mathbb R^{n\times n}). Se define
\[
e^{At}=\sum_{k=0}^{\infty}\frac{t^kA^k}{k!}.
\]
La serie converge absolutamente y uniformemente en intervalos compactos en cualquier norma matricial submultiplicativa, pues
\[
\sum_{k=0}^{\infty}\frac{|t|^k\|A\|^k}{k!}
=e^{|t|\|A\|}.
\]
La convergencia uniforme de la serie derivada permite diferenciar término a término:
\[
\frac{d}{dt}e^{At}
=\sum_{k=1}^{\infty}\frac{k t^{k-1}A^k}{k!}
=Ae^{At}=e^{At}A.
\]
Además,
\[
e^{A0}=I,\qquad e^{At}e^{As}=e^{A(t+s)},\qquad
(e^{At})^{-1}=e^{-At}.
\]
Por unicidad,
\[
\boxed{x(t)=e^{A(t-t_0)}x_0}
\]
es la solución de (x'=Ax), (x(t_0)=x_0).

Para el sistema no homogéneo:
\[
\boxed{
x(t)=e^{A(t-t_0)}x_0+
\int_{t_0}^{t}e^{A(t-s)}b(s)\,ds.
}
\]

**Advertencia importante:** para una matriz variable (A(t)), no se puede escribir en general (U(t,t_0)=\exp(\int_{t_0}^{t}A(s)ds)). Esa fórmula simple requiere que las matrices (A(s)) conmuten entre sí para todos los tiempos pertinentes. En general se necesita la matriz de evolución definida por el problema matricial.

## 8. Estabilidad espectral para (x'=Ax)

El origen es un equilibrio del sistema homogéneo. En dimensión finita, las normas son equivalentes, por lo que las propiedades de estabilidad no dependen de la norma elegida.

### 8.1 Criterio de estabilidad de Lyapunov

El origen es estable si y solo si:
- todos los autovalores de (A) tienen parte real no positiva;
- cada autovalor con parte real cero es semisimple, es decir, sus bloques de Jordan complejos tienen tamaño uno.

**Razón mediante forma de Jordan.** Sobre un bloque de Jordan (J=\lambda I+N), con (N^m=0),
\[
e^{Jt}=e^{\lambda t}
\left(I+tN+\frac{t^2N^2}{2!}+\cdots+
\frac{t^{m-1}N^{m-1}}{(m-1)!}\right).
\]
Si (\operatorname{Re}\lambda<0), cada término polinómico multiplicado por (e^{\operatorname{Re}\lambda t}) permanece acotado y tiende a cero. Si (\operatorname{Re}\lambda=0) y el bloque es semisimple, el factor es acotado (oscilatorio o constante). Si un bloque sobre el eje imaginario tiene tamaño mayor que uno, aparece crecimiento polinómico. Si algún autovalor tiene parte real positiva, existe una dirección con crecimiento exponencial. La transformación de similitud solo cambia las cotas por constantes multiplicativas.

### 8.2 Criterio de estabilidad asintótica

El origen es asintóticamente estable si y solo si
\[
\boxed{\operatorname{Re}\lambda<0
\quad\text{para todo }\lambda\in\sigma(A).}
\]
La suficiencia se desprende de la fórmula de Jordan: todos los bloques decaen exponencialmente. La necesidad se desprende de que cualquier autovalor con parte real positiva produce una solución creciente, mientras que un autovalor sobre el eje imaginario impide que todas las soluciones tiendan a cero.

### 8.3 Tres ejemplos que separan los casos

**Ejemplo A — estabilidad asintótica.**
\[
A=\begin{pmatrix}-1&0\\0&-2\end{pmatrix},
\qquad
e^{At}=\begin{pmatrix}e^{-t}&0\\0&e^{-2t}\end{pmatrix}.
\]
Todas las soluciones convergen al origen.

**Ejemplo B — estabilidad sin estabilidad asintótica.**
\[
A=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad
e^{At}=\begin{pmatrix}\cos t&-\sin t\\
\sin t&\cos t\end{pmatrix}.
\]
Las soluciones no aumentan su norma, pero salvo la solución nula no convergen al origen. Los autovalores son (\pm i), semisimples.

**Ejemplo C — autovalor neutro defectivo e inestabilidad.**
\[
A=\begin{pmatrix}0&1\\0&0\end{pmatrix},
\qquad
e^{At}=\begin{pmatrix}1&t\\0&1\end{pmatrix}.
\]
La solución con (x(0)=(0,1)^T) es ((t,1)^T), no acotada. El autovalor cero tiene un bloque de Jordan de tamaño dos.

Estos ejemplos muestran por qué no basta con mirar solo las partes reales: en la frontera imaginaria hay que comprobar la estructura de Jordan.

## 9. Sistema afín constante y equilibrio

Para
\[
x'=Ax+b
\]
con (A,b) constantes, un equilibrio (x^*\) debe satisfacer
\[
Ax^*+b=0.
\]
Si (A) es invertible, existe un único equilibrio (x^*=-A^{-1}b). Al trasladar (y=x-x^*\), resulta (y'=Ay), de modo que su estabilidad se determina por el criterio espectral del apartado 8.

Si (A) es singular, puede no existir equilibrio o puede haber varios; no se debe asumir que el sistema afín siempre admite uno. Si existe uno, la dinámica de las perturbaciones respecto de él sigue siendo (y'=Ay).

## 10. Coeficientes variables: límites de los criterios espectrales instantáneos

Para (A=A(t)), el objeto correcto de estabilidad es la matriz de evolución (U(t,s)), no el espectro de una matriz congelada en un instante aislado. Que todos los autovalores de (A(t)) tengan parte real negativa para cada (t) no sustituye por sí solo una prueba de decaimiento uniforme de (U(t,s)).

Los sistemas periódicos requieren herramientas como la matriz de monodromía y la teoría de Floquet; esa estructura pertenece también a la entrada 5 del inventario y se comparará allí sin duplicar evidencia. Los sistemas no autónomos generales pueden requerir cotas uniformes, funciones de Lyapunov dependientes del tiempo u otras hipótesis adicionales.

## 11. Comparación con otras entradas del inventario

- **Entrada 1, EDO generales:** los sistemas lineales son una clase especial con estructura superpositiva y fórmula de evolución explícita en términos de una matriz fundamental.
- **Entrada 3, EDO no lineales:** la matriz (A=Df(x^*)) aparece al linealizar cerca de un equilibrio; el criterio espectral lineal es concluyente para equilibrios hiperbólicos bajo las hipótesis del teorema de linealización, pero no resuelve por sí solo casos con espectro sobre el eje imaginario.
- **Entrada 5, forzamiento periódico:** cuando (A(t)) es periódica, la evolución sobre un período se resume mediante la matriz de monodromía; esto es una estructura temporal adicional, no una clase disjunta.
- **Entrada 7, EDE:** los sistemas lineales estocásticos comparten la parte lineal, pero requieren espacio probabilístico, integrales estocásticas y nociones de solución distintas.
- **Entrada 8, Markov:** ecuaciones lineales sobre distribuciones pueden describir evolución probabilística; las restricciones de positividad y conservación de masa son estructuras adicionales que no pertenecen a cualquier sistema lineal.

## 12. Hipótesis, límites y cuestiones pendientes

1. La continuidad de (A,b) es suficiente para el problema clásico finito-dimensional; coeficientes medibles o integrables exigen formular soluciones absolutamente continuas y usar una teoría más general.
2. La fórmula de exponencial matricial directa se aplica a (A) constante; el caso variable requiere la matriz de evolución.
3. El espectro determina estabilidad para (A) constante, pero la semisimplicidad de los autovalores con parte real cero es indispensable para estabilidad no asintótica.
4. La estabilidad de sistemas no autónomos requiere análisis de (U(t,s)) y uniformidad temporal; no se deduce de espectros instantáneos aislados.
5. El análisis de sensibilidad respecto de parámetros, perturbaciones de matriz y pseudospectros queda pendiente.
6. Las demostraciones de la forma de Jordan y de todos los resultados de estabilidad pueden ampliarse a una exposición algebraica independiente; aquí se da el argumento estructural por bloques y se deja la prueba lineal-algebraica completa para la auditoría transversal.
7. No se estudian todavía controlabilidad, observabilidad, realizaciones, sistemas de entrada-salida ni teoría de operadores; no deben incorporarse como si fueran teoremas básicos de esta ficha sin ampliar el alcance.

## 13. Evaluación D/H/T/P/E/L/C/R

| Indicador | Estado | Evidencia y pendiente |
|---|---|---|
| D — Definición | VERIFICADO | Sistema homogéneo/no homogéneo, datos, matriz fundamental y evolución definidos en §§2–3. |
| H — Hipótesis | VERIFICADO para los teoremas enunciados | Continuidad, dimensión finita, intervalos y condiciones espectrales explícitas en §§2, 4, 6 y 8. No implica agotar hipótesis generalizadas. |
| T — Teoría | PARCIAL | Matriz fundamental, Liouville, variación de constantes, exponencial y estabilidad constante; faltan sensibilidad paramétrica y teoría no autónoma uniforme. |
| P — Pruebas | PARCIAL | Se desarrollan pruebas de representación homogénea, Liouville, variación de constantes y exponencial; el criterio espectral se justifica por bloques de Jordan, pero se reserva una prueba lineal-algebraica ampliada. |
| E — Ejemplos | VERIFICADO a nivel ilustrativo | Tres matrices distinguen estabilidad asintótica, estabilidad neutral e inestabilidad; caso afín singular señalado. |
| L — Límites | VERIFICADO para el alcance declarado | Se explicitan restricciones de coeficientes constantes, conmutatividad, semisimplicidad y tiempo variable. |
| C — Comparación | PARCIAL | Contraste con entradas 1, 3, 5, 7 y 8; falta matriz transversal completa de las 17. |
| R — Referencias | PARCIAL | Fuentes universitarias con secciones identificadas; falta revisión bibliográfica más extensa y paginación de cada afirmación auxiliar. |

## 14. Referencias académicas de verificación

1. Jens Lorenz, University of New Mexico, *Introduction to Ordinary Differential Equations*, §2.4 «An Estimate of (e^{At})», §2.5 «The System (x'=Ax+b(t))», §3.1 «Fundamental Matrices; Liouville’s Theorem» y §3.2 «Inhomogeneous Linear Systems». https://math.unm.edu/~lorenz/462/h.pdf
2. Joseph M. Mahaffy, San Diego State University, *Linear Systems and Fundamental Solution*, secciones «Fundamental Matrices», «Linear Nonhomogeneous System» y «Variation of Constants Formula». https://jmahaffy.sdsu.edu/courses/f19/math537/beamer/fundsol.pdf
3. MIT OpenCourseWare, 18.03SC, *Matrix Exponentials*, recursos asociados a matrices fundamentales, existencia/unicidad, Wronskiano y variación de parámetros. https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-iv-first-order-systems/matrix-exponentials/
4. University of Arizona, *Mathematical Modeling*, apéndice «Ordinary Differential Equations», sección sobre sistemas lineales y exponencial matricial. https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/appendix-ordinary-differential-equations/

## 15. Dictamen de esta entrega

Quedan desarrollados los fundamentos de sistemas lineales finito-dimensionales con coeficientes continuos y el criterio espectral completo para sistemas autónomos de coeficientes constantes, incluyendo la condición de semisimplicidad en el eje imaginario.

**No se declara cerrada la entrada 2.** Continúan pendientes el estudio profundo de sensibilidad y perturbaciones espectrales, el desarrollo de la teoría de estabilidad uniforme para coeficientes variables, las hipótesis generalizadas de regularidad, una prueba algebraica ampliada del criterio de Jordan y una comparación transversal final.

La investigación de las 17 entradas continúa abierta. No se pasa aún al catálogo de funciones, funcionales u operadores ni a las arquitecturas matemáticas heredadas.
