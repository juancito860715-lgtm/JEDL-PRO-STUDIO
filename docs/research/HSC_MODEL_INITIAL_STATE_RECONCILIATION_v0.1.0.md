# H-SC — Reconciliación del estado matemático inicial

**Versión:** 0.1.0  
**Fecha:** 2026-12-15  
**Propósito:** recuperar el marco matemático que estaba establecido antes de la última expansión documental.  
**Estado:** línea base inicial recuperada y archivada; sin selección de ecuación, estimación de parámetros ni implementación dinámica.

## 1. Núcleo metodológico preservado

- La estructura semántica adjudicada es el contenido principal del estado H-SC.
- Las características de letras son moduladores lingüísticos potenciales de parámetros; no sustituyen la información semántica ni se convierten por sí mismas en relaciones semánticas.
- No se escoge anticipadamente una ecuación.
- Se investigan las funciones de transformación y las arquitecturas alternativas antes de decidir una representación.
- No se confunden relación semántica, relación lingüística, asociación cultural, contexto ni causalidad.
- La coaparición histórica no se trata como relación causal.
- El histórico se utiliza conservando orden, duplicados y contexto año-mes; no se asignan fechas diarias inexistentes.

## 2. Sistema dinámico que figuraba en el estado inicial

La referencia dinámica explícitamente formulada era el sistema de Lorenz:

\[
\dot{x}=\sigma(y-x)
\]

\[
\dot{y}=x(\rho-z)-y
\]

\[
\dot{z}=xy-\beta z
\]

Este sistema se conservó como hipótesis de referencia, no como ecuación seleccionada ni como demostración de que la dinámica caótica sea apropiada para el fenómeno semántico.

La propuesta de integración RK4, paso temporal \`dt=0.01\`, 2.000 pasos y \`β=8/3\` apareció en una formulación exploratoria anterior. No constituye una configuración aprobada ni parámetros estimados; deberá justificarse y compararse antes de fijarse.

## 3. Funciones matemáticas pendientes de definición

El núcleo de investigación se expresa mediante cinco funciones:

| Función | Pregunta matemática |
|---|---|
| \`Φ\` | ¿Cómo transformar las relaciones semánticas adjudicadas en una condición inicial? |
| \`Ψ\` | ¿Cómo, y bajo qué justificación, convertir rasgos lingüísticos en moduladores de parámetros dinámicos? |
| \`Γ\` | ¿Cómo representar la trayectoria dinámica sin perder las propiedades relevantes? |
| \`H\` | ¿Cómo comparar la representación dinámica con la estructura semántica de referencia? |
| \`F\` | ¿Cómo evaluar la comparación, cuantificar incertidumbre y ordenar resultados sin fuga de información? |

En particular:

\[
X_0=\Phi(R),\qquad
(\sigma,\rho,\beta)=\Psi(L),\qquad
Z=\Gamma(X(t))
\]

\[
D_j=H(Z,Q_j),\qquad
\mathcal{R}=F(D_{00},D_{01},\ldots,D_{99})
\]

Las funciones \`Φ\`, \`Ψ\`, \`Γ\`, \`H\` y \`F\` no estaban definidas de forma operacional. No se deben sustituir por reglas arbitrarias ni por fórmulas elegidas después de observar resultados.

## 4. Tres arquitecturas iniciales que deben compararse

### I. Estado inicial del antecedente y trayectoria común

\[
X_0(n_t)=\Phi(R(n_t))
\]

La estructura semántica del número antecedente determina una condición inicial. Desde ella se genera una trayectoria común que luego se compara con las estructuras de referencia.

### II. Estado inicial condicionado por candidato

\[
X_0(n_t,j)=\Phi(R(n_t,j))
\]

Cada candidato produce una condición inicial distinta. Esta arquitectura debe examinarse con especial atención a la definición previa de \`R(n_t,j)\` y a la prevención de fuga de información.

### III. Trayectoria común, representación y comparación posterior

\[
X_t=\operatorname{Lorenz}(X_0(n_t),\theta_t)
\]

\[
Z_t=\Gamma(X_t),\qquad
D_j=H(Z_t,Q_j),\qquad
S(j\mid n_t)=-\operatorname{Dist}(Z_t,Q_j)
\]

La dinámica se genera desde el estado del antecedente; la trayectoria se transforma y después se compara con las estructuras de referencia. La notación \`θ_t\` apareció en la formulación inicial; si los parámetros son estáticos o varían con el tiempo sigue pendiente de definición mediante \`Ψ\`.

Las arquitecturas I–III son alternativas estructurales del flujo de información. No son tres ecuaciones diferenciales distintas ni equivalen a una decisión sobre qué arquitectura gana.

## 5. Qué no estaba decidido

- No estaba seleccionada una ecuación definitiva.
- No estaban definidas operacionalmente \`Φ\`, \`Ψ\`, \`Γ\`, \`H\` ni \`F\`.
- No se había demostrado que Lorenz represente el fenómeno investigado.
- No se había determinado si los rasgos lingüísticos deben modular todos los parámetros o solo algunos.
- No se habían estimado parámetros con datos históricos.
- No se había realizado validación temporal fuera de muestra.
- No se había elegido entre las arquitecturas I–III.
- No se había establecido una familia alternativa de sistemas dinámicos como parte del núcleo inicial.

La exigencia de investigar familias completas sigue vigente. La investigación de otras familias dinámicas será una ampliación nueva, que deberá documentarse como tal y compararse con Lorenz sin desplazarlo por anticipado.

## 6. Relación con documentos posteriores

\`HSC_MODEL_FAMILY_REEVALUATION_v0.1.0.md\` se conserva sin modificación como análisis comparativo adicional generado después del cierre de A.1. Sus bloques B0–B5 y C1–C5 no deben confundirse con la línea base original acordada en las conversaciones anteriores. Se pueden tratar como propuestas exploratorias para revisión, no como decisiones que el investigador hubiera aprobado previamente.

Este documento no revoca ni reescribe el estado logrado. Aclara el punto de partida matemático y distingue el núcleo inicial de ampliaciones posteriores.

## 7. Estado de investigación fijado por el investigador

| Componente | Estado |
|---|---|
| Cierre documental A.1 | LOGRADO — conservar sin cambios |
| Reevaluación formal de familias ya archivada | LOGRADO — conservar sin cambios |
| Selección de ecuación | NO REALIZADO |
| Definición operacional de \`Φ, Ψ, Γ, H, F\` | PENDIENTE |
| Estimación empírica de parámetros | PENDIENTE |
| Ampliación del registro G/H/T | PENDIENTE |
| Validación temporal | PENDIENTE |

Una modificación de los componentes logrados solo se realizará si aparece una hipótesis nueva, una demostración, un análisis, una ecuación, una validación o una implementación que obligue a revisarlos. En tal caso se explicará la razón y se conservará la versión previa.

## 8. Próxima secuencia de trabajo

1. Mantener A.1 y la reevaluación formal archivada como línea base.
2. Usar exclusivamente el histórico canónico de 5.228 apariciones.
3. Investigar sistemáticamente familias alternativas de sistemas dinámicos y comparar sus propiedades con Lorenz, sin elegir anticipadamente.
4. Definir las condiciones matemáticas que deben cumplir \`Φ\`, \`Ψ\`, \`Γ\`, \`H\` y \`F\`.
5. Solo después de la comparación teórica, especificar qué pruebas analíticas, estructurales y temporales son válidas.
6. Versionar cada hipótesis o implementación nueva; no modificar lo ya logrado sin motivo demostrable.
