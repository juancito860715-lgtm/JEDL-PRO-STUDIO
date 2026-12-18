# Entrada 4 — Informe de búsqueda y cotejo documental por fases

**Versión:** 0.1.0  
**Fecha:** 2026-12-18  
**Repositorio:** juancito860715-lgtm/JEDL-PRO-STUDIO  
**Rama de trabajo:** research/entrada-4-discrete-maps-audit-v0-1-0

## 1. Resultado de localización del original

Se inspeccionó el árbol recursivo de la rama main (1.106 rutas; árbol no truncado), se consultó la lista de ramas y se ejecutaron búsquedas de código en el repositorio para las expresiones «Auditoría teórica de mapas» y «Entrada 4». Las búsquedas exactas de código devolvieron cero resultados.

No se localizó un archivo que pueda identificarse con rigor como el original de «Entrada 4 — Auditoría teórica de mapas y sistemas en diferencias». Por ello no se inventa una comparación de líneas, párrafos o fórmulas originales. La versión consolidada se creó como reconstrucción trazable del desarrollo de las cinco fases que consta en la conversación.

## 2. Antecedentes localizados y por qué no se sustituyen por el original

### 2.1 Clasificación general de sistemas dinámicos

Archivos:
- docs/research/HSC_DYNAMICAL_SYSTEMS_CLASSIFICATION_v0.1.0.md
- docs/research/HSC_DYNAMICAL_SYSTEMS_CLASSIFICATION_v0.1.1.md

La versión 0.1.0 contiene doce secciones principales: propósito, definición general, ejes de clasificación, familias matemáticas, teoremas fundamentales, conceptos transversales, indicadores D/H/T/P/E/L/C/R, matriz inicial, clases de evidencia, bibliografía, pendientes y dictamen. La versión 0.1.1 conserva esa estructura y corrige la atribución bibliográfica de una referencia, sustituyendo la atribución incorrecta a Gerald Teschl por Thomas C. Sideris; registra el cambio en su historial.

Estos documentos son mapas amplios de familias de sistemas dinámicos. No son una auditoría desarrollada específicamente de mapas discretos y sistemas en diferencias en cinco fases. Se conservan intactos.

### 2.2 Auditoría de sistemas lineales afines

Archivo:
- docs/research/HSC_AFFINE_LINEAR_SYSTEMS_AUDIT_v0.1.0.md

Este documento tiene trece secciones: objeto, clasificación de equilibrios, traslación, estabilidad, sistema no autónomo, ejemplos, compatibilidad, implementación, pruebas, indicadores, referencias, reproducibilidad y evidencia CI. Su objeto principal es la ecuación diferencial afín continua \(\dot X=AX+b\), no la auditoría completa de mapas discretos que constituye esta Entrada 4. Se conserva intacto y no se copia como sustituto.

## 3. Estructura del documento Entrada 4 reconstruido

El documento creado en esta rama contiene diez secciones:
0. Procedencia documental.
1. Objeto, alcance y convenciones.
2. Fase 1 — Sistemas lineales y afines en tiempo discreto.
3. Fase 2 — Contracciones, Banach, Stein y Lyapunov.
4. Fase 3 — Ciclos periódicos, mapas de retorno y bifurcaciones.
5. Fase 4 — Sensibilidad, caos y entropía.
6. Fase 5 — Equivalencias, cocientes e invariantes.
7. Matriz transversal de hipótesis y límites.
8. Bibliografía y correspondencia BIB.
9. Registro explícito de cambios.
10. Dictamen y pendientes.

La numeración 0–10 es nueva para el documento reconstruido; no se presenta como numeración heredada de un original no localizado.

## 4. Cotejo de las cinco fases

| Fase desarrollada previamente | Contenido preservado en el consolidado | Ajustes incorporados | Resultado |
|---|---|---|---|
| 1. Sistemas lineales y afines | Iteración \(A^n\), radio espectral, bloques de Jordan, equilibrio afín, traslación y norma equivalente contractiva. | Se incorpora explícitamente la cota \(\|A^n\|\leq Cs^n\), que justifica la finitud y equivalencia de la norma construida. | Conservada y precisada. |
| 2. Contracciones, Banach, Stein y Lyapunov | Teorema de Banach, cotas de convergencia, potencias contractivas, ecuación de Stein y principio de LaSalle. | Se explicitan completitud y constante contractiva; subniveles compactos, invariancia positiva y disminución estricta en Lyapunov; se advierte que LaSalle no fuerza convergencia a un único punto. | Conservada y precisada. |
| 3. Ciclos y bifurcaciones | Órbita de período mínimo, mapa de retorno, matriz de monodromía, multiplicadores y ejemplos de estabilidad local/global. | Se añaden transversalidad, no degeneración y condiciones típicas de derivadas para transcritical y pitchfork; se evita inferir bifurcación solo por el multiplicador crítico. | Conservada y ampliada. |
| 4. Sensibilidad, caos y entropía | Sensibilidad, exponentes superiores de Lyapunov, Devaney, Li–Yorke, entropía, conjugación y mapa logístico. | Se elimina «sin puntos aislados» como hipótesis del teorema original de Banks; se precisa el alcance de Li–Yorke; se especifican dominio, parámetros, puntos fijos y casos críticos del mapa logístico. | Conservada y corregida. |
| 5. Equivalencias y cocientes | Relación de equivalencia, mapa inducido, identidad de iteradas, conjugación, semiconjugación e invariantes. | Se distingue la condición algebraica para que el mapa inducido esté bien definido de la condición topológica adicional de mapa cociente para asegurar continuidad. | Conservada y precisada. |

### 4.1 Contenido que no se elimina

No se elimina ningún resultado matemático de las cinco fases desarrolladas en la conversación por considerarlo innecesario. Las modificaciones cambian la precisión de hipótesis, el alcance de los teoremas y el registro de fuentes. Los ejemplos y contraejemplos se mantienen en la medida en que constan en el material de trabajo reconstruido.

### 4.2 Corrección sustantiva registrada: Banks

La formulación consolidada no exige que el espacio carezca de puntos aislados. La versión empleada indica: espacio métrico infinito, aplicación continua, transitividad topológica y densidad de puntos periódicos. Esta modificación sustituye expresamente la precisión errónea de la revisión anterior.

## 5. Correspondencia de referencias BIB-01 a BIB-09

| Código | Fase | Evidencia bibliográfica registrada |
|---|---|---|
| BIB-01 | 1 | Gu, *Discrete-Time Linear Systems*, estabilidad espectral y Stein. |
| BIB-02 | 2 | Jachymski, Jóźwik y Terepeta, teorema de Banach. |
| BIB-03 | 2 | Bullo, Cortés y Martínez, LaSalle discreto; criterios Lyapunov. |
| BIB-04 | 3 | Kuznetsov, bifurcaciones discretas y condiciones de no degeneración. |
| BIB-05 | 3 | Notas UC Davis, sección 2.13; Glendinning y Simpson, formas normales de mapas. |
| BIB-06 | 4 | Banks et al. (1992), formulación original sin añadir la condición de ausencia de puntos aislados. |
| BIB-07 | 4 | Li y Yorke (1975), período tres y conjunto scrambled. |
| BIB-08 | 4 | Lorenz, Universidad de Nuevo México; Knill, Harvard; mapa logístico. |
| BIB-09 | 5 | Universidad de Utrecht, propiedad universal de la topología cociente. |

La autoría y fecha de las notas de UC Davis permanecen pendientes de completar. Esa limitación se declara en la bibliografía del documento y no se oculta con metadatos inferidos.

## 6. Verificación de archivo y huellas

Archivo consolidado:
docs/research/ENTRADA_4_AUDITORIA_MAPAS_SISTEMAS_DIFERENCIAS_v0.1.0.md

Se recuperó nuevamente desde GitHub para verificar que el archivo está presente en la rama. Resultado registrado:
- Codificación: UTF-8.
- Tamaño recuperado: 20.756 bytes.
- Líneas: 383.
- Git blob SHA-1: 3460bbde094dca9c0cbe7450812af53f5199bf68.
- SHA-256: cfb465b6645054e6b72ecbe16d8cd56bb8182e22d98de54626e2310ab3abe408.
- Archivo sidecar: ENTRADA_4_AUDITORIA_MAPAS_SISTEMAS_DIFERENCIAS_v0.1.0.md.sha256.

La huella SHA-256 corresponde al contenido UTF-8 recuperado desde GitHub. La huella Git blob SHA-1 es un identificador de objeto distinto y no debe confundirse con SHA-256.

## 7. Dictamen

La búsqueda no localizó el original exacto. Los documentos cercanos se identificaron, clasificaron y conservaron sin cambios. La Entrada 4 se creó como reconstrucción autónoma, con estructura, cinco fases, bibliografía y registro de cambios explícitos. La reconstrucción permite continuar el trabajo, pero no sustituye una futura comparación literal si el original aparece en otra ubicación o bajo otro nombre.

No se afirma que el documento haya sido fusionado en main. Se encuentra archivado en la rama de trabajo indicada, con commit verificable.
