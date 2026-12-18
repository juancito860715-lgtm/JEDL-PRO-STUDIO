# Entrada 4 — Auditoría teórica de mapas y sistemas en diferencias

**Versión:** 0.1.0 (reconstrucción consolidada)  
**Fecha:** 2026-12-18  
**Estado:** borrador matemático consolidado.  
**Alcance:** estudio matemático autónomo de mapas, iteraciones y sistemas en diferencias. No desarrolla aplicaciones a corpus, secuencias históricas, predicción ni selección de candidatos.

## 0. Procedencia documental

Se revisó el árbol Git recursivo de la rama main del repositorio juancito860715-lgtm/JEDL-PRO-STUDIO: 1.106 rutas, respuesta no truncada. También se consultó la lista de ramas. No se encontró un archivo que corresponda inequívocamente a «Entrada 4 — Auditoría teórica de mapas y sistemas en diferencias».

Se localizaron antecedentes relacionados, que se conservan sin modificación:
- docs/research/HSC_DYNAMICAL_SYSTEMS_CLASSIFICATION_v0.1.0.md
- docs/research/HSC_DYNAMICAL_SYSTEMS_CLASSIFICATION_v0.1.1.md
- docs/research/HSC_AFFINE_LINEAR_SYSTEMS_AUDIT_v0.1.0.md

Estos documentos no se identifican como el original de Entrada 4 y no se sobrescriben. Esta versión se crea como reconstrucción consolidada de las cinco fases desarrolladas en la conversación y de las correcciones matemáticas y bibliográficas registradas. No es posible afirmar una comparación línea por línea con un original ausente ni preservar literalmente contenido fuente no localizado.

## 1. Objeto, alcance y convenciones

Se estudian mapas discretos y sistemas en diferencias:
\[
x_{n+1}=F(x_n),
\]
donde \(X\) es un espacio de estados y \(F:X\to X\). Si se trabaja sobre un subconjunto \(D\), debe comprobarse que las iteraciones están definidas; una condición suficiente es \(F(D)\subseteq D\).

Se define \(F^0=\operatorname{id}\) y \(F^{n+1}=F\circ F^n\). La órbita positiva de \(x\) es \(\{F^n(x):n\geq0\}\). La continuidad no es necesaria para definir iteradas de un mapa total, pero interviene en los teoremas de estabilidad y dinámica topológica.

Un punto fijo satisface \(F(x^*)=x^*\). Un punto periódico tiene un período positivo \(k\) tal que \(F^k(x)=x\); el período mínimo es el menor entero positivo con esa propiedad.

Se distinguen estabilidad de Lyapunov, estabilidad asintótica y exponencial; estabilidad local y global; resultados lineales y no lineales; conjugación y semiconjugación; teoremas, demostraciones, ejemplos analíticos y experimentos numéricos. No se elige de antemano una ecuación ni una familia dinámica.

## 2. Fase 1 — Sistemas lineales y afines en tiempo discreto

### 2.1 Sistema lineal homogéneo

Para
\[
x_{n+1}=Ax_n,\qquad A\in\mathbb R^{d\times d},
\]
la solución iterada es \(x_n=A^n x_0\).

El origen es globalmente asintóticamente estable si y solo si
\[
\rho(A)<1,
\]
donde \(\rho(A)\) es el radio espectral. Equivalentemente, \(A^n\to0\).

La estabilidad de Lyapunov ordinaria equivale a
\[
\sup_{n\geq0}\|A^n\|<\infty.
\]
En dimensión finita esto ocurre si todos los autovalores tienen módulo menor o igual que uno y los bloques de Jordan asociados a autovalores de módulo uno tienen tamaño uno. Un bloque no trivial sobre el círculo unidad produce crecimiento polinómico y destruye la estabilidad.

### 2.2 Sistemas afines

Para
\[
x_{n+1}=Ax_n+b,
\]
se tiene
\[
F^n(x)=A^n x+\sum_{j=0}^{n-1}A^j b.
\]
Un equilibrio satisface
\[
(I-A)x^*=b.
\]
Existe si y solo si \(b\in\operatorname{Im}(I-A)\). Si existe, es único cuando \(I-A\) es invertible. Si \(x_0^*\) es un equilibrio, el conjunto completo es
\[
x_0^*+\ker(I-A).
\]
La traslación \(y=x-x^*\) convierte la dinámica en \(y_{n+1}=Ay_n\).

### 2.3 Norma equivalente contractiva

Si \(\rho(A)<1\), se escogen
\[
\rho(A)<s<r<1.
\]
Existe \(C>0\) tal que
\[
\|A^n\|_2\leq Cs^n,\qquad n\geq0.
\]
La cota se deduce de la forma de Jordan o de una estimación equivalente de potencias.

Defínase
\[
\|x\|_*=\sup_{n\geq0}r^{-n}\|A^nx\|_2.
\]
Entonces
\[
\|x\|_2\leq\|x\|_*\leq C\|x\|_2,
\]
por lo que es una norma equivalente, y
\[
\|Ax\|_*\leq r\|x\|_*.
\]
Así, \(A\) es contractiva en una norma equivalente.

## 3. Fase 2 — Contracciones, Banach, Stein y Lyapunov

### 3.1 Teorema del punto fijo de Banach

Sea \((X,d)\) completo y \(T:X\to X\) una contracción: existe \(0\leq L<1\) tal que
\[
d(Tx,Ty)\leq Ld(x,y).
\]
Existe un único punto fijo \(p\), y para todo \(x_0\), la iteración \(x_{n+1}=T(x_n)\) converge a \(p\).

La demostración utiliza
\[
d(x_{n+1},x_n)\leq L^n d(x_1,x_0)
\]
y la suma geométrica para probar que la sucesión es de Cauchy. Entre las cotas de error:
\[
d(T^n x_0,p)\leq L^n d(x_0,p),
\qquad
d(T^n x_0,p)\leq\frac{L^n}{1-L}d(Tx_0,x_0).
\]
Si alguna potencia \(T^k\) es contractiva, tiene un único punto fijo que también es fijo para \(T\). Para deducir convergencia de toda la sucesión de iteraciones de \(T\), se utiliza además la continuidad de \(T\).

### 3.2 Ecuación discreta de Stein

Considérese
\[
A^TPA-P=-Q,\qquad P=P^T,\quad Q=Q^T>0.
\]
Si \(\rho(A)<1\), existe una solución positiva definida única:
\[
P=\sum_{j=0}^{\infty}(A^T)^jQA^j.
\]
Recíprocamente, si existen \(P>0\) y \(Q>0\) que satisfacen la ecuación, entonces \(\rho(A)<1\). Esto caracteriza la estabilidad de Schur de la matriz.

### 3.3 Criterio de Lyapunov

Sea \(F(x^*)=x^*\) y \(V\) continua y positiva definida respecto de \(x^*\), con \(V(x^*)=0\). Defínase
\[
\Delta V(x)=V(F(x))-V(x).
\]
La condición \(\Delta V\leq0\) indica que \(V\) no aumenta; por sí sola no garantiza convergencia al equilibrio.

Una formulación suficiente para estabilidad asintótica local requiere un entorno donde \(V\) esté definida, subniveles suficientemente pequeños contenidos en ese entorno, compacidad de los subniveles pertinentes, invariancia positiva y disminución estricta fuera del equilibrio:
\[
\Delta V(x)<0,\qquad x\ne x^*.
\]
La positividad definida y la elección de subniveles pequeños permiten controlar la permanencia en entornos arbitrariamente pequeños; la invariancia impide que la órbita abandone la región donde se aplica el argumento.

### 3.4 Principio de invariancia de LaSalle discreto

En un conjunto compacto \(K\) positivamente invariante, si \(F\) y \(V\) son continuas y \(\Delta V\leq0\), los conjuntos límite de las trayectorias quedan contenidos en el mayor conjunto invariante apropiado dentro de
\[
E=\{x\in K:\Delta V(x)=0\}.
\]
No se concluye necesariamente convergencia a un único punto. Ejemplo: \(F(x)=-x\), \(V(x)=x^2\); \(V\) permanece constante, pero una órbita no nula alterna entre dos puntos.

## 4. Fase 3 — Ciclos periódicos, mapas de retorno y bifurcaciones

### 4.1 Mapa de retorno y monodromía

Para una órbita de período mínimo \(k\),
\[
p_0\mapsto p_1\mapsto\cdots\mapsto p_{k-1}\mapsto p_0,
\]
el mapa de retorno es \(G=F^k\). Si \(F\) es diferenciable,
\[
M=DG(p_0)=DF(p_{k-1})\cdots DF(p_1)DF(p_0).
\]
Los autovalores de \(M\) son los multiplicadores. Si todos tienen módulo menor que uno, la órbita es localmente asintóticamente estable. Si alguno tiene módulo mayor que uno, es inestable. Si hay multiplicadores dentro y fuera del círculo unidad, se obtiene una estructura de tipo silla cuando los restantes no son críticos. Si alguno tiene módulo uno, la linealización no decide por sí sola el comportamiento no lineal.

### 4.2 Bifurcaciones

Un multiplicador crítico no demuestra por sí solo una bifurcación genérica.

- **Saddle-node/fold:** multiplicador \(+1\), transversalidad respecto del parámetro y no degeneración cuadrática.
- **Transcritical:** multiplicador \(+1\), condiciones de derivadas que producen cruce e intercambio de estabilidad de dos ramas.
- **Pitchfork:** multiplicador \(+1\), degeneración adicional; una simetría apropiada suele organizar las ramas simétricas y debe especificarse la estructura que la preserva.
- **Flip/duplicación de período:** multiplicador \(-1\), cruce transversal y no degeneración no lineal.
- **Neimark–Sacker:** par complejo conjugado sobre el círculo unidad, transversalidad, no resonancia y no degeneración del coeficiente correspondiente.

Para una familia escalar \(x_{n+1}=f(x_n;\mu)\), en un punto fijo crítico:
\[
f(x_0;\mu_0)=x_0,\qquad f_x(x_0;\mu_0)=1.
\]
Condiciones típicas de transcritical:
\[
f_\mu=0,\qquad f_{x\mu}\ne0,\qquad f_{xx}\ne0.
\]
Condiciones típicas de pitchfork:
\[
f_\mu=0,\quad f_{xx}=0,\quad f_{x\mu}\ne0,\quad f_{xxx}\ne0.
\]
Las derivadas se evalúan en \((x_0,\mu_0)\), y la regularidad requerida debe declararse en el teorema aplicado.

### 4.3 Estabilidad local y global

La estabilidad local no implica estabilidad global. Un mapa puede contraer cerca del origen y expandir fuera de esa región; trayectorias iniciales suficientemente cercanas pueden converger mientras otras trayectorias lejanas no lo hacen.

## 5. Fase 4 — Sensibilidad, caos y entropía

### 5.1 Sensibilidad

Un mapa \(F:X\to X\) en un espacio métrico presenta sensibilidad si existe \(\delta>0\) tal que para todo \(x\) y todo entorno \(U\) de \(x\), existen \(y\in U\) y \(n\geq0\) con
\[
d(F^n(x),F^n(y))>\delta.
\]
Es una propiedad topológica global; no afirma que toda pareja de puntos cercanos se separe.

### 5.2 Teorema de Banks

Si \(X\) es un espacio métrico infinito, \(F:X\to X\) es continua, \(F\) es topológicamente transitiva y los puntos periódicos son densos en \(X\), entonces \(F\) tiene sensibilidad respecto de las condiciones iniciales.

**Corrección incorporada:** no se añade «sin puntos aislados» como hipótesis del teorema original de Banks, Brooks, Cairns, Davis y Stacey (1992).

### 5.3 Exponentes de Lyapunov

Para una aplicación diferenciable y una dirección no nula \(v\), el exponente superior puede expresarse como
\[
\lambda^+(x,v)=\limsup_{n\to\infty}\frac1n
\log\frac{\|DF^n(x)v\|}{\|v\|}.
\]
Un exponente positivo indica expansión infinitesimal en la dirección considerada; por sí solo no demuestra caos topológico global.

### 5.4 Devaney y Li–Yorke

La definición de Devaney combina transitividad topológica, densidad de puntos periódicos y sensibilidad.

Un par de Li–Yorke satisface
\[
\liminf_{n\to\infty}d(F^n(x),F^n(y))=0,\qquad
\limsup_{n\to\infty}d(F^n(x),F^n(y))>0.
\]
El teorema original de Li–Yorke (1975) considera una aplicación continua de un intervalo en sí mismo y demuestra que la existencia de un punto de período mínimo tres implica, entre otras conclusiones, un conjunto no numerable de puntos con comportamiento scrambled. No se generaliza a espacios arbitrarios sin demostración adicional.

### 5.5 Entropía y conjugación

En espacios métricos compactos, la entropía topológica puede definirse mediante conjuntos separados respecto de la métrica dinámica. La conjugación topológica entre sistemas compactos conserva la entropía y propiedades como períodos y transitividad. Bajo una semiconjugación continua y sobreyectiva se obtiene, en el marco estándar, una desigualdad de entropía; no se obtiene automáticamente equivalencia dinámica.

La sensibilidad se conserva bajo conjugación en espacios compactos mediante la continuidad uniforme del conjugante y de su inversa. No debe afirmarse esa invariancia sin las hipótesis topológicas pertinentes.

### 5.6 Mapa logístico

Considérese
\[
F_r(x)=rx(1-x),\qquad x\in[0,1],\quad 0\leq r\leq4.
\]
El intervalo es positivamente invariante porque
\[
0\leq rx(1-x)\leq r/4\leq1.
\]
Para \(r>0\), los puntos fijos son
\[
x_1^*=0,\qquad x_2^*=1-\frac1r,
\]
donde el segundo pertenece a \([0,1]\) para \(r\geq1\). Como
\[
F_r'(x)=r(1-2x),
\]
los multiplicadores son \(r\) y \(2-r\).

- \(x_1^*=0\) es hiperbólicamente asintóticamente estable para \(0\leq r<1\) e inestable para \(r>1\).
- \(x_2^*\) es hiperbólicamente asintóticamente estable para \(1<r<3\) e inestable para \(r>3\).
- \(r=1\) y \(r=3\) son casos críticos: el criterio lineal estricto no decide por sí solo. El análisis no lineal permite estudiar esos valores y las bifurcaciones transcritical y flip, respectivamente.

## 6. Fase 5 — Equivalencias, cocientes e invariantes

### 6.1 Mapa inducido

Sea \(\sim\) una relación de equivalencia en \(X\), y sea
\[
\pi:X\to X/{\sim},\qquad \pi(x)=[x]
\]
la proyección canónica.

Una aplicación \(F:X\to X\) induce
\[
\bar F:X/{\sim}\to X/{\sim},\qquad \bar F([x])=[F(x)]
\]
si y solo si
\[
x\sim y\implies F(x)\sim F(y).
\]
Entonces
\[
\pi\circ F=\bar F\circ\pi,\qquad
\pi\circ F^n=\bar F^n\circ\pi.
\]

### 6.2 Continuidad del mapa inducido

La compatibilidad con la equivalencia garantiza que \(\bar F\) esté bien definida. Para concluir continuidad, se requiere la topología cociente y que \(\pi\) sea una aplicación cociente. Bajo esas hipótesis, si \(F\) es continua, también lo es \(\bar F\), pues
\[
\pi^{-1}(\bar F^{-1}(U))=F^{-1}(\pi^{-1}(U))
\]
para cada abierto \(U\subseteq X/{\sim}\).

### 6.3 Conjugación, semiconjugación e invariantes

Una conjugación es un homeomorfismo \(h\) que satisface \(h\circ F=G\circ h\); conserva la estructura dinámica topológica correspondiente, incluidos los períodos mínimos. Una semiconjugación puede identificar estados distintos y perder información; no conserva automáticamente períodos mínimos, estabilidad ni exponentes diferenciales.

Un invariante \(I\) desciende al cociente cuando
\[
x\sim y\implies I(x)=I(y).
\]
Identificar los dos puntos de un ciclo de período dos puede convertir el ciclo en un punto fijo en el cociente; esto ilustra pérdida de información bajo la identificación.

## 7. Matriz transversal de hipótesis y límites

| Tema | Hipótesis esenciales | Lo que no se concluye automáticamente |
|---|---|---|
| Iteración | Mapa definido en los estados iterados | Continuidad o estabilidad |
| Estabilidad lineal | Espectro y bloques de Jordan | Estabilidad no lineal en casos críticos |
| Banach | Completitud y contracción global | Aplicación a mapas no contractivos |
| Stein | Matriz finita y \(Q>0\) | Interpretación fuera del sistema lineal |
| Lyapunov | Positividad, dominio, subniveles e invariancia | Convergencia por mera no-aumentación |
| LaSalle | Compacidad, invariancia y continuidad | Convergencia a un único equilibrio |
| Ciclo periódico | Derivabilidad y matriz de retorno | Decisión lineal en multiplicadores críticos |
| Bifurcación | Transversalidad y no degeneración | Bifurcación genérica por multiplicador crítico aislado |
| Banks | Espacio métrico infinito, continuidad, transitividad y periodicidad densa | Aplicación sin las hipótesis del teorema |
| Li–Yorke | Mapa continuo de intervalo y punto de período tres | Generalización automática a otros espacios |
| Entropía | Hipótesis topológicas del espacio y mapa | Igualdad bajo cualquier semiconjugación |
| Cociente | Compatibilidad de equivalencia; mapa cociente para continuidad | Conservación automática de períodos y estabilidad |

## 8. Bibliografía y correspondencia BIB

1. Gu, G. (2012). *Discrete-Time Linear Systems: Theory and Design with Applications*. Springer. DOI: 10.1007/978-1-4614-2281-5. Sistemas lineales discretos y ecuación de Stein.
2. Jachymski, J., Jóźwik, I. y Terepeta, M. (2024). “The Banach Fixed Point Theorem: selected topics from its hundred-year history”. *Revista de la Real Academia de Ciencias Exactas, Físicas y Naturales. Serie A. Matemáticas*, 118, artículo 140. Teorema de Banach.
3. Bullo, F., Cortés, J. y Martínez, S. (2009). *Distributed Control of Robotic Networks: A Mathematical Approach to Motion Coordination Algorithms*. Princeton University Press. Principio de invariancia discreto de LaSalle.
4. Kuznetsov, Y. A. (1998). *Elements of Applied Bifurcation Theory*, 2.ª ed. Springer, Applied Mathematical Sciences 112. DOI: 10.1007/b98848. Bifurcaciones discretas y formas normales.
5. Hunter, J. K. (s. f.). *Introduction to Dynamical Systems*. Department of Mathematics, University of California, Davis. Capítulo 2, “One Dimensional Dynamical Systems”, §2.13 “Bifurcations of fixed points”, teorema 2.16, pp. 30–31. La copia consultada no muestra año de publicación; por rigor se registra como s. f. y no se infiere una fecha a partir de la antigüedad del archivo. Fuente: https://www.math.ucdavis.edu/~hunter/m207/m207.pdf.
6. Glendinning, P. A. y Simpson, D. J. W. (2023). “Normal Forms, Differentiable Conjugacies, and Elementary Bifurcations of Maps”. *SIAM Journal on Applied Mathematics*, 83(2), 816–836. DOI: https://doi.org/10.1137/22M1503701.
7. Banks, J., Brooks, J., Cairns, G., Davis, G. y Stacey, P. (1992). “On Devaney’s Definition of Chaos”. *The American Mathematical Monthly*, 99(4), 332–334. DOI: https://doi.org/10.2307/2324899.
8. Li, T.-Y. y Yorke, J. A. (1975). “Period Three Implies Chaos”. *The American Mathematical Monthly*, 82(10), 985–992 (diciembre de 1975). DOI: https://doi.org/10.1080/00029890.1975.11994008.
9. Lorenz, J. (2026). *Nonlinear Dynamics and Chaos*. Math 412, Spring 2026. Department of Mathematics and Statistics, University of New Mexico. Jens Lorenz, 20 de enero de 2026. Capítulo 15, §15.2 “The Logistic Map”, pp. 85–86. Fuente: https://www.math.unm.edu/~lorenz/412/h.pdf.
10. Knill, O. (2005). *Dynamical Systems*. Math 118r, Harvard University, Spring 2005. Handout “2/7/2005: The Logistic Map”, fechado el 7 de febrero de 2005, en el archivo de materiales del curso. El documento general de apuntes incluye una nota de actualización de agosto de 2019 y declara el material en dominio público. Fuentes: https://legacy-www.math.harvard.edu/archive/118r_spring_05/handouts/text.pdf y https://people.math.harvard.edu/~knill/teaching/math118/118_dynamicalsystems.pdf.
11. Bruin, H. (2024). *Notes on Topological Entropy*.
12. Universidad de Utrecht. *Constructions of Topological Spaces: Quotients*, proposición 3.2.

### Registro BIB-01 a BIB-09

| Código | Incorporación |
|---|---|
| BIB-01 | Gu: estabilidad espectral discreta, potencias y ecuación de Stein. |
| BIB-02 | Jachymski et al.: completitud y contracción en Banach. |
| BIB-03 | Bullo et al.: LaSalle discreto; subniveles compactos e invariantes para Lyapunov. |
| BIB-04 | Kuznetsov: multiplicadores críticos, transversalidad y no degeneración. |
| BIB-05 | Condiciones diferenciales para transcritical y pitchfork; Glendinning–Simpson como referencia complementaria. |
| BIB-06 | Banks: retirar «sin puntos aislados» como hipótesis del teorema original. |
| BIB-07 | Li–Yorke: intervalo, continuidad, período mínimo tres y conjunto scrambled. |
| BIB-08 | Logístico: dominio invariante, puntos fijos, multiplicadores y valores críticos. |
| BIB-09 | Cocientes: compatibilidad para mapa inducido y mapa cociente para continuidad. |

## 9. Registro explícito de cambios

| ID | Cambio | Motivo | Estado |
|---|---|---|---|
| INT-01 | Crear este documento autónomo de Entrada 4. | No se localizó un original inequívoco. | Aplicado |
| INT-02 | Conservar los documentos de clasificación y sistemas afines existentes. | Evitar sobrescritura o atribución incorrecta. | Aplicado |
| BIB-01 | Añadir Gu para sistemas discretos y Stein. | Respaldo de Fase 1. | Aplicado |
| BIB-02 | Documentar Banach con completitud y \(L<1\). | Precisar hipótesis. | Aplicado |
| BIB-03 | Precisar subniveles compactos e invariancia en Lyapunov/LaSalle. | Evitar conclusiones excesivas desde \(\Delta V\leq0\). | Aplicado |
| BIB-04 | Añadir transversalidad y no degeneración en bifurcaciones. | Un multiplicador crítico no basta. | Aplicado |
| BIB-05 | Incorporar condiciones diferenciales de transcritical y pitchfork. | Completar bifurcaciones de multiplicador \(+1\). | Aplicado |
| BIB-06 | Retirar «sin puntos aislados» de Banks. | Corrección respecto de Banks et al. (1992). | Aplicado |
| BIB-07 | Especificar intervalo y continuidad en Li–Yorke. | Respetar el alcance del teorema original. | Aplicado |
| BIB-08 | Precisar dominio y valores críticos del mapa logístico. | No extrapolar el criterio lineal a multiplicadores unitarios. | Aplicado |
| BIB-09 | Distinguir mapa inducido bien definido de continuidad del mapa inducido. | La continuidad requiere topología cociente y proyección cociente. | Aplicado |

## 10. Dictamen y pendientes

Esta versión consolida cinco fases de teoría matemática discreta y registra las correcciones BIB-01 a BIB-09. La corrección de Banks se aplica expresamente: no se exige que el espacio carezca de puntos aislados en la formulación del teorema original aquí citada.

No se declara que este documento sea una revisión literal de un original no encontrado. La comparación exacta queda sustituida, por ahora, por una reconstrucción trazable desde el desarrollo conversacional y por la identificación de antecedentes relacionados.

Pendientes:
1. La fecha de publicación de las notas de Hunter no aparece en la copia consultada; se registra “s. f.” en lugar de inventarla. Los metadatos de Hunter, Glendinning–Simpson, Li–Yorke, Lorenz y Knill se han cotejado con las fuentes enlazadas.
2. Verificar si se requiere añadir páginas o números de teorema adicionales para BIB-01 a BIB-04 y BIB-09.
3. Incorporar demostraciones completas en el documento si se requiere una versión didáctica integral; este consolidado conserva los resultados, hipótesis y argumentos centrales ya desarrollados.
4. Revisar editorialmente notación, numeración y enlaces bibliográficos.
5. Si aparece posteriormente el original, cotejarlo sección por sección sin eliminar contenido que no requiera corrección.

**No se atribuye a esta versión una validación computacional de teoremas matemáticos.** La verificación de integridad y el SHA-256 se documentan una vez recuperado el archivo desde GitHub.
