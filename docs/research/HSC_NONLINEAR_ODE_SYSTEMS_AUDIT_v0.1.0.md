# H-SC — Auditoría profunda de sistemas no lineales de EDO

**Versión:** 0.1.0  
**Fecha:** 2026-12-15  
**Inventario:** entrada 3 de 17 — sistemas no lineales de ecuaciones diferenciales ordinarias.  
**Estado:** desarrollo teórico sustantivo inicial; no cierra la entrada 3 ni el ciclo profundo de las 17 familias.  
**Alcance:** matemáticas generales y análisis no predictivo. No se ajustan modelos, no se procesan secuencias históricas ni se seleccionan resultados futuros.

## 1. Pregunta y delimitación

Se estudia el problema autónomo
\[
\dot x=f(x),\qquad x(0)=x_0,\qquad f:U\subseteq\mathbb R^n\to\mathbb R^n,
\]
y, cuando corresponda, su extensión no autónoma
\[
\dot x=f(t,x).
\]

La pregunta central es cómo la no linealidad modifica la existencia, unicidad, evolución, estructura de equilibrios, estabilidad, invariantes y comportamiento asintótico respecto de los sistemas lineales y afines.

«No lineal» significa que el campo no satisface, en general, la propiedad de superposición. No significa por sí mismo caos, complejidad, inestabilidad ni mayor capacidad descriptiva.

Se conservan como fundamentos generales de la entrada 1 las demostraciones ya archivadas de Peano, Picard–Lindelöf, Grönwall y continuación. Esta ficha los aplica a campos no lineales y profundiza en resultados cualitativos propios; no duplica ni sustituye las auditorías anteriores.

## 2. Espacio de estados, soluciones y buena formulación

Sea \(U\) abierto y \(f\in C^1(U,\mathbb R^n)\). Para cada \(x_0\in U\), la continuidad y la regularidad local Lipschitz de \(f\) garantizan una solución clásica local única. La solución maximal define un intervalo maximal de existencia, que puede tener extremos finitos.

La regularidad \(C^1\) es suficiente para Lipschitz local, pero no es la hipótesis mínima de todos los teoremas de existencia y unicidad. Para campos continuos, Peano garantiza existencia local bajo las condiciones compactas ya documentadas, pero no unicidad.

Una solución maximal puede dejar de existir en tiempo finito porque:
- su norma crece sin límite;
- se aproxima a la frontera del dominio \(U\);
- o abandona todo compacto contenido en \(U\).

El principio de continuación ya demostrado precisa que, si el extremo maximal es finito e interior al intervalo temporal y la trayectoria permanece en un compacto contenido en \(U\), entonces puede prolongarse. Por tanto, «explosión» no debe usarse como sinónimo de cualquier fallo de prolongación: también importa la frontera del dominio.

### 2.1 Condición suficiente de existencia global

Si \(U=\mathbb R^n\), \(f(t,x)\) es localmente Lipschitz en \(x\) y existe una cota de crecimiento
\[
\|f(t,x)\|\le a(t)+b(t)\|x\|,
\]
con \(a,b\) localmente integrables en cada intervalo temporal compacto, la desigualdad de Grönwall proporciona una cota finita de la solución en todo intervalo temporal finito. Junto con el principio de continuación, esto impide la explosión en tiempo finito y permite existencia global hacia adelante.

La condición es suficiente, no necesaria. Campos con crecimiento superlineal pueden tener soluciones globales en algunos estados o regiones; otros producen explosión. Debe analizarse el sistema concreto.

## 3. Equilibrios y linealización local

Un punto \(x^*\in U\) es equilibrio si
\[
f(x^*)=0.
\]
La ecuación de equilibrio es ahora un sistema algebraico no lineal. Puede tener ningún equilibrio, uno o varios, un continuo de equilibrios o soluciones aisladas. No existe una fórmula general equivalente a resolver \(Ax+b=0\).

Trasladando \(y=x-x^*\), se obtiene
\[
\dot y=f(x^*+y).
\]
Si \(f\) es diferenciable,
\[
f(x^*+y)=Ay+r(y),\qquad
A=Df(x^*),\qquad
\lim_{\|y\|\to0}\frac{\|r(y)\|}{\|y\|}=0.
\]
El sistema lineal
\[
\dot y=Ay
\]
es la linealización en el equilibrio. Es una aproximación local de primer orden; no es la dinámica no lineal completa.

### 3.1 Criterio indirecto de estabilidad

Para \(f\in C^1\) cerca de \(x^*\):

- Si todos los autovalores de \(A\) tienen parte real estrictamente negativa, \(x^*\) es localmente asintóticamente estable.
- Si al menos un autovalor tiene parte real estrictamente positiva, \(x^*\) es inestable.
- Si ningún autovalor tiene parte real positiva, pero existe alguno con parte real cero, la linealización por sí sola no decide la estabilidad.
- Si el espectro no contiene autovalores con parte real cero, el equilibrio es hiperbólico y se aplica el teorema de Hartman–Grobman.

La condición de hiperbolicidad excluye el eje imaginario completo, no solo el autovalor cero. El criterio espectral es local; no demuestra estabilidad global ni describe por sí solo otros equilibrios o atractores.

### 3.2 Teorema de Hartman–Grobman

Si \(f\in C^1\), \(x^*\) es equilibrio y \(A=Df(x^*)\) no tiene autovalores con parte real cero, existe una equivalencia topológica local entre el flujo no lineal y el flujo de su linealización. En la formulación de conjugación local, un homeomorfismo lleva las trayectorias cercanas del sistema no lineal a las del sistema lineal y conserva la parametrización temporal en los intervalos donde ambas están definidas.

El resultado es topológico, no una igualdad de trayectorias ni una preservación general de distancias, ángulos, energía o tasas exponenciales. No se aplica directamente a equilibrios no hiperbólicos.

## 4. Método directo de Lyapunov

Sea \(x^*\) un equilibrio y \(V\) una función continuamente diferenciable en un entorno de \(x^*\), con
\[
V(x^*)=0,\qquad V(x)>0\quad(x\ne x^*).
\]
Su derivada a lo largo de las soluciones es
\[
\dot V(x)=\nabla V(x)\cdot f(x).
\]

### 4.1 Teorema de estabilidad

Si \(V\) es positiva definida y \(\dot V\le0\) en un entorno de \(x^*\), entonces \(x^*\) es estable en el sentido de Lyapunov.

Si además \(\dot V<0\) para todo \(x\ne x^*\) suficientemente próximo, entonces \(x^*\) es localmente asintóticamente estable.

La idea de la demostración es que los subniveles suficientemente pequeños de \(V\) forman vecindades atrapadas: como \(V\) no aumenta, una trayectoria que comienza en uno de esos subniveles no puede cruzar su frontera de nivel. Si la derivada es estrictamente negativa fuera del equilibrio, \(V\) disminuye a lo largo de toda trayectoria no estacionaria y se obtiene atracción local bajo las hipótesis regulares del teorema.

Si \(V\) es radialmente no acotada y positiva definida en \(\mathbb R^n\), y \(\dot V\) es negativa definida globalmente, se obtiene estabilidad asintótica global. La propiedad radialmente no acotada hace compactos los subniveles y ayuda a impedir escape a infinito en tiempo finito.

### 4.2 Principio de invariancia de LaSalle

La condición \(\dot V\le0\) no implica por sí sola que toda solución converja al equilibrio. En un conjunto positivamente invariante y compacto donde \(V\) no aumenta, el principio de LaSalle establece que las trayectorias se aproximan al mayor conjunto invariante contenido en
\[
E=\{x:\dot V(x)=0\}.
\]

Si ese mayor conjunto invariante es únicamente el equilibrio, se obtiene atracción hacia él. Si contiene otros puntos, órbitas o conjuntos invariantes, LaSalle no autoriza a concluir convergencia a un único equilibrio.

### 4.3 Invariantes y conservación

Una función \(H\in C^1(U)\) es primera integral si
\[
\nabla H(x)\cdot f(x)=0
\]
en el dominio considerado. Entonces \(H(x(t))\) permanece constante a lo largo de cada solución.

Una primera integral puede restringir las trayectorias a conjuntos de nivel, pero no implica por sí sola estabilidad asintótica: si la energía se conserva, no hay descenso de esa energía hacia un equilibrio. Conservación, estabilidad y atracción son propiedades distintas.

## 5. Dinámica planar y órbitas periódicas

En dimensión dos existen resultados cualitativos especiales que no se extienden sin más a dimensiones mayores.

### 5.1 Teorema de Poincaré–Bendixson

Para un sistema autónomo planar suficientemente regular, si una trayectoria positiva es precompacta y su conjunto \(\omega\)-límite es no vacío y no contiene equilibrios, ese conjunto límite es una órbita periódica.

La hipótesis de dimensión dos es esencial para esta forma del resultado. No permite concluir que los sistemas de dimensión tres o superior deban converger a equilibrios u órbitas periódicas.

### 5.2 Criterio de Bendixson–Dulac

Sea \(D\subset\mathbb R^2\) simplemente conexo, \(f=(P,Q)\) suficientemente diferenciable y \(B\) una función de clase adecuada en \(D\). Si
\[
\frac{\partial(BP)}{\partial x}
+\frac{\partial(BQ)}{\partial y}
\]
tiene signo estricto constante en \(D\), no existe una órbita periódica contenida por completo en \(D\).

El criterio excluye órbitas periódicas dentro de la región indicada; no demuestra que exista un equilibrio, ni que todas las trayectorias converjan, ni que el resultado valga fuera de \(D\).

## 6. Bifurcaciones y cambios cualitativos

Considérese una familia parametrizada
\[
\dot x=f(x,\mu).
\]
Una bifurcación es un cambio cualitativo de la estructura dinámica al variar \(\mu\), por ejemplo, el nacimiento o desaparición de equilibrios o de órbitas periódicas.

### 6.1 Persistencia de equilibrios

Si \(f(x^*,\mu^*)=0\), \(f\) es suficientemente diferenciable y \(D_xf(x^*,\mu^*)\) es invertible, el teorema de la función implícita garantiza una rama local única y diferenciable de equilibrios \(x^*(\mu)\). Si el equilibrio es hiperbólico, su tipo de estabilidad local persiste para parámetros suficientemente próximos.

Por tanto, una bifurcación local de equilibrios requiere que falle la invertibilidad del Jacobiano; para un sistema cuadrado, esto significa que cero es autovalor. Un cambio de estabilidad también requiere que algún autovalor alcance el eje imaginario.

### 6.2 Tipos representativos

- **Silla-nodo:** dos equilibrios colisionan y desaparecen o aparecen al variar el parámetro; exige condiciones de no degeneración.
- **Transcrítica:** dos ramas de equilibrios se cruzan e intercambian estabilidad; requiere la estructura y no degeneración correspondientes.
- **Horquilla (pitchfork):** una rama se divide en ramas simétricas bajo hipótesis de simetría y no degeneración; no es una forma genérica sin esas condiciones.
- **Hopf:** un par simple de autovalores complejos conjugados cruza transversalmente el eje imaginario con frecuencia no nula. Bajo las condiciones adicionales de regularidad y coeficiente de Lyapunov de primer orden no nulo, aparece una pequeña órbita periódica.

Los nombres de las bifurcaciones no sustituyen sus hipótesis. La presencia de autovalores críticos es una señal necesaria en los teoremas locales correspondientes, no una prueba suficiente de que ocurra una bifurcación concreta.

## 7. Sensibilidad y ecuación variacional

Para una solución \(x(t)\) de \(\dot x=f(x)\), la variación infinitesimal \(\xi(t)\) respecto del dato inicial satisface
\[
\dot\xi(t)=Df(x(t))\,\xi(t).
\]
Esta es una ecuación lineal no autónoma a lo largo de la trayectoria de referencia. Su matriz de evolución describe la sensibilidad de primer orden a perturbaciones iniciales mientras la aproximación diferencial sea válida.

Si el campo depende de un parámetro \(\mu\), la sensibilidad \(S(t)=\partial x(t,\mu)/\partial\mu\), cuando existe, satisface
\[
\dot S=D_xf(x(t,\mu),\mu)S+
\partial_\mu f(x(t,\mu),\mu),
\]
con la condición inicial derivada del dato inicial parametrizado.

La amplificación de perturbaciones en un intervalo finito no prueba por sí sola caos. Para afirmar caos se requiere una definición precisa y condiciones verificables; una trayectoria irregular en una gráfica o una simulación no es demostración.

## 8. Ejemplos y contraejemplos analíticos

### 8.1 Ecuación logística: dos equilibrios

\[
\dot x=x(1-x).
\]
Los equilibrios son \(x^*=0\) y \(x^*=1\). Como \(f'(x)=1-2x\), el equilibrio cero es inestable y el equilibrio uno es localmente asintóticamente estable. La solución explícita, para datos donde está definida, es
\[
x(t)=\frac{1}{1+ce^{-t}},
\]
con \(c\) fijada por el dato inicial. Este ejemplo ilustra el análisis de equilibrios y la diferencia entre estabilidad local y comportamiento de otras regiones; no representa datos ni una aplicación H-SC.

### 8.2 Linealización inconclusa: tres campos con el mismo Jacobiano

Considérense en una dimensión:
\[
\dot x=0,\qquad
\dot x=-x^3,\qquad
\dot x=x^3.
\]
Los tres tienen equilibrio en cero y derivada \(f'(0)=0\). Sin embargo:
- el primer campo deja cada punto fijo; el origen es estable, pero no atractivo desde puntos distintos;
- el segundo tiene origen asintóticamente estable, aunque no exponencialmente estable;
- el tercero tiene origen inestable.

El mismo Jacobiano nulo no distingue estos tres comportamientos. Esto demuestra por qué los casos no hiperbólicos exigen análisis no lineal de orden superior o métodos como Lyapunov.

Para \(\dot x=-x^3\), una solución con dato \(x_0\) es
\[
x(t)=\frac{x_0}{\sqrt{1+2x_0^2t}},\qquad t\ge0.
\]
La función \(V(x)=x^2\) satisface \(\dot V=-2x^4<0\) para \(x\ne0\), lo que certifica estabilidad asintótica. El decaimiento es algebraico, no exponencial.

### 8.3 Explosión en tiempo finito

\[
\dot x=x^2,\qquad x(0)=x_0>0,
\]
tiene solución
\[
x(t)=\frac{x_0}{1-x_0t}
\]
hasta su tiempo maximal finito \(t=1/x_0\). El campo es suave y localmente Lipschitz, pero no satisface una cota global de crecimiento a lo sumo lineal. La buena formulación local no garantiza existencia global.

### 8.4 Estabilidad sin atracción

El sistema planar
\[
\dot x=-y,\qquad \dot y=x
\]
conserva \(V=x^2+y^2\). El origen es estable, pero las soluciones no nulas recorren órbitas circulares y no convergen al origen. La derivada \(\dot V=0\) no es negativa definida; LaSalle identifica el conjunto invariante, no una atracción inexistente.

## 9. Comparación con sistemas lineales y afines

| Aspecto | Lineal/afín | No lineal |
|---|---|---|
| Ecuación | \(Ax\) o \(Ax+b\) | Campo general \(f(x)\) |
| Superposición | Sí para el homogéneo lineal | No en general |
| Equilibrios | Sistema algebraico lineal | Ceros de \(f\); puede haber múltiples o ninguno |
| Solución explícita | Exponencial matricial en coeficientes constantes | No suele existir fórmula cerrada |
| Estabilidad | Criterio espectral exacto en el caso lineal autónomo | Jacobiano local solo concluyente bajo hipótesis como hiperbolicidad; Lyapunov y otros métodos para más casos |
| Estructura global | Restringida por linealidad | Puede incluir ciclos, múltiples atractores y bifurcaciones |
| Riesgo principal | Confundir estabilidad local con global o espectro instantáneo con evolución | Extrapolar linealización local, ignorar explosión o asumir convergencia sin prueba |

La linealización conecta las familias, pero no las hace equivalentes globalmente. El análisis no lineal debe conservar explícitamente los términos residuales y las hipótesis del teorema aplicado.

## 10. Compatibilidad formal con A.1 y límites H-SC

La teoría no lineal está definida sobre un espacio de estados y un campo \(f\). Para relacionarla con A.1 habría que justificar, sin presuponerlo:
- qué estructura semántica constituye el estado matemático;
- qué espacio y topología representan esa estructura;
- cómo se construye una transformación desde la estructura semántica a ese espacio;
- qué regularidad tiene el campo no lineal y por qué;
- qué significado, si alguno, poseen los equilibrios, invariantes y órbitas en el objeto investigado.

A.1 no demuestra que las estructuras semánticas sean vectores reales ni que admitan derivadas. Una representación en grafos, hipergrafos, espacios discretos, variedades o espacios vectoriales exige una justificación específica. La elección de coordenadas y la agregación pueden perder distinciones semánticas.

La no linealidad no recupera información que una transformación inicial haya colapsado. Si dos estructuras distintas producen el mismo estado matemático y la evolución es determinista y única, ambas generan la misma trayectoria desde ese estado. Tampoco se infieren relaciones semánticas o causales a partir de una interacción algebraica elegida.

Por ello, el dictamen es: **teoría matemática general desarrollada; compatibilidad con H-SC no demostrada**. No se selecciona esta familia ni ninguna ecuación como modelo de la investigación.

## 11. Límites y cuestiones pendientes

1. La ficha no desarrolla todas las variantes de existencia para campos medibles, discontinuos o soluciones débiles.
2. No contiene una monografía completa de variedades estable/inestable/central, teoría de atractores, índices topológicos ni bifurcaciones de codimensión superior.
3. Los criterios de Lyapunov y LaSalle dependen de sus hipótesis de regularidad, invariancia, compacidad y positividad; no deben usarse fuera de ellas.
4. Poincaré–Bendixson es planar y no debe extrapolarse a dimensión tres o superior.
5. Hartman–Grobman solo ofrece equivalencia local topológica cerca de equilibrios hiperbólicos.
6. Los ejemplos exactos ilustran propiedades particulares; no prueban teoremas generales.
7. La bibliografía seleccionada no constituye todavía una auditoría exhaustiva capítulo-teorema.
8. La compatibilidad semántica, la definición de funciones arquitectónicas y cualquier evaluación empírica pertenecen a etapas posteriores y están bloqueadas hasta completar el ciclo profundo de las 17 entradas.

## 12. Evaluación D/H/T/P/E/L/C/R

| Indicador | Estado | Evidencia y pendiente |
|---|---|---|
| D — Definición | VERIFICADO para el alcance de esta ficha | Campo, equilibrio, linealización, invariancia y órbitas definidos. |
| H — Hipótesis | PARCIAL | Se explicitan las hipótesis de los resultados centrales; faltan variantes y auditoría exhaustiva por subcaso. |
| T — Teoría | PARCIAL | Equilibrios, linealización, Lyapunov, LaSalle, resultados planares, bifurcaciones y sensibilidad; faltan subteorías completas. |
| P — Pruebas | PARCIAL | Se dan argumentos de Lyapunov y derivaciones de ejemplos; no se reproducen las demostraciones completas de Hartman–Grobman, Poincaré–Bendixson y Hopf. |
| E — Ejemplos | VERIFICADO a nivel analítico ilustrativo | Ejemplos exactos de equilibrios, no hiperbolicidad, explosión, conservación y estabilidad no atractiva. |
| L — Límites | VERIFICADO para el alcance declarado | Se explicitan alcance local, no hiperbolicidad, dimensión planar, hipótesis de invariancia y explosión. |
| C — Comparación | PARCIAL | Contraste con sistemas lineales/afines; falta matriz transversal actualizada con las 17 fichas profundas. |
| R — Referencias | PARCIAL | Fuentes académicas y secciones identificadas; falta auditoría integral de cada teorema y sus variantes. |

## 13. Referencias académicas de verificación

1. J. Arino, *Fundamental Theory of Ordinary Differential Equations*, sección 4.3, teorema de Hartman–Grobman. https://julien-arino.github.io/assets/pdf/courses/math8430_lecture_notes.pdf
2. João P. Hespanha, *Advanced Undergraduate Topics in Control Systems*, Lecture 15, “Lyapunov Stability” y “LaSalle’s Invariance Principle”. https://web.ece.ucsb.edu/~hespanha/published/allugtopics-20260322.pdf
3. MIT, *Underactuated Robotics*, capítulo 9, “Lyapunov Analysis”, sección “LaSalle’s Theorem”. https://underactuated.mit.edu/lyapunov.html
4. The Ohio State University, *Class Notes*, sección 31, “The Poincaré–Bendixson theorem”. https://people.math.osu.edu/costin.9/6411-14/Classnotes.pdf
5. University of Minnesota Duluth, *Introduction to Dynamical Systems*, “Two-dimensional flows”, Poincaré–Bendixson y criterio de Bendixson. https://www.d.umn.edu/~mhampton/DynSys/PlanarFlows/
6. University of Nebraska–Lincoln, *ODE Project*, capítulo “The Hopf Bifurcation”, teorema 6.7.7 y ejemplos de bifurcación. https://mathbooks.unl.edu/DifferentialEquations/nonlinear04.html
7. WJ Maths, *Ordinary Differential Equations*, sección 13.1, persistencia de equilibrios y condición de singularidad del Jacobiano para bifurcación local. https://wjmaths.com/courses/ordinary-differential-equations/build/odesu84.html

## 14. Dictamen de esta entrega

Se desarrolló una ficha teórica de sistemas no lineales de EDO que amplía la comparación inicial y conecta, sin confundirlas, la linealización local, la estabilidad de Lyapunov, la invariancia, los resultados planares, las bifurcaciones y la sensibilidad.

**No se declara cerrada la entrada 3.** Permanecen pendientes demostraciones completas de varios teoremas, teoría cualitativa más extensa, contraejemplos adicionales, referencias exhaustivas y comparación transversal.

**No se declara cerrado el ciclo de las 17 entradas.** La siguiente entrada de la secuencia será la 4, mapas y ecuaciones en diferencias, una vez archivada y revisada esta entrega. La puerta de cierre de la investigación de funciones y operadores sigue vigente. A.1, los documentos previos y los archivos fuente permanecen intactos.
