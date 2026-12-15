# H-SC — Reevaluación de familias matemáticas tras el cierre de A.1

**Versión:** 0.1.0  
**Fecha:** 2026-12-15  
**Estado:** reevaluación formal de familias completada; ajuste empírico temporal y validación predictiva no ejecutados.  
**A.1:** 443/443 entradas cerradas según `HSC_A1_ADJUDICATION_REGISTER_v1.2.2.md`.  
**Regla:** no seleccionar anticipadamente una ecuación.

## 1. Propósito

Revisar las familias definidas antes de la modificación de A.1 usando el nuevo estado adjudicativo. Esta reevaluación distingue:

- formulaciones matemáticas que son mapas de representación;
- familias de parámetros B;
- familias de dinámica C;
- funciones de comparación y ordenamiento;
- condiciones necesarias para una evaluación empírica reproducible.

El cierre de A.1 habilita el uso de las 443 entradas adjudicadas. No implica que todas las relaciones posibles estén enumeradas ni que el histórico temporal completo esté disponible en el entorno de ejecución.

## 2. Auditoría de entradas disponibles

| Recurso | Estado comprobado | Uso permitido en esta reevaluación |
|---|---|---|
| `source.json` | 443 entradas; SHA `88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40` | Inventario de expresiones y números |
| `curation.json` | 534 registros de categoría, 1.439 relaciones, 176 grupos de sinónimos; SHA `f610ea9753eab5b38c69748a2dbbdce339b7741e` | Las categorías pueden consultarse como anotaciones de curaduría; las 1.439 relaciones son atribuidas a `WordNet-Auto` y no se usan como relaciones autorales primarias |
| Registro canónico v0.1.2 | 23 relaciones explícitas, 43 entidades, 13 contextos; SHA `5227723b5869d4bcb34fc44cdf0d68e2273b4d78` | Piloto relacional G/H/T; no representa todas las relaciones de las 443 entradas |
| `historico.json` de Library | 4.018 valores ordenados; SHA-256 `55d941a8ec921abe916362684ef90cce0e6e5183a6c96a68019f73f10cf14a6c`; sin claves de año/mes | No se sustituye por el histórico temporal citado en el archivo de análisis anterior |
| Histórico temporal citado en el archivo estructural v1.3 | 5.228 apariciones y SHA declarado `2a6ece70aec8a9ecc7ebf3476e5af68a5f1b51596fe964b350a2c9ffeabff60f` | El archivo de valores original con ese SHA no está disponible en el conjunto de archivos recuperados en esta ejecución |

**Conclusión de integridad:** el vector de 4.018 valores y el histórico temporal de 5.228 apariciones tienen longitudes y hashes diferentes. No son intercambiables. No se inventan fechas, no se interpolan valores y no se declara una validación temporal basada en el vector incompleto/no reconciliado.

## 3. Familias de condiciones iniciales

### Familia I — Condición inicial derivada del estado semántico del antecedente

[
X_0(n_t)=Phi(R(n_t))
]

`R(n_t)` representa las relaciones adjudicadas y disponibles para el número antecedente. `Φ` transforma esa estructura en un estado inicial.

**Ventaja:** mantiene la condición inicial anclada al número actual y a su estructura semántica.

**Riesgo:** si `R(n_t)` no está completamente enumerada, la condición inicial depende de cobertura documental desigual. Además, esta familia por sí sola no distingue candidatos antes de evolucionar el estado.

**Condición de uso:** medir cobertura relacional por número y mantener separado lo desconocido de la ausencia adjudicada.

### Familia II — Condición inicial condicionada por el candidato

[
X_0(n_t,j)=Phi(R(n_t,j))
]

Esta familia incorpora una relación o compatibilidad entre el antecedente y cada candidato `j`.

**Ventaja:** permite comparar candidatos en la fase de construcción del estado inicial.

**Riesgo crítico:** puede introducir fuga de información si `R(n_t,j)` se construye con datos del resultado que se intenta evaluar. También puede multiplicar artificialmente la evidencia si una misma relación se cuenta varias veces.

**Condición de uso:** toda característica debe calcularse exclusivamente con información disponible antes del resultado objetivo; las proyecciones G/H/T de una misma instancia conservan un único ID de evidencia.

### Familia III — Transformación de trayectoria

[
Z_t=Gamma(X_t)
]

`Γ` transforma el estado dinámico en una representación comparable con las estructuras de los candidatos.

**Ventaja:** separa la dinámica de la función de comparación.

**Riesgo:** si `Γ` se define después de observar los resultados de prueba, la comparación deja de ser independiente.

**Condición de uso:** especificar `Γ` antes de la evaluación y documentar invariancias, escalas y pérdidas de información.

## 4. Familias de parámetros B

Se conserva la plantilla general:

[
	heta=	heta_0+B_Gphi_G(G)+B_Hphi_H(H)+B_Tphi_T(mathcal T)
]

No se presupone independencia entre las vistas.

| Familia | Construcción | Evaluación formal |
|---|---|---|
| B0 | Parámetros base, sin rasgos relacionales | Referencia necesaria para medir si la estructura semántica aporta información adicional |
| B1 | Rasgos del grafo multicapa | Interpretable para relaciones binarias; sensible a grado, densidad y agregación |
| B2 | Rasgos de incidencia hipergrafal | Preserva relaciones grupales; en el piloto actual todas las instancias son binarias, por lo que todavía no demuestra ventaja empírica sobre el grafo |
| B3 | Rasgos tensoriales por tipo/contexto | Conserva dimensiones contextuales; exige controlar dispersidad, rango y pérdida al matricizar |
| B4 | Combinación de vistas | Solo admisible con control explícito de doble conteo mediante IDs canónicos, ablación y análisis de colinealidad |
| B5 | Parámetros derivados del registro canónico tipado | Mayor trazabilidad de procedencia; depende de ampliar el registro más allá del piloto de 23 instancias |

**Resultado de la comparación:** B0 es la referencia; B1–B3 son familias alternativas; B4 no debe sumarse sin una prueba de redundancia; B5 es la arquitectura más trazable para preservar procedencia, pero su cobertura actual es piloto. No se estiman coeficientes ni se elige una familia ganadora.

## 5. Familias de trayectoria C

### C1 — Difusión sobre grafo

[
rac{dX}{dt}=-kappa L_GX,qquad L_G=D-A
]

Para un grafo no dirigido con pesos no negativos, (L_G) es semidefinido positivo. Con (kappa>0), el flujo es disipativo: los modos asociados a autovalores positivos decaen y los componentes conexos conservan su modo constante.

**Límite:** la difusión suaviza diferencias; puede borrar distinciones entre capas si se agregan relaciones de tipos diferentes.

### C2 — Difusión sobre hipergrafo

[
rac{dX}{dt}=-kappa L_HX,qquad L_H=I-Theta
]

Con un operador hipergrafal normalizado y una convención válida para nodos aislados, la dinámica puede analizarse mediante el espectro de (L_H).

**Resultado del piloto:** como las 23 relaciones canónicas actuales tienen aridad 2, el piloto no contiene relaciones n-arias reales que permitan probar una ventaja de dinámica grupal. La prueba n-aria previa fue sintética y no cuenta como evidencia del corpus.

### C3 — Operadores separados por tipo y contexto

[
rac{dX}{dt}=-sum_{r,kappa}kappa_{rkappa}L_{rkappa}X
]

Si cada (L_{rkappa}) es semidefinido positivo y todos los pesos (kappa_{rkappa}) son no negativos, la suma ponderada conserva esa propiedad y produce una dinámica disipativa.

**Ventaja:** conserva diferencias de tipo y contexto.

**Riesgo:** demasiados parámetros pueden resultar no identificables con cobertura escasa. Los pesos deben estimarse o someterse a sensibilidad, nunca fijarse para favorecer candidatos.

### C4 — Interacciones no lineales de orden superior

[
rac{dX_i}{dt}=f_i(X,	heta)+sum_{j,k}mathcal K_{ijk}X_jX_k
]

**Ventaja:** representa interacciones que no se reducen a difusión lineal.

**Riesgos:** estabilidad local y global no garantizada; sensibilidad a condiciones iniciales; posible crecimiento no acotado; número alto de coeficientes; difícil interpretación. La inclusión de términos de orden superior requiere relaciones grupales adjudicadas, no coaparición.

### C5 — Sistema de Lorenz como hipótesis dinámica

[
dot x=sigma(y-x),quad
dot y=x(ho-z)-y,quad
dot z=xy-eta z
]

Lorenz es una familia no lineal tridimensional con comportamiento dependiente de parámetros. Para parámetros positivos, el origen cambia estabilidad al cruzar el umbral (ho=1); en regímenes clásicos puede presentar dinámica caótica y sensibilidad a condiciones iniciales.

**Resultado de la reevaluación:** su riqueza dinámica no demuestra pertinencia semántica. No existe todavía una regla identificada que convierta rasgos lingüísticos en ((sigma,ho,eta)), ni evidencia de que una trayectoria caótica represente el fenómeno investigado. Se mantiene como hipótesis a comparar, no como modelo elegido.

## 6. Características lingüísticas y parámetros

La propuesta anterior:

[
(sigma,ho,eta)=Psi(L)
]

requiere definir (L) con rasgos lingüísticos medibles, estables y separados de las relaciones semánticas/culturales. La función (Psi) debe especificar normalización, escalas, parámetros libres y restricciones.

No se debe asignar significado semántico a una coincidencia ortográfica. Las características lingüísticas pueden evaluarse como una familia independiente y luego mediante ablación frente a modelos semánticos. No hay base para fijar ahora una influencia lingüística positiva, negativa o universal.

## 7. Comparación de trayectoria y candidatos

La estructura prevista permanece:

[
D_j=H(Z,Q_j),qquad
mathcal R=operatorname{Ordenar}(D_{00},ldots,D_{99})
]

Esta etapa requiere una definición previa de (Q_j), de la función (H), de la escala de distancia/similitud, del tratamiento de empates y de los datos que pueden conocerse en el instante de predicción.

En esta reevaluación no se producen listas de números futuros ni rankings accionables. El objetivo del documento es comparar propiedades matemáticas, trazabilidad, estabilidad e identificabilidad de las familias.

## 8. Resultado consolidado de la reevaluación

1. Las familias I, II y III siguen siendo mapas distintos y no deben fusionarse sin especificar sus dominios y codominios.
2. B0–B5 son comparadores, no una suma de contribuciones automáticamente válida.
3. C1–C3 ofrecen marcos lineales disipativos bajo condiciones explícitas de positividad y normalización.
4. C4 requiere evidencia relacional de orden superior y análisis de estabilidad.
5. C5/Lorenz no recibe prioridad por su complejidad ni por producir caos.
6. Las características lingüísticas permanecen como bloque experimental independiente.
7. El registro canónico v0.1.2 solo respalda un piloto de 23 relaciones; no cubre exhaustivamente las 443 entradas.
8. El histórico recuperado de 4.018 valores no coincide con el histórico de 5.228 apariciones citado por el archivo estructural v1.3. Por ello no se ajustan trayectorias a ese histórico ni se declara validación empírica temporal.

## 9. Pruebas necesarias para la siguiente ejecución empírica

- Recuperar el archivo histórico original cuyo SHA declarado es `2a6ece70aec8a9ecc7ebf3476e5af68a5f1b51596fe964b350a2c9ffeabff60f`, o documentar formalmente una nueva fuente temporal y su hash.
- Ampliar el registro canónico desde las afirmaciones explícitas de los diez bloques A.1; no importar relaciones automáticas de WordNet como relaciones autorales.
- Construir las vistas G/H/T desde una sola identidad de relación.
- Comparar B0–B5 mediante ablación, colinealidad, identificabilidad y sensibilidad.
- Analizar C1–C5 con condiciones iniciales y parámetros especificados antes de evaluar.
- Separar demostraciones analíticas, pruebas sintéticas, pruebas estructurales de corpus y evaluación temporal.

## 10. Dictamen

La reevaluación formal de todas las familias previamente definidas queda documentada. No hay ecuación seleccionada ni parámetros estimados. El cierre de A.1 elimina la exclusión de las cinco entradas, pero no reemplaza la expansión del registro canónico ni la recuperación del histórico temporal exacto. Por tanto, el análisis matemático conceptual puede avanzar con A.1 completo; el ajuste empírico y la validación temporal permanecen pendientes por límites de cobertura e integridad de los insumos.
