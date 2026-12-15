# H-SC — Revisión comparativa de las 17 familias y estructuras de sistemas dinámicos

**Versión:** 0.1.0  
**Fecha:** 2026-12-15  
**Estado:** revisión comparativa académica inicial completada; demostraciones desarrolladas y evaluación exhaustiva por subfamilia continúan como etapas posteriores.  
**Alcance:** matemáticas generales y educación. No incluye ajuste de modelos a secuencias históricas, predicción ni selección de resultados futuros.  
**Directiva:** investigar el espacio matemático antes de elegir ecuaciones, familias, funciones o arquitecturas; separar resultados teóricos, demostraciones, simulaciones y evidencia empírica; conservar las decisiones en GitHub.

## 1. Objetivo y resultado ejecutivo

Este documento ejecuta la revisión comparativa de las 17 familias/estructuras que habían sido enumeradas en la clasificación general v0.1.0. La revisión no se limita a repetir sus nombres: identifica su objeto matemático, formulación representativa, estructura de evolución, condiciones relevantes de buena formulación, resultados característicos, limitaciones y relación con las demás familias.

**Resultado central:** las 17 entradas no constituyen 17 categorías mutuamente excluyentes. Son una combinación de:
- clases de ecuaciones (EDO, diferencias, EDP, EDE, DAE, ecuaciones con retardo);
- estructuras temporales o de eventos (forzamiento periódico, híbridos, impulsos);
- propiedades geométricas o energéticas (Hamiltonianos, gradiente, conservativos/disipativos);
- modelos probabilísticos (cadenas de Markov);
- estructuras de interacción (redes);
- marcos funcionales de análisis (semigrupos en espacios de dimensión infinita).

Por tanto, una misma dinámica puede pertenecer a varias entradas simultáneamente. Por ejemplo, una ecuación diferencial parcial puede ser no lineal, disipativa, infinita-dimensional y generar un semigrupo. Un sistema híbrido puede incluir flujos diferenciales y saltos impulsivos. No se debe contar la misma dinámica como evidencia independiente por aparecer en varias categorías.

La revisión concluye que no hay una familia universalmente superior. La selección depende de la estructura del estado, la naturaleza temporal, las restricciones, la incertidumbre, la regularidad disponible y el tipo de propiedades que se pretende estudiar. Esta conclusión es matemática y taxonómica, no una elección de modelo aplicado.

## 2. Criterios comunes de comparación

Se compararon las 17 entradas mediante los siguientes ejes:

1. **Objeto de estado:** vector, función, distribución, estado sujeto a restricciones, historial o red.
2. **Tiempo:** continuo, discreto, mixto, periódico o impulsivo.
3. **Regla de evolución:** campo vectorial, mapa, operador, generador, transición aleatoria o flujo con saltos.
4. **Datos iniciales:** valor puntual, historia inicial, distribución inicial, condiciones de consistencia, condiciones de frontera.
5. **Buena formulación:** existencia, unicidad (cuando corresponda) y dependencia continua.
6. **Análisis cualitativo:** equilibrio, estabilidad, invariancia, conservación, disipación, atractores, bifurcaciones.
7. **Limitaciones:** hipótesis técnicas, posibles no unicidad, explosión, pérdida de regularidad, restricciones ocultas o dependencia de la topología/espacio elegido.
8. **Herramientas distintivas:** linealización, exponencial matricial, mapas de Poincaré, teoría de Floquet, cálculo de Itô, generadores, semigrupos, índices DAE, geometría simpléctica, funciones de Lyapunov y teoría espectral de grafos.

## 3. Revisión de cada una de las 17 familias/estructuras

### 1. Ecuaciones diferenciales ordinarias (EDO)

**Forma representativa:** \(\dot{x}=f(t,x)\), con condición inicial \(x(t_0)=x_0\).

**Objeto y evolución:** estado vectorial de dimensión finita que cambia continuamente; la trayectoria satisface una ecuación diferencial ordinaria.

**Propiedades y resultados:** el teorema de Peano da existencia local bajo continuidad apropiada del campo, pero no garantiza unicidad. Picard–Lindelöf/Cauchy–Lipschitz da existencia y unicidad local bajo continuidad y condición local de Lipschitz respecto del estado. Grönwall permite obtener cotas de dependencia continua y estimaciones de unicidad. La continuación global requiere hipótesis adicionales que impidan escape o pérdida de regularidad.

**Limitaciones:** continuidad por sí sola no garantiza unicidad; soluciones pueden explotar en tiempo finito; la existencia local no implica existencia global; el resultado depende del dominio y la regularidad de \(f\).

**Ejemplo educativo:** \(\dot{x}=ax\), cuya solución es \(x(t)=x_0e^{at}\). El signo de \(a\) ilustra crecimiento o decaimiento, pero no representa todas las EDO.

**Relaciones:** marco base para EDO lineales/no lineales, forzamiento periódico, sistemas de gradiente, Hamiltonianos, modelos conmutados por tramos y formulaciones abstractas en espacios funcionales.

**Evaluación D/H/T/P/E/L/C/R:** D=VERIFICADO; H=PARCIAL; T=PARCIAL; P=PARCIAL; E=VERIFICADO; L=PARCIAL; C=PARCIAL; R=VERIFICADO. Las pruebas completas y el análisis sistemático de condiciones globales quedan para la fase de profundización.

### 2. Sistemas lineales de EDO

**Forma:** \(\dot{x}=A(t)x+b(t)\); caso autónomo homogéneo: \(\dot{x}=Ax\).

**Objeto y evolución:** evolución determinada por una transformación lineal (o afín si existe término independiente).

**Propiedades y resultados:** para matriz constante, la solución homogénea es \(x(t)=e^{At}x_0\). La variación de constantes trata el término forzante. La estructura espectral de \(A\) informa sobre estabilidad; los casos con autovalores en el eje imaginario requieren examinar multiplicidades y bloques de Jordan, por lo que el criterio simplificado de partes reales estrictamente negativas no debe extenderse sin condiciones.

**Limitaciones:** el análisis exacto puede ser difícil para matrices variables o de gran dimensión; la linealización de un sistema no lineal solo ofrece conclusiones locales bajo hipótesis adicionales; la estabilidad de la matriz no describe por sí sola toda la estructura de un modelo no lineal.

**Ejemplo educativo:** \(\dot{x}=Ax\) en dimensión dos, con soluciones construidas a partir de autovalores y vectores propios cuando la matriz es diagonalizable.

**Relaciones:** subfamilia de EDO; aproximación local de sistemas no lineales; vínculo con cadenas de Markov finitas mediante ecuaciones lineales sobre distribuciones.

**Evaluación:** D=VERIFICADO; H=PARCIAL; T=PARCIAL; P=PARCIAL; E=VERIFICADO; L=PARCIAL; C=PARCIAL; R=VERIFICADO.

### 3. Sistemas no lineales de EDO

**Forma:** \(\dot{x}=f(t,x)\), con dependencia no lineal respecto de \(x\).

**Propiedades y resultados:** se estudian mediante puntos de equilibrio, linealización, funciones de Lyapunov, variedades invariantes, bifurcaciones y, cuando se cumplen definiciones y criterios precisos, comportamiento caótico. Hartman–Grobman ofrece equivalencia topológica local cerca de equilibrios hiperbólicos, no equivalencia global ni preservación general de distancias.

**Limitaciones:** superposición no válida en general; pueden coexistir múltiples equilibrios, ciclos y atractores; la linealización puede ser inconclusa en equilibrios no hiperbólicos; la complejidad global puede exceder el alcance de métodos analíticos cerrados.

**Ejemplo educativo:** \(\dot{x}=x(1-x)\), que permite estudiar dos equilibrios y su estabilidad según el signo del campo.

**Relaciones:** generalización de la clase lineal; contiene sistemas de gradiente, Hamiltonianos en coordenadas, modelos periódicamente forzados y numerosos sistemas de dimensión finita.

**Evaluación:** D=VERIFICADO; H=PARCIAL; T=PARCIAL; P=PARCIAL; E=VERIFICADO; L=PARCIAL; C=PARCIAL; R=VERIFICADO.

### 4. Ecuaciones en diferencias y mapas discretos

**Forma:** \(x_{k+1}=F(k,x_k)\); caso autónomo: \(x_{k+1}=F(x_k)\).

**Objeto y evolución:** secuencia de estados obtenida por iteración de un mapa. Las órbitas son sucesiones, no curvas temporales continuas.

**Propiedades y resultados:** los equilibrios son puntos fijos \(F(x^*)=x^*\). Para mapas diferenciables, la matriz jacobiana en el punto fijo permite estudiar estabilidad local; en dimensión finita, autovalores estrictamente dentro del círculo unidad dan estabilidad asintótica local bajo las hipótesis regulares usuales. La invertibilidad del mapa determina si la evolución puede reconstruirse hacia atrás de forma única.

**Limitaciones:** discretizar una EDO no garantiza que el mapa numérico conserve sus propiedades cualitativas; mapas no invertibles pueden perder información; estabilidad depende del paso y del esquema cuando el mapa es una aproximación numérica.

**Ejemplo educativo:** \(x_{k+1}=rx_k(1-x_k)\), utilizado para ilustrar puntos fijos y cambios cualitativos según el parámetro.

**Relaciones:** marco discreto fundamental; sección de Poincaré de un flujo continuo produce un mapa bajo condiciones; cadenas de Markov discretas son evoluciones de distribuciones por matrices estocásticas.

**Evaluación:** D=VERIFICADO; H=PARCIAL; T=PARCIAL; P=PARCIAL; E=VERIFICADO; L=PARCIAL; C=PARCIAL; R=VERIFICADO.

### 5. Sistemas periódicamente forzados

**Forma:** \(\dot{x}=f(t,x)\), con \(f(t+T,x)=f(t,x)\).

**Objeto y evolución:** sistema no autónomo cuya ley se repite con período \(T\).

**Propiedades y resultados:** puede ampliarse el estado con una variable de fase para convertirlo en autónomo sobre un espacio producto con un círculo. El mapa de Poincaré o mapa estroboscópico observa la evolución en una fase fija. Para sistemas lineales periódicos, la teoría de Floquet estudia la matriz de monodromía y los multiplicadores característicos.

**Limitaciones:** periodicidad externa no implica que todas las soluciones sean periódicas; la respuesta puede ser subarmónica, cuasiperiódica o más compleja. Los resultados de Floquet corresponden a sistemas lineales periódicos y no deben trasladarse sin argumento a cualquier sistema no lineal.

**Ejemplo educativo:** oscilador lineal sometido a una fuerza sinusoidal periódica.

**Relaciones:** subclase de sistemas no autónomos; vínculo con mapas discretos por muestreo periódico; puede combinarse con no linealidad, disipación o estructura Hamiltoniana.

**Evaluación:** D=VERIFICADO; H=PARCIAL; T=PARCIAL; P=PARCIAL; E=VERIFICADO; L=PARCIAL; C=PARCIAL; R=VERIFICADO.

### 6. Sistemas híbridos y conmutados

**Forma conceptual:** combinación de flujo continuo \(\dot{x}\in F(x)\) en una región de flujo y saltos \(x^+\in G(x)\) en una región de salto; los modelos conmutados también pueden cambiar entre campos vectoriales según una señal o regla.

**Objeto y evolución:** estado que evoluciona mediante fases continuas y eventos discretos. La solución requiere especificar conjuntos de flujo/salto, mapas de reinicio y reglas de habilitación.

**Propiedades y resultados:** existen marcos formales para estabilidad, invariancia, robustez y completitud de soluciones híbridas. Deben estudiarse dominios temporales híbridos, posibles soluciones no únicas, acumulación de saltos y fenómeno Zeno.

**Limitaciones:** no hay un único formalismo híbrido que cubra todas las aplicaciones sin adaptación; la definición de solución y de estabilidad debe corresponder al modelo exacto; puede haber no unicidad si varias evoluciones están permitidas.

**Ejemplo educativo:** un sistema idealizado que evoluciona continuamente hasta alcanzar una superficie de evento y entonces aplica una regla de reinicio.

**Relaciones:** combina sistemas continuos y discretos; se solapa con ecuaciones impulsivas, sistemas conmutados y eventos.

**Evaluación:** D=VERIFICADO; H=PARCIAL; T=PARCIAL; P=PARCIAL; E=VERIFICADO; L=VERIFICADO; C=VERIFICADO; R=VERIFICADO.

### 7. Ecuaciones diferenciales estocásticas (EDE/SDE)

**Forma Itô representativa:** \(dX_t=b(t,X_t)dt+\sigma(t,X_t)dW_t\).

**Objeto y evolución:** proceso aleatorio adaptado a una filtración, con una parte de deriva y otra impulsada por ruido. Deben declararse el espacio de probabilidad, el proceso de Wiener, la filtración y la interpretación de la integral.

**Propiedades y resultados:** condiciones globales de Lipschitz y crecimiento lineal sobre deriva y difusión son hipótesis estándar para existencia y unicidad de solución fuerte global en intervalos finitos. La dependencia de datos iniciales suele expresarse mediante cotas en esperanza o momentos. El cálculo de Itô incluye una regla de segundo orden distinta de la regla ordinaria de la cadena.

**Limitaciones:** Itô y Stratonovich no son notaciones intercambiables sin corrección; soluciones pueden requerir nociones débil/fuerte; hipótesis insuficientes pueden permitir explosión o no unicidad; una trayectoria simulada no representa por sí sola la ley completa del proceso.

**Ejemplo educativo:** movimiento browniano con deriva lineal y difusión constante.

**Relaciones:** generalización aleatoria de EDO; las cadenas de Markov y los procesos de difusión comparten la propiedad de Markov bajo sus definiciones; puede haber sistemas estocásticos con retardos o restricciones.

**Evaluación:** D=VERIFICADO; H=PARCIAL; T=PARCIAL; P=PARCIAL; E=VERIFICADO; L=VERIFICADO; C=PARCIAL; R=VERIFICADO.

### 8. Cadenas de Markov en tiempo discreto y continuo

**Forma discreta:** distribución \(\pi_{k+1}=\pi_kP\), con matriz de transición estocástica \(P\).  
**Forma continua:** distribución \(\pi'(t)=\pi(t)Q\), con generador \(Q\) bajo convenciones de filas.

**Objeto y evolución:** proceso aleatorio cuyo futuro condicionado al presente no requiere información adicional del pasado, según el estado y filtración definidos. La evolución puede estudiarse en el espacio de distribuciones.

**Propiedades y resultados:** Chapman–Kolmogorov relaciona matrices de transición. En tiempo continuo, las ecuaciones de Kolmogorov hacia delante y hacia atrás describen la evolución; en espacios finitos homogéneos, la matriz de transición es \(P(t)=e^{tQ}\). La existencia de una distribución estacionaria y la convergencia a ella requieren condiciones adicionales, como irreducibilidad y restricciones de recurrencia/aperiodicidad según el tiempo y el espacio.

**Limitaciones:** el espacio de estados infinito introduce cuestiones de dominios de generadores, explosión y validez de ecuaciones hacia delante; Markovianidad depende de cómo se defina el estado; una cadena finita no representa automáticamente una dinámica continua de variables físicas.

**Ejemplo educativo:** cadena de dos estados con tasas de transición constantes.

**Relaciones:** mapas lineales sobre el simplex de probabilidades; EDO lineales en el espacio de distribuciones para tiempo continuo; modelos estocásticos con estructura propia.

**Evaluación:** D=VERIFICADO; H=PARCIAL; T=PARCIAL; P=PARCIAL; E=VERIFICADO; L=VERIFICADO; C=VERIFICADO; R=VERIFICADO.

### 9. Ecuaciones diferenciales parciales evolutivas (EDP)

**Forma abstracta:** \(\partial_t u=\mathcal{A}u+\mathcal{N}(u)\), junto con condiciones iniciales y, cuando corresponda, de frontera.

**Objeto y evolución:** estado que es una función espacial; el espacio de estados suele ser funcional y, por tanto, infinito-dimensional.

**Propiedades y resultados:** la buena formulación exige existencia, unicidad y dependencia continua en espacios y normas apropiados. Para ciertas EDP lineales o semilineales, la teoría de semigrupos \(C_0\) ofrece una formulación abstracta. La clasificación elíptica/parabólica/hiperbólica orienta, pero no reemplaza, el análisis de cada problema inicial/de frontera.

**Limitaciones:** la ecuación sin dominio espacial, condiciones iniciales y de frontera puede no definir un problema bien planteado; pueden existir soluciones débiles sin regularidad clásica; algunas EDP no lineales tienen cuestiones profundas de existencia global y regularidad.

**Ejemplo educativo:** ecuación del calor con condiciones de frontera apropiadas, o ecuación de onda con desplazamiento y velocidad inicial.

**Relaciones:** sistemas infinitos-dimensionales; semigrupos; gradiente/disipación en ciertas ecuaciones parabólicas; conservación en ciertas ecuaciones hiperbólicas.

**Evaluación:** D=VERIFICADO; H=PARCIAL; T=PARCIAL; P=PARCIAL; E=VERIFICADO; L=VERIFICADO; C=PARCIAL; R=VERIFICADO.

### 10. Ecuaciones diferenciales funcionales y con retardo

**Forma representativa:** \(\dot{x}(t)=f(t,x_t)\), donde \(x_t(\theta)=x(t+\theta)\) representa un segmento de historia para \(\theta\in[-\tau,0]\).

**Objeto y evolución:** el estado efectivo incluye una función de historia, no solamente el valor instantáneo \(x(t)\).

**Propiedades y resultados:** para retardos acotados, el problema inicial especifica una función histórica en un intervalo previo. Bajo hipótesis de regularidad y Lipschitz apropiadas pueden establecerse existencia y unicidad. La estabilidad se estudia con herramientas como funciones/funcionales de Lyapunov–Krasovskii y ecuaciones características en casos lineales.

**Limitaciones:** ignorar la historia inicial hace incompleto el problema; las discontinuidades pueden propagarse; estabilidad puede depender del tamaño y estructura del retardo; el espacio de estados es funcional.

**Ejemplo educativo:** ecuación escalar donde la tasa actual depende de \(x(t-\tau)\).

**Relaciones:** sistemas de dimensión infinita en espacio de historias; pueden ser autónomos/no autónomos, lineales/no lineales y combinarse con impulsos o ruido.

**Evaluación:** D=VERIFICADO; H=PARCIAL; T=PARCIAL; P=PARCIAL; E=VERIFICADO; L=VERIFICADO; C=PARCIAL; R=VERIFICADO.

### 11. Sistemas Hamiltonianos y simplécticos

**Forma canónica:** \(\dot{q}=\partial H/\partial p\), \(\dot{p}=-\partial H/\partial q\).

**Objeto y evolución:** dinámica geométrica sobre un espacio simpléctico; el Hamiltoniano \(H\) genera el campo bajo la estructura simpléctica.

**Propiedades y resultados:** en un sistema Hamiltoniano autónomo, el Hamiltoniano se conserva a lo largo del flujo donde la solución existe. El flujo Hamiltoniano preserva la estructura simpléctica; la preservación de volumen de fase es una consecuencia relacionada, pero no debe confundirse con conservación de cualquier función o distancia.

**Limitaciones:** conservación de energía no garantiza estabilidad; sistemas Hamiltonianos no son, en general, atractores disipativos; la formulación depende de la estructura simpléctica y de regularidad del Hamiltoniano; sistemas con forzamiento o disipación requieren extensiones y no conservan necesariamente el Hamiltoniano.

**Ejemplo educativo:** oscilador armónico como sistema Hamiltoniano de un grado de libertad.

**Relaciones:** subclase geométrica de sistemas diferenciales; contraste estructural con flujos de gradiente y sistemas disipativos; puede ser lineal o no lineal.

**Evaluación:** D=VERIFICADO; H=PARCIAL; T=VERIFICADO; P=PARCIAL; E=VERIFICADO; L=PARCIAL; C=VERIFICADO; R=VERIFICADO.

### 12. Sistemas de gradiente y flujos de gradiente

**Forma en espacio euclídeo:** \(\dot{x}=-\nabla V(x)\); en una métrica general la noción de gradiente depende de esa métrica.

**Objeto y evolución:** la trayectoria evoluciona en dirección de descenso de una función potencial o energía.

**Propiedades y resultados:** para el flujo euclídeo suave, \(dV(x(t))/dt=-\|\nabla V(x(t))\|^2\leq0\). Así, \(V\) es una función monótona a lo largo de las trayectorias. La conclusión de convergencia a un equilibrio requiere hipótesis adicionales sobre acotación, compacidad, conjunto crítico y estructura del potencial.

**Limitaciones:** descenso de energía no implica por sí solo convergencia a un único punto; puede haber múltiples críticos; la métrica altera el gradiente; los flujos de gradiente no modelan, en general, conservación Hamiltoniana.

**Ejemplo educativo:** descenso de \(V(x)=x^2/2\), que produce \(\dot{x}=-x\).

**Relaciones:** clase especial de sistemas disipativos; conexión directa con funciones de Lyapunov; extensión a espacios de Hilbert, Banach y espacios métricos mediante definiciones específicas.

**Evaluación:** D=VERIFICADO; H=PARCIAL; T=VERIFICADO; P=PARCIAL; E=VERIFICADO; L=VERIFICADO; C=VERIFICADO; R=VERIFICADO.

### 13. Sistemas conservativos y disipativos

**Objeto y evolución:** esta entrada es principalmente una clasificación por propiedades, no una única forma de ecuación. Conservación significa que una cantidad especificada permanece constante; disipación significa que una magnitud apropiada decrece o que existe una propiedad de contracción/atracción definida con precisión.

**Propiedades y resultados:** si \(I(x)\) es diferenciable y \(\nabla I(x)\cdot f(x)=0\), entonces \(I\) se conserva a lo largo de las soluciones de \(\dot{x}=f(x)\). Si \(V\) satisface \(\dot V\leq0\), es no creciente; condiciones adicionales pueden permitir conclusiones de estabilidad o atracción. Los teoremas de invariancia tipo LaSalle requieren hipótesis específicas de compacidad y regularidad.

**Limitaciones:** una cantidad conservada no implica estabilidad; una función no creciente no implica convergencia sin hipótesis adicionales; disipación depende de qué magnitud y qué estructura se consideran; el mismo sistema puede conservar una cantidad y disipar otra.

**Ejemplo educativo:** oscilador ideal conserva energía; oscilador amortiguado pierde energía mecánica bajo hipótesis físicas usuales.

**Relaciones:** Hamiltonianos suelen ser conservativos respecto de su Hamiltoniano; flujos de gradiente suelen disipar potencial; EDP, sistemas lineales y redes pueden tener estructuras conservativas/disipativas.

**Evaluación:** D=VERIFICADO; H=PARCIAL; T=PARCIAL; P=PARCIAL; E=VERIFICADO; L=VERIFICADO; C=VERIFICADO; R=PARCIAL.

### 14. Sistemas dinámicos sobre grafos y redes

**Forma representativa:** nodos con estados \(x_i\) acoplados mediante una estructura de adyacencia o Laplaciano; un caso difusivo es \(\dot{x}_i=f_i(x_i)-\kappa\sum_j L_{ij}h(x_j)\), con convenciones explícitas para \(L\).

**Objeto y evolución:** colección de subsistemas cuya interacción está estructurada por un grafo, red dirigida, ponderada o de orden superior.

**Propiedades y resultados:** el espectro del Laplaciano puede influir en estabilidad de sincronización y modos colectivos en modelos específicos. Existen marcos para redes acopladas, sincronización, estabilidad y propagación; las conclusiones dependen de dinámica de nodos, topología, pesos, dirección y acoplamiento.

**Limitaciones:** el grafo por sí solo no define la dinámica; misma topología puede soportar comportamientos distintos; conclusiones para grafos no dirigidos no se transfieren automáticamente a dirigidos; redes cambiantes o hipergrafos requieren formalismo adicional.

**Ejemplo educativo:** osciladores idénticos acoplados difusivamente sobre un grafo finito.

**Relaciones:** EDO/EDP discretizadas en redes; matrices y espectro; sistemas de muchos cuerpos; hipergrafos introducen interacciones de orden superior y no se reducen sin pérdida a pares.

**Evaluación:** D=VERIFICADO; H=PARCIAL; T=PARCIAL; P=PARCIAL; E=VERIFICADO; L=VERIFICADO; C=PARCIAL; R=VERIFICADO.

### 15. Sistemas diferenciales-algebraicos (DAE)

**Forma general:** \(F(t,x,\dot{x})=0\), o forma semiexplícita con ecuaciones diferenciales y restricciones algebraicas.

**Objeto y evolución:** variables sujetas a restricciones que pueden reducir los grados de libertad dinámicos; no toda condición inicial es consistente.

**Propiedades y resultados:** el índice diferencial caracteriza, en marcos determinados, cuántas diferenciaciones de las restricciones se requieren para revelar una estructura explícita. Se estudian consistencia de condiciones iniciales, regularidad, existencia y unicidad. Los DAE de índice uno tienen teorías y algoritmos particulares, pero no representan todos los casos.

**Limitaciones:** restricciones ocultas pueden exigir condiciones adicionales; el índice depende de la formulación y del concepto adoptado; discretización numérica puede violar restricciones o producir inestabilidad; el problema inicial no es equivalente al de una EDO ordinaria.

**Ejemplo educativo:** péndulo ideal descrito mediante posición y multiplicador de Lagrange, con restricción geométrica.

**Relaciones:** sistemas mecánicos con restricciones, circuitos, sistemas Hamiltonianos con restricciones y modelos acoplados PDE-DAE.

**Evaluación:** D=VERIFICADO; H=PARCIAL; T=PARCIAL; P=PARCIAL; E=VERIFICADO; L=VERIFICADO; C=VERIFICADO; R=VERIFICADO.

### 16. Sistemas impulsivos, con eventos o saltos

**Forma representativa:** flujo diferencial entre eventos y regla de reinicio \(x(t_k^+)=R_k(x(t_k^-))\), con instantes o superficies de evento definidos.

**Objeto y evolución:** trayectoria continua por tramos con discontinuidades o saltos prescritos. Un modelo impulsivo puede ser particular de un sistema híbrido, pero la terminología y las soluciones deben especificarse.

**Propiedades y resultados:** se estudian existencia, unicidad, estabilidad y atracción teniendo en cuenta tiempos de evento, reinicios, acumulación y posibles múltiples impulsos. La revisión de Feketa, Klinshov y Lücken compara ecuaciones impulsivas, sistemas híbridos y formulaciones con distribuciones de Dirac, y advierte que no deben identificarse sin cuidado.

**Limitaciones:** la interpretación de impulsos mediante distribuciones requiere precisión; puede haber acumulación de eventos en tiempo finito (Zeno), soluciones que no se prolongan o reglas de reinicio ambiguas; no se deben trasladar automáticamente los criterios de estabilidad suave.

**Ejemplo educativo:** sistema que sigue una ecuación diferencial hasta un umbral y luego aplica un reinicio explícito.

**Relaciones:** solapamiento con híbridos/conmutados; los retardos pueden determinar eventos; los mapas de reinicio inducen componentes discretas.

**Evaluación:** D=VERIFICADO; H=PARCIAL; T=PARCIAL; P=PARCIAL; E=VERIFICADO; L=VERIFICADO; C=VERIFICADO; R=VERIFICADO.

### 17. Sistemas de dimensión infinita y semigrupos de operadores

**Forma abstracta:** \(u'(t)=Au(t)+N(u(t))\), donde \(A\) puede ser un operador no acotado en un espacio de Banach o Hilbert.

**Objeto y evolución:** el estado pertenece a un espacio funcional; la evolución se representa mediante un semigrupo de operadores \(S(t)\) cuando se satisfacen las condiciones pertinentes.

**Propiedades y resultados:** un semigrupo \(C_0\) cumple identidad, propiedad de composición y continuidad fuerte. Los teoremas de Hille–Yosida caracterizan generadores de semigrupos fuertemente continuos bajo condiciones de resolvente. Las EDP evolutivas pueden formularse como problemas de Cauchy abstractos. La existencia de atractores globales exige, típicamente, disipatividad y compacidad/asintótica compacta u otras hipótesis equivalentes del marco usado.

**Limitaciones:** los operadores pueden ser no acotados y tener dominios propios; la topología del espacio afecta la continuidad y compacidad; existencia de semigrupo no implica automáticamente atractor compacto; resultados de dimensión finita no se transfieren directamente.

**Ejemplo educativo:** ecuación del calor como evolución en un espacio de funciones.

**Relaciones:** marco analítico para EDP, ecuaciones con retardo y otras evoluciones infinitas-dimensionales; generaliza el papel de la exponencial matricial en espacios funcionales.

**Evaluación:** D=VERIFICADO; H=PARCIAL; T=PARCIAL; P=PARCIAL; E=VERIFICADO; L=VERIFICADO; C=VERIFICADO; R=VERIFICADO.

## 4. Comparación transversal: resultados obtenidos

### 4.1 Comparación de datos iniciales y espacios de estado

| Familia/estructura | Dato inicial típico | Espacio de estado |
|---|---|---|
| EDO, lineal y no lineal | vector \(x_0\) | \(\mathbb R^n\) o variedad |
| Mapa discreto | vector \(x_0\) | espacio donde actúa el mapa |
| Periódicamente forzado | vector y fase/tiempo inicial | producto con fase |
| Híbrido/conmutado | estado y modo/reglas de evento | unión de dominios o espacio híbrido |
| EDE | variable aleatoria inicial y filtración | espacio probabilístico de estados |
| Markov | estado inicial o distribución | espacio de estados o simplex |
| EDP | función inicial y datos de frontera | espacio funcional |
| Retardo | función histórica | espacio de funciones de historia |
| Hamiltoniano | coordenadas canónicas y estructura simpléctica | variedad simpléctica |
| Gradiente | estado y potencial/métrica | espacio con gradiente definido |
| Conservativo/disipativo | depende de la dinámica subyacente | espacio del sistema base |
| Redes | estados nodales y grafo | producto de espacios nodales |
| DAE | datos que satisfacen restricciones de consistencia | variedad/conjunto restringido |
| Impulsivo | estado, regla de eventos y reinicios | espacio con evolución por tramos |
| Semigrupo infinito-dimensional | vector funcional inicial | Banach/Hilbert u otro espacio funcional |

**Resultado:** no existe un tipo único de condición inicial que sirva para todas las familias. En particular, retardo requiere historia; DAE requiere consistencia; SDE requiere estructura probabilística; PDE requiere condiciones iniciales y de frontera; híbridos/impulsivos requieren reglas de flujo y salto.

### 4.2 Comparación de existencia y unicidad

- En EDO, Peano permite existencia local bajo continuidad, mientras Picard–Lindelöf añade una condición Lipschitz para unicidad local.
- En EDE, la existencia/unicidad depende de hipótesis sobre deriva y difusión, integrabilidad y marco probabilístico.
- En híbridos y sistemas con saltos, no unicidad puede ser inherente si las reglas permiten varias elecciones de flujo o salto.
- En DAE, consistencia y regularidad de restricciones son parte del problema de existencia.
- En PDE y semigrupos, la buena formulación se establece en espacios funcionales y puede referirse a soluciones clásicas, débiles o mild; estas nociones no deben mezclarse.
- En Markov, el objeto es una ley/proceso y la evolución de distribuciones; en espacios infinitos aparecen problemas técnicos adicionales como explosión.

**Resultado:** “existencia y unicidad” no es una casilla que se pueda marcar sin definir primero qué tipo de solución se estudia y en qué espacio.

### 4.3 Comparación de estabilidad, atractores y comportamiento asintótico

- EDO y mapas: estabilidad local mediante linealización cuando las hipótesis lo permiten; Lyapunov para métodos no lineales.
- Forzados periódicos: Poincaré/Floquet para órbitas periódicas y multiplicadores.
- Hamiltonianos: conservación de energía/estructura no implica atracción asintótica.
- Gradiente: energía no creciente; convergencia necesita condiciones adicionales.
- Conservativos: cantidades invariantes; no equivalen a estabilidad.
- Disipativos: pueden generar regiones absorbentes y atractores, pero se requieren hipótesis precisas.
- Markov: recurrencia, distribución estacionaria, ergodicidad y convergencia en ley son conceptos probabilísticos distintos de estabilidad determinista.
- PDE/semigrupos: atractores globales dependen de disipatividad y compacidad en espacios funcionales.
- Híbridos/impulsivos: deben adaptarse definiciones de estabilidad a flujos, saltos y posibles acumulaciones.
- Redes: estabilidad de sincronía depende de acoplamiento, topología y dinámica nodal.

**Resultado:** no se debe usar “atractor” como sinónimo general de equilibrio estable ni inferir convergencia a partir de una simulación finita.

### 4.4 Comparación de conservación y disipación

La conservación es una igualdad a lo largo de la trayectoria; la disipación suele expresarse mediante una desigualdad monótona o una propiedad de contracción. Son propiedades de una dinámica concreta, no dos familias de ecuaciones que agoten todos los casos. Un sistema puede tener varias magnitudes conservadas, disipar una energía, preservar volumen o no cumplir ninguna de esas propiedades en el marco considerado.

### 4.5 Comparación de sensibilidad

La sensibilidad a condiciones iniciales debe distinguirse de:
- dependencia continua garantizada por un teorema de buena formulación;
- amplificación exponencial local;
- inestabilidad numérica de un algoritmo;
- sensibilidad paramétrica;
- incertidumbre estocástica.

No son equivalentes. En particular, el caos determinista requiere una definición formal y no se deduce simplemente de una trayectoria visualmente irregular.

## 5. Matriz comparativa de las 17 entradas

| N.º | Familia/estructura | Tipo taxonómico | Tiempo | Estado/dato distintivo | Herramienta característica |
|---:|---|---|---|---|---|
| 1 | EDO | clase de ecuación | continuo | vector inicial | Picard–Lindelöf, Grönwall |
| 2 | EDO lineales | subfamilia | continuo | vector | exponencial matricial, espectro |
| 3 | EDO no lineales | subfamilia | continuo | vector | Lyapunov, variedades, bifurcación |
| 4 | Diferencias/mapas | clase de ecuación | discreto | iteración inicial | puntos fijos, espectro del jacobiano |
| 5 | Forzados periódicos | estructura de forzamiento | continuo/periódico | estado y fase | Floquet, Poincaré |
| 6 | Híbridos/conmutados | marco mixto | mixto | flujo, modo y saltos | dominios híbridos, estabilidad híbrida |
| 7 | EDE/SDE | clase estocástica | continuo aleatorio | variable aleatoria y filtración | Itô, martingalas |
| 8 | Markov | clase probabilística | discreto/continuo | estado o distribución | generador, Chapman–Kolmogorov |
| 9 | EDP evolutivas | clase de ecuación | continuo | función inicial/frontera | energía, semigrupos, regularidad |
| 10 | Retardo/funcionales | clase de ecuación | continuo con memoria | función histórica | espacio de historias, Lyapunov–Krasovskii |
| 11 | Hamiltonianos | estructura geométrica | usualmente continuo | estado simpléctico | geometría simpléctica, invariantes |
| 12 | Gradiente | estructura variacional | continuo | potencial y métrica | descenso de energía |
| 13 | Conservativo/disipativo | propiedad transversal | variable | invariante o función monótona | integrales primeras, Lyapunov/LaSalle |
| 14 | Redes/grafos | estructura de interacción | variable | estados nodales y grafo | Laplaciano, espectro, sincronización |
| 15 | DAE | clase de ecuación restringida | continuo | datos consistentes | índice diferencial, restricciones |
| 16 | Impulsivos/eventos | estructura de saltos | mixto | eventos y reinicios | mapas de salto, análisis Zeno |
| 17 | Semigrupos infinitos | marco funcional | usualmente continuo | vector funcional | Hille–Yosida, generadores |

## 6. Conclusiones de la revisión de las 17 familias

1. **La lista inicial era heterogénea.** Incluía subfamilias, propiedades y marcos de análisis junto a clases de ecuaciones. La revisión lo identifica expresamente para evitar comparaciones falsas.
2. **Las categorías se superponen.** La clasificación debe conservar etiquetas múltiples y no imponer una partición artificial.
3. **La elección depende del objeto matemático.** Antes de seleccionar un marco se debe determinar el espacio de estados, el tipo de tiempo, el dato inicial, las restricciones, la incertidumbre y la regularidad.
4. **No existe un teorema único de existencia/unicidad para todas las clases.** Cada familia exige nociones de solución e hipótesis propias.
5. **Estabilidad no equivale a conservación ni a disipación.** Son propiedades diferentes y deben evaluarse por separado.
6. **Simulación no sustituye demostración.** Los experimentos numéricos ilustran, pero no prueban por sí solos estabilidad global, existencia global ni caos.
7. **No se selecciona una ecuación ni una familia ganadora.** El espacio de posibilidades permanece abierto y la comparación debe continuar antes de cualquier decisión aplicada.

## 7. Evaluación consolidada D/H/T/P/E/L/C/R

Escala:
- `PENDIENTE`: sin análisis suficiente.
- `PARCIAL`: análisis y fuentes iniciales presentes; faltan pruebas, contraejemplos, condiciones o auditoría detallada.
- `VERIFICADO`: criterio cumplido con evidencia rastreable.
- `NO_APLICA`: solo con justificación expresa.

| Indicador | Resultado de esta revisión | Razón |
|---|---|---|
| D — Definición | VERIFICADO a nivel de ficha introductoria | Las 17 entradas tienen objeto y formulación representativa. |
| H — Hipótesis | PARCIAL | Se identifican condiciones críticas, pero falta compendio formal completo por subcaso. |
| T — Teoría | PARCIAL | Se identifican resultados característicos, pero no se desarrolló toda la teoría de cada familia. |
| P — Pruebas | PARCIAL | Se dan resultados y condiciones; no se incluyen demostraciones completas de todos los teoremas. |
| E — Ejemplos | VERIFICADO a nivel ilustrativo | Cada entrada tiene un ejemplo conceptual o analítico inicial; falta batería completa de contraejemplos. |
| L — Límites | VERIFICADO a nivel de revisión comparativa | Se registran límites principales y errores de transferencia entre marcos; quedan detalles por subfamilia. |
| C — Comparación | VERIFICADO a nivel transversal | Se compararon datos iniciales, existencia/unicidad, estabilidad, conservación/disipación y herramientas. |
| R — Referencias | PARCIAL | Fuentes académicas identificadas; la auditoría capítulo-teorema y bibliografía por subfamilia continúa. |

**Regla de integridad:** la revisión comparativa de las 17 entradas queda cerrada en el nivel descrito; no se declara completa la demostración formal ni la investigación monográfica de cada subfamilia. Los estados PARCIAL son pendientes explícitos que deben retomarse en las etapas de profundización, no ventanas de análisis abandonadas.

## 8. Registro de cuestiones abiertas para etapas posteriores

### 8.1 Profundización por familia
- Demostrar los teoremas seleccionados y verificar hipótesis una por una.
- Construir contraejemplos para existencia sin unicidad, solución local sin globalidad, estabilidad sin atracción, conservación sin estabilidad y problemas mal planteados.
- Separar soluciones clásicas, débiles, mild, fuertes y débiles probabilísticas.
- Examinar los criterios de explosión, continuación y completitud.

### 8.2 Funciones, funcionales y operadores
Debe estudiarse un catálogo más amplio: transformaciones lineales/afines/no lineales, aplicaciones vectoriales y escalares, funcionales, operadores lineales/no lineales, operadores diferenciales, integrales y de evolución, generadores infinitesimales, funciones de Lyapunov, energías, distancias, métricas, similitudes, núcleos, proyecciones, observaciones, transiciones, agregaciones y funciones probabilísticas. Cada tipo tendrá su dominio/codominio, regularidad, invertibilidad, composición, estabilidad y condiciones de uso.

### 8.3 Propiedades transversales pendientes
- Estabilidad de Lyapunov, asintótica, exponencial, estructural y robusta.
- Equilibrios, ciclos, conjuntos invariantes, atractores y cuencas.
- Sensibilidad inicial frente a sensibilidad paramétrica.
- Bifurcaciones y teoría cualitativa.
- Conservación, disipación, reversibilidad y medidas invariantes.
- Caos con definiciones formales y condiciones de aplicabilidad.
- Métodos de aproximación y análisis de error numérico.

### 8.4 Continuidad con la directiva matemática previa
Se preservan como preguntas abiertas de la arquitectura abstracta, sin implementarlas ni resolverlas por anticipado:
- cómo se representan matemáticamente condiciones/estados iniciales;
- cuándo y bajo qué justificación características de una representación pueden intervenir como parámetros;
- cómo se representa una trayectoria;
- cómo se comparan representaciones y estructuras mediante funciones adecuadas;
- cómo se evalúan las propiedades de una comparación sin confundir distancia, similitud, probabilidad y orden.

Las funciones \(\Phi,\Psi,\Gamma,H,F\) siguen siendo símbolos de arquitectura pendientes de definición operacional; no se asigna automáticamente a ninguna una clase matemática particular.

## 9. Bibliografía académica inicial por familias

1. Hartman, P. *Ordinary Differential Equations*. SIAM, Classics in Applied Mathematics. DOI: https://doi.org/10.1137/1.9780898719222. El extracto editorial incluye el teorema de Picard–Lindelöf y condiciones de existencia/unicidad.
2. Stanford University, J. Luk. *Notes on Existence and Uniqueness Theorems for ODEs*. https://web.stanford.edu/~jluk/math63CMspring17/Existence.170408.pdf. Presenta Peano, Picard–Lindelöf y extensión.
3. University of California, Davis, J. Hunter. *Applied Mathematics 207: Dynamical Systems*, sección de sistemas discretos. https://www.math.ucdavis.edu/~hunter/m207/m207.pdf.
4. Purdue University, N. Yip. *Advanced Differential Equations: Asymptotics & Perturbations*, sección de teoría de Floquet y mapas de Poincaré. https://www.math.purdue.edu/~yipn/543/kutzAdvDiffEqnsAsymPert2025.pdf.
5. Sottinen, T. *A Gentle Introduction to Stochastic Differential Equations*. University of Vaasa lecture notes. https://lipas.uwasa.fi/~tsottine/lecture_notes/sde_sottinen.pdf.
6. University of Chicago, S. Lalley. *Continuous-Time Markov Chains*. https://www.stat.uchicago.edu/~lalley/Courses/312/ContinuousTime.pdf.
7. QuantEcon. *The Kolmogorov Forward Equation*. https://continuous-time-mcs.quantecon.org/kolmogorov_fwd.html.
8. Feketa, P., Klinshov, V., & Lücken, L. (2021). “A survey on the modeling of hybrid behaviors: How to account for impulsive jumps properly.” *Communications in Nonlinear Science and Numerical Simulation*, 103, 105955. DOI: https://doi.org/10.1016/j.cnsns.2021.105955.
9. Robinson, J. C. *Dimensions, Embeddings, and Attractors*, capítulo sobre EDP y semigrupos no lineales. Cambridge University Press. DOI: https://doi.org/10.1017/CBO9780511933912.012.
10. Scholarpedia. “Delay-differential equations.” https://www.scholarpedia.org/article/Delay_differential_equations.
11. Marsden, J. E., & Ratiu, T. S. *Introduction to Mechanics and Symmetry*, capítulo de sistemas Hamiltonianos en variedades simplécticas. https://pages.jh.edu/rrynasi1/PhysicalPrinciples/textbooks/Marsden%2BRatiu1999IntroductionToMechanics%2BSymmetry.pdf.
12. Mielke, A. (2023). *An introduction to the analysis of gradient systems*. WIAS Preprint 3022. DOI: https://doi.org/10.20347/WIAS.PREPRINT.3022.
13. Jalili, M. (2013). “Enhancing synchronizability of diffusively coupled dynamical networks: a survey.” *IEEE Transactions on Neural Networks and Learning Systems*, 24(7), 1009–1022. DOI: https://doi.org/10.1109/TNNLS.2013.2250998.
14. Brown, P. N., Hindmarsh, A. C., & Petzold, L. R. “Consistent Initial Condition Calculation for Differential-Algebraic Systems.” SIAM. DOI: https://doi.org/10.1137/S1064827595289996.
15. Trenn, S. “Solution concepts for linear DAEs: A survey.” En *Surveys in Differential-Algebraic Equations I*, Springer, pp. 137–172.
16. Bonn University, lecture notes on strongly continuous semigroups and hyperbolic evolution equations. https://www.iam.uni-bonn.de/users/lienstromberg/teaching/strongly-continuous-semigroups-and-hyperbolic-evolution-equations.
17. SIAM. *Finite Difference Schemes and Partial Differential Equations*, secciones de buena formulación y estabilidad de problemas iniciales/de frontera. DOI: https://doi.org/10.1137/1.9780898717938.

La bibliografía es inicial y no basta para marcar R como verificado en todas las fichas. En la fase de profundización cada teorema se vinculará a la fuente y sección exactas que respaldan su formulación.

## 10. Dictamen de cierre de esta etapa

**Etapa completada:** revisión comparativa inicial de las 17 familias/estructuras, identificación de solapamientos taxonómicos, comparación transversal de los elementos matemáticos esenciales, resultados principales, límites y pendientes.

**No completado:** demostraciones completas para todos los teoremas, revisión exhaustiva de cada subfamilia, bibliografía capítulo-por-capítulo, y desarrollo de todas las funciones/operadores.

**Decisión:** se cierra la etapa de comparación inicial de las 17 entradas y se conserva el inventario sin elegir familia ganadora. La investigación continúa, en el orden de la directiva, con la profundización de propiedades y teoremas de las familias y el estudio sistemático de funciones, funcionales y operadores. No se modifica el cierre A.1, la reevaluación formal de familias previamente archivada, ni los archivos fuente.
