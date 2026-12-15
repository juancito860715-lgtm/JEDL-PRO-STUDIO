# Revisión académica comparativa de las 17 entradas de sistemas dinámicos

**Versión:** 0.1.0  
**Fecha:** 2026-12-15  
**Estado:** revisión conceptual, bibliográfica y comparativa inicial ejecutada; auditoría profunda de teoremas y demostraciones permanece abierta.  
**Alcance:** matemáticas generales y educación. No se modelan ni pronostican secuencias históricas.

## 1. Dictamen metodológico

Las 17 entradas del inventario no son 17 clases mutuamente excluyentes ni del mismo nivel lógico. El inventario mezcla familias de ecuaciones, subfamilias, propiedades geométricas, marcos probabilísticos, estructuras de acoplamiento y espacios de estados. Se conserva el número 17 como lista de cobertura, pero no se las tratará como 17 modelos rivales.

Ejemplos de solapamiento:
- EDO lineales y no lineales son subfamilias de EDO.
- Periodicidad temporal puede aparecer en EDO lineales o no lineales.
- Sistemas impulsivos son cercanos a los híbridos.
- Las EDP evolutivas y las ecuaciones con retardo pueden formularse en espacios de dimensión infinita.
- Redes son estructuras de acoplamiento que pueden albergar dinámicas continuas, discretas o estocásticas.
- Conservación y disipación son propiedades transversales, no una forma única de ecuación.

Esta distinción es un resultado de la revisión y debe preservarse en cualquier comparación futura.

## 2. Indicadores de evaluación

Cada entrada se evalúa con:
- **D:** definición formal.
- **H:** hipótesis y condiciones.
- **T:** propiedades y teoremas.
- **P:** demostraciones o pruebas académicas contrastadas.
- **E:** ejemplos y contraejemplos.
- **L:** límites y excepciones.
- **C:** comparación con alternativas.
- **R:** referencias académicas verificables.

Estados: `PENDIENTE`, `PARCIAL`, `VERIFICADO`, `NO_APLICA` justificado. Una referencia o simulación no verifica por sí sola un teorema. No se calcula promedio global: los indicadores no son intercambiables.

## 3. Revisión de las 17 entradas

### 1. Ecuaciones diferenciales ordinarias (EDO)
Forma: \(\dot{x}=f(t,x)\), con condición inicial \(x(t_0)=x_0\). El problema central es existencia, unicidad, dependencia continua y prolongación de soluciones. Peano da existencia local bajo continuidad; Picard–Lindelöf da existencia y unicidad local bajo continuidad y Lipschitz local en el estado. La existencia local no garantiza existencia global; continuidad no garantiza unicidad. Ejemplo: \(\dot{x}=ax\); contraejemplo de unicidad: \(\dot{x}=|x|^{2/3}\), \(x(0)=0\). Es la familia base para muchas extensiones, pero no absorbe sin cambios ruido, memoria, restricciones algebraicas ni saltos.
**Evaluación:** D/H/T/P/E/L/C/R = PARCIAL en todos.  
**Fuente:** Jonathan Luk, Stanford, *Notes on Existence and Uniqueness Theorems for ODEs*, con pruebas de Peano/Picard-Lindelöf y extensión: https://web.stanford.edu/~jluk/math63CMspring17/Existence.170408.pdf

### 2. Sistemas lineales de EDO
Forma: \(\dot{x}=A(t)x+b(t)\); el homogéneo es \(\dot{x}=A(t)x\). En matriz constante, la solución es \(e^{tA}x_0\); con coeficientes variables se usa matriz fundamental y variación de constantes. Hay superposición para el homogéneo. La estabilidad autónoma se estudia mediante el espectro, con atención a bloques de Jordan en la frontera. Los valores propios instantáneos no bastan para sistemas variables. Comparados con sistemas no lineales, son más estructurados y admiten fórmulas explícitas bajo condiciones adecuadas.
**Evaluación:** D/H/T/P/E/L/C/R = PARCIAL.  
**Fuente:** Gerald Teschl, *Ordinary Differential Equations and Dynamical Systems*: https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf

### 3. Sistemas no lineales de EDO
Forma: \(\dot{x}=f(t,x)\), con campo no lineal en el estado. Pueden presentar varios equilibrios, órbitas periódicas, bifurcaciones, atractores y sensibilidad a condiciones iniciales. Se usan linealización local, teoría de Lyapunov y Hartman–Grobman. Este último requiere un equilibrio hiperbólico y solo da equivalencia topológica local; no afirma equivalencia global ni preserva distancias. Si la linealización tiene espectro sobre el eje imaginario puede ser inconcluyente. Las estructuras Hamiltoniana y gradiente son subclases estructuradas posibles.
**Evaluación:** D/H/T/E/L/C/R = PARCIAL; P = PENDIENTE para la auditoría completa de pruebas.  
**Fuentes:** Teschl, enlace anterior; Strogatz, *Nonlinear Dynamics and Chaos*: https://www.routledge.com/Nonlinear-Dynamics-and-Chaos-With-Applications-to-Physics-Biology-Chemistry/Strogatz/p/book/9780813349107

### 4. Ecuaciones en diferencias y mapas iterados
Forma: \(x_{k+1}=F(k,x_k)\), autónoma si \(F\) no depende de \(k\). La evolución se construye por iteración; los puntos fijos satisfacen \(F(x^*)=x^*\). Para mapas diferenciables, el jacobiano permite estudiar estabilidad local; valores propios de módulo menor que uno dan estabilidad asintótica local bajo hipótesis estándar. Valores propios sobre el círculo unidad exigen análisis adicional. A diferencia de una EDO, la dinámica se define por iteraciones y el mapa puede no ser invertible.
**Evaluación:** D/H/T/E/L/C/R = PARCIAL; P = PENDIENTE.  
**Fuentes:** Teschl; Strogatz (enlaces anteriores).

### 5. Sistemas periódicamente forzados
Forma: \(\dot{x}=f(t,x)\), con \(f(t+T,x)=f(t,x)\). La ley se repite, pero las trayectorias no necesariamente son periódicas. En sistemas lineales periódicos se usa Floquet, matriz de monodromía y multiplicadores para estudiar estabilidad. No basta inspeccionar los valores propios instantáneos de \(A(t)\). Es una condición temporal transversal, no una familia disjunta de las EDO.
**Evaluación:** D/H/T/P/E/L/C/R = PARCIAL.  
**Fuentes:** J. Arino, notas sobre Floquet y monodromía: https://julien-arino.github.io/assets/pdf/courses/math8430_lecture_notes.pdf ; Teschl.

### 6. Sistemas híbridos y conmutados
Combinan flujo continuo con transiciones discretas o cambios de modo. Se describen mediante conjuntos de flujo/salto, campos y mapas de reinicio; las trayectorias alternan segmentos y saltos. Se deben especificar guardas, reinicios, eventos simultáneos y reglas de resolución. Pueden surgir acumulaciones de saltos (fenómeno Zeno) y nociones de estabilidad distintas de las suaves. Son más generales que una secuencia de impulsos prescritos.
**Evaluación:** D/H/T/E/L/C/R = PARCIAL; P = PENDIENTE.  
**Fuentes:** encuesta de modelado híbrido, *Communications in Nonlinear Science and Numerical Simulation* (2021), DOI 10.1016/j.cnsns.2021.105955: https://doi.org/10.1016/j.cnsns.2021.105955 ; marco de inclusiones híbridas: https://www.mdpi.com/2075-1680/15/8/596

### 7. Ecuaciones diferenciales estocásticas (SDE)
Forma Itô típica: \(dX_t=\mu(t,X_t)dt+\sigma(t,X_t)dW_t\). La solución es un proceso aleatorio; se distinguen soluciones fuertes/débiles y adaptación a una filtración. Bajo condiciones Lipschitz y crecimiento apropiadas hay teoremas de existencia y unicidad fuerte. Deben declararse el espacio probabilístico, filtración, proceso de ruido, convención Itô/Stratonovich e integrabilidad. No se trasladan automáticamente los teoremas deterministas.
**Evaluación:** D/H/T/P/E/L/C/R = PARCIAL.  
**Fuente:** University of Chicago, notas sobre existencia/unicidad de SDE: https://www.stat.uchicago.edu/~lalley/Courses/385/Old/SDE.pdf

### 8. Procesos y cadenas de Markov
Propiedad definitoria: condicionado al estado presente, el futuro no depende adicionalmente del pasado, respecto de la filtración y estado especificados. En tiempo discreto se usa matriz de transición; en tiempo continuo, semigrupo de transición y generador. Chapman–Kolmogorov y ecuaciones forward/backward son resultados centrales; para espacio finito y cadena homogénea, \(P_t=e^{tQ}\). En espacios infinitos se requieren hipótesis adicionales; la no explosión puede ser esencial. No toda cadena discreta admite embedding continuo.
**Evaluación:** D/H/T/P/E/L/C/R = PARCIAL.  
**Fuentes:** University of Chicago, *Continuous-Time Markov Chains*: https://www.stat.uchicago.edu/~lalley/Courses/312/ContinuousTime.pdf ; QuantEcon: https://continuous-time-mcs.quantecon.org/kolmogorov_fwd.html

### 9. Ecuaciones diferenciales parciales evolutivas (EDP)
El estado suele ser una función espacial y la ecuación contiene derivadas temporales y espaciales. La teoría de buena formulación requiere especificar tipo de ecuación, dominio, condiciones de frontera, espacio funcional y noción de solución (clásica, débil, distribucional). Ecuaciones parabólicas, hiperbólicas y otras tienen teorías distintas; no hay un teorema universal de existencia/unicidad para todas. Muchas pueden formularse mediante semigrupos en espacios funcionales.
**Evaluación:** D/H/T/E/L/C/R = PARCIAL; P = PENDIENTE.  
**Fuentes:** Robinson, Cambridge University Press, *Partial Differential Equations and Nonlinear Semigroups*: https://doi.org/10.1017/CBO9780511933912.012 ; Applebaum: https://doi.org/10.1017/9781108672641

### 10. Ecuaciones diferenciales con retardo
Forma: \(\dot{x}(t)=f(t,x(t),x(t-\tau))\). Requieren una función de historia inicial, no solo un vector inicial. El estado natural es un segmento de función, por lo que generan dinámica de dimensión infinita. Existen teoremas de existencia/unicidad bajo regularidad y Lipschitz adecuadas; el método de pasos es útil para retardos constantes. Se deben distinguir retardos constantes, variables, dependientes del estado y ecuaciones neutrales; el método de pasos no cubre automáticamente todos los casos.
**Evaluación:** D/H/T/E/L/C/R = PARCIAL; P = PENDIENTE.  
**Fuentes:** Scholarpedia, *Delay Differential Equations*: https://www.scholarpedia.org/article/Delay_differential_equations ; Caraballo y Han (2015), DOI 10.3934/dcdss.2015.8.1079: https://doi.org/10.3934/dcdss.2015.8.1079

### 11. Sistemas Hamiltonianos y simplécticos
Forma canónica: \(\dot q=\partial H/\partial p\), \(\dot p=-\partial H/\partial q\). En un sistema Hamiltoniano autónomo, el Hamiltoniano se conserva a lo largo de las trayectorias; el flujo preserva la forma simpléctica y el volumen de fase (teorema de Liouville). Si el Hamiltoniano depende explícitamente del tiempo, su valor no tiene por qué conservarse. Conservación de energía y volumen no equivale a estabilidad de cada trayectoria ni a atracción asintótica.
**Evaluación:** D/H/T/P/E/L/C/R = PARCIAL.  
**Fuente:** Melchior Wirth, *Mathematical Physics I and II*, con demostración de conservación de energía y preservación simpléctica: https://www.math.uni-leipzig.de/~wirth/notes_mp_2425.pdf

### 12. Sistemas de gradiente
Forma euclídea: \(\dot{x}=-\nabla V(x)\). Por regla de la cadena, \(dV/dt=-\|\nabla V\|^2\leq0\); la función potencial es no creciente a lo largo de soluciones. Esto proporciona una estructura de disipación y puede fundamentar análisis de Lyapunov. El descenso de energía no garantiza por sí solo convergencia a un único equilibrio: pueden necesitarse compacidad, coercividad y regularidad. La noción de gradiente depende de la métrica.
**Evaluación:** D/H/T/P/E/L/C/R = PARCIAL.  
**Fuente:** artículo académico sobre gradientes discretos y flujo gradiente, *IMA Journal of Numerical Analysis* (2025): https://academic.oup.com/imajna/article/45/3/1269/7701998

### 13. Sistemas conservativos y disipativos
Esta entrada clasifica propiedades, no una forma única de ecuación. Conservativo significa que existe una cantidad invariante a lo largo del flujo. Disipativo exige especificar qué función, norma, medida o volumen decrece o se contrae. Una variable observada decreciente no basta para llamar disipativo al sistema. Conservación no implica estabilidad; disipación no implica convergencia a un único punto. Hamiltonianos y gradientes son ejemplos estructurados relacionados, no equivalentes.
**Evaluación:** D/H/T/E/L/C/R = PARCIAL; P = PENDIENTE para la auditoría completa.  
**Fuentes:** Wirth; Robinson (enlaces anteriores).

### 14. Sistemas sobre grafos, hipergrafos y redes
Cada nodo tiene un estado y la evolución depende de su dinámica local y de interacciones codificadas por la red. El análisis puede usar Laplaciano, espectro, estabilidad colectiva y sincronización. La topología sola no define la dinámica: deben especificarse nodos, acoplamiento, pesos, orientación y, en hipergrafos, interacciones de orden superior. Esta es una arquitectura de acoplamiento que puede contener EDO, mapas, procesos estocásticos, etc.
**Evaluación:** D/H/T/E/L/C/R = PARCIAL; P = PENDIENTE.  
**Fuentes:** Mark Newman, *Networks*, capítulo sobre dynamical systems on networks, DOI 10.1093/oso/9780198805090.003.0017: https://doi.org/10.1093/oso/9780198805090.003.0017 ; Bick y Sclosa (2025), DOI 10.1007/s10884-023-10334-7: https://doi.org/10.1007/s10884-023-10334-7

### 15. Sistemas diferenciales-algebraicos (DAE)
Forma general: \(F(t,x,\dot{x})=0\), o sistema semiexplícito con ecuaciones diferenciales y restricciones algebraicas. Las condiciones iniciales deben satisfacer restricciones de consistencia. El índice diferencial, regularidad y estructura del sistema determinan buena formulación. Una condición inicial arbitraria puede ser inconsistente y no se aplican sin cambios los teoremas de EDO explícitas.
**Evaluación:** D/H/T/P/E/L/C/R = PARCIAL.  
**Fuente:** Maria Filipkovska (2024), teoremas de existencia/unicidad global y explosión para DAEs regulares y singulares, DOI 10.1007/s10958-024-07152-7: https://doi.org/10.1007/s10958-024-07152-7

### 16. Sistemas impulsivos y con eventos
Entre eventos, la evolución sigue una ecuación diferencial; en instantes o condiciones de evento se aplica un reinicio \(x(t_k^+)=J_k(x(t_k^-))\). Se requieren reglas para tiempos, mapas de salto, acumulación de eventos y simultaneidad. La estabilidad debe considerar tanto flujo como salto. Los sistemas impulsivos se solapan con los híbridos y pueden considerarse una subclase bajo formulaciones apropiadas.
**Evaluación:** D/H/T/P/E/L/C/R = PARCIAL.  
**Fuentes:** Xia, Peng y Zhang (2024), DOI 10.3390/axioms13020126: https://doi.org/10.3390/axioms13020126 ; encuesta de estabilidad impulsiva (2023), DOI 10.3390/math11204382: https://doi.org/10.3390/math11204382

### 17. Sistemas de dimensión infinita y semigrupos
Forma abstracta: \(\dot{u}=Au+N(u)\), con estado en espacio de Banach/Hilbert y operador (posiblemente no acotado) \(A\). Un semigrupo de evolución cumple \(S(0)=I\) y \(S(t+s)=S(t)S(s)\), con continuidad adecuada. Teoremas de generación como Hille–Yosida conectan operadores con semigrupos; se estudian soluciones mild, perturbaciones y atractores. Dominio, cerradura, densidad y generación son esenciales. No toda ecuación abstracta genera un semigrupo.
**Evaluación:** D/H/T/P/E/L/C/R = PARCIAL.  
**Fuentes:** David Applebaum, *Semigroups of Linear Operators*, Cambridge University Press: https://doi.org/10.1017/9781108672641 ; Robinson, Cambridge University Press: https://doi.org/10.1017/CBO9780511933912.012

## 4. Matriz comparativa consolidada

| N.º | Entrada | Nivel taxonómico | Tiempo | Rasgo definitorio | Solapamientos |
|---:|---|---|---|---|---|
| 1 | EDO | Familia base | Continuo | Campo vectorial y estado finito | 2, 3, 5 |
| 2 | EDO lineales | Subfamilia | Continuo | Superposición en homogéneos | 1, 5 |
| 3 | EDO no lineales | Subfamilia | Continuo | Campo no lineal | 1, 11, 12, 13 |
| 4 | Mapas | Familia base | Discreto | Iteración | 5, 6, 8 |
| 5 | Periódicamente forzados | Condición temporal | Usualmente continuo | Ley periódica | 1–3, 6 |
| 6 | Híbridos/conmutados | Familia mixta | Mixto | Flujo y saltos/modos | 16 |
| 7 | SDE | Familia estocástica | Continuo | Ruido en la evolución | 8 |
| 8 | Markov | Estructura probabilística | Discreto/continuo | Propiedad Markoviana | 7 |
| 9 | EDP | Familia de ecuaciones | Continuo/espacial | Estado función espacial | 17 |
| 10 | Retardo | Familia con memoria | Continuo | Historia inicial | 17 |
| 11 | Hamiltonianos | Estructura geométrica | Usualmente continuo | Forma simpléctica | 13 |
| 12 | Gradiente | Estructura variacional | Continuo/discreto | Descenso de potencial | 13 |
| 13 | Conservación/disipación | Propiedad transversal | Cualquiera | Invariante o disipación | 11, 12 |
| 14 | Redes | Arquitectura de acoplamiento | Cualquiera | Topología de interacciones | Todas |
| 15 | DAE | Familia restringida | Usualmente continuo | Restricciones algebraicas | 1, 14 |
| 16 | Impulsivos | Subfamilia híbrida | Mixto | Reinicios/eventos | 6 |
| 17 | Dimensión infinita | Marco funcional | Usualmente continuo | Estado en espacio funcional | 9, 10 |

## 5. Conclusiones de esta revisión

1. La lista de 17 es un inventario de cobertura, no una partición matemática disjunta.
2. Hay que comparar por ejes comunes (tiempo, espacio de estados, determinismo, regularidad, memoria, estructura geométrica, noción de solución y estabilidad), no mediante una clasificación simplista de “mejor familia”.
3. Existencia, unicidad y estabilidad son resultados condicionados por hipótesis específicas. No se transfieren automáticamente entre EDO, EDP, SDE, DAE, híbridos, retardos y semigrupos.
4. Estabilidad debe especificarse: Lyapunov, asintótica, exponencial, orbital, estocástica, de sincronización, etc.
5. Conservación y disipación no son valores de calidad; son propiedades matemáticas diferentes.
6. No hay fundamento para seleccionar una familia ganadora en esta fase.

## 6. Estado de los indicadores y cierre de esta ventana

La revisión conceptual de las 17 entradas está ejecutada en esta versión. La matriz de indicadores se mantiene PARCIAL, porque no se han auditado todavía todas las demostraciones y contraejemplos de cada subfamilia. Algunas pruebas seleccionadas sí están expuestas en las fuentes enlazadas (por ejemplo, Picard–Lindelöf y conservación Hamiltoniana), pero eso no certifica la totalidad de las 17 entradas.

**Completado:** revisión individual conceptual; inventario de resultados; fuentes académicas iniciales; identificación de solapamientos; matriz comparativa; asignación transparente de indicadores.

**Pendiente:** auditoría profunda de los teoremas por familia; demostraciones paso a paso; contraejemplos sistemáticos; comparación formal de propiedades; revisión bibliográfica capítulo por capítulo.

Esta ventana de revisión inicial queda cerrada como entrega documental v0.1.0. **La investigación de las 17 familias no se declara concluida globalmente.** La siguiente etapa obligatoria es la auditoría profunda de teoremas y propiedades de las 17 entradas, no saltar directamente a un estudio exclusivo de EDO.

## 7. Pendientes heredados que siguen vigentes

1. Definir dominios, codominios, restricciones e invariantes de \(\Phi,\Psi,\Gamma,H,F\).
2. Investigar familias de funciones, funcionales y operadores con los mismos indicadores.
3. Comparar las arquitecturas I–III sin seleccionar anticipadamente.
4. Ampliar el registro canónico G/H/T desde relaciones explícitas adjudicadas, sin inferir por coaparición.
5. Especificar pruebas analíticas y estructurales antes de cualquier estimación empírica.
6. Mantener separados resultados teóricos, pruebas computacionales y evidencia empírica.
7. Estimación empírica de parámetros y validación temporal siguen pendientes y no forman parte de esta revisión matemática general.

Las fases 7–13 de auditoría estructural histórica, ya registradas como logradas en v1.5/PR #36, no se reabren ni duplican. La ampliación G/H/T pendiente en el índice es una tarea distinta: ampliar el registro canónico de relaciones explícitas.

## 8. Bibliografía principal

1. Luk, J. *Notes on Existence and Uniqueness Theorems for ODEs*. Stanford University. https://web.stanford.edu/~jluk/math63CMspring17/Existence.170408.pdf
2. Teschl, G. *Ordinary Differential Equations and Dynamical Systems*. https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf
3. Arino, J. *Fundamental Theory of ODE*. https://julien-arino.github.io/assets/pdf/courses/math8430_lecture_notes.pdf
4. Lalley, S. *Continuous-Time Markov Chains*. University of Chicago. https://www.stat.uchicago.edu/~lalley/Courses/312/ContinuousTime.pdf
5. QuantEcon. *The Kolmogorov Forward Equation*. https://continuous-time-mcs.quantecon.org/kolmogorov_fwd.html
6. Wirth, M. *Mathematical Physics I and II*. https://www.math.uni-leipzig.de/~wirth/notes_mp_2425.pdf
7. Robinson, J. C. *Dimensions, Embeddings, and Attractors*. Cambridge University Press. https://doi.org/10.1017/CBO9780511933912.012
8. Applebaum, D. *Semigroups of Linear Operators*. Cambridge University Press. https://doi.org/10.1017/9781108672641
9. Filipkovska, M. (2024). *Criterion of the Global Solvability of Regular and Singular Differential-Algebraic Equations*. https://doi.org/10.1007/s10958-024-07152-7
10. Newman, M. *Networks*, chapter on dynamical systems on networks. https://doi.org/10.1093/oso/9780198805090.003.0017
11. Caraballo, T. & Han, X. (2015). *A survey on Navier-Stokes models with delays*. https://doi.org/10.3934/dcdss.2015.8.1079
12. Xia, H., Peng, Y. & Zhang, P. (2024). *Existence and Properties of the Solution of Nonlinear Differential Equations with Impulses at Variable Times*. https://doi.org/10.3390/axioms13020126

## 9. Historial de versiones

- **v0.1.0:** revisión individual y comparativa inicial de las 17 entradas; solapamientos taxonómicos, resultados fundamentales, referencias e indicadores documentados.
