# H-SC — Índice de archivo, continuidad y próximos trabajos

**Versión:** 0.2.14
**Nota de continuidad:** la versión anterior v0.2.13 conserva intacta su cabecera histórica 0.2.8 y sus adendas v0.2.9–v0.2.13. Esta nueva versión regulariza la cabecera sin eliminar ni reescribir esas adendas.  
**Fecha:** 2026-12-15  
**Estado:** A.1 cerrada y congelada; reevaluación formal de familias conservada; cuatro flujos CI del PR #42 exitosos; histórico canónico de 5.228 apariciones incorporado y validado por CI; línea base matemática inicial recuperada.  
**Repositorio:** `juancito860715-lgtm/JEDL-PRO-STUDIO`, rama `main`.

## 1. Directivas metodológicas vigentes

1. La curaduría autoral del investigador es la fuente primaria para los significados de A.1.
2. WordNet no es requisito de cierre; sus relaciones automáticas no son evidencia autoral ni se importan automáticamente.
3. No seleccionar anticipadamente una ecuación; comparar familias completas antes de decidir.
4. No confundir relaciones semánticas, lingüísticas, culturales, contextuales, narrativas ni causales.
5. No inferir relaciones por mera coaparición.
6. No convertir desconocido/no adjudicado en ausencia.
7. No contar varias vistas G/H/T de una instancia como varias unidades de evidencia.
8. Preservar ID, participantes, tipo, contexto, procedencia, aridad y estado epistemológico.
9. Las coincidencias históricas no constituyen validación independiente.
10. No modificar `source.json` ni `curation.json` sin autorización explícita.

## 2. Estado A.1

| Documento | Contenido | Estado |
|---|---|---|
| `HSC_A1_ADJUDICATION_REGISTER_v1.2.1.md` | Inventario histórico de las 443 entradas | Conservado como antecedente; sus estados 438+5 quedan sustituidos |
| `HSC_A1_ADJUDICATION_REGISTER_v1.2.2.md` | Adenda formal de cierre | Vigente como decisión metodológica: 443/443 cerradas |
| `HSC_A1_ADJUDICATION_REGISTER_v1.3.0.md` | Registro integral con estado por cada fila | Auditoría fila a fila: 443/443 cerradas |
| `HSC_A1_EXCEPTION_RECONCILIATION_v0.1.2.md` | Reconciliación de las cinco antiguas excepciones | Cinco cerradas; WordNet no es requisito |
| `HSC_A1_EXCEPTION_AUTHOR_GLOSSES_v0.1.1.md` | Glosas autorales y categoría popular de 96-01 | Fuente autoral preservada |
| `HSC_A1_CLOSURE_AUDIT_v1.0.1.md` | Auditoría A.1 con evidencia CI run 49470678894 | 443/443; cero abiertas; 10/10 bloques; éxito |

**Dictamen:** A.1 está cerrada para los 443 registros bajo los cuatro criterios acordados. 96-01 «desafío» queda en la categoría popular «tragedia» como asociación contextual/cultural, no como sinonimia lingüística. Las frases de estado abierto que aparecen en los diez bloques son instantáneas históricas y quedan supersedidas por el registro vigente v1.3.0.

## 3. Datos fuente e integridad

| Archivo | Estado conocido |
|---|---|
| `data/semantic-dictionary/source.json` | 443 registros; SHA `88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40` |
| `data/semantic-dictionary/curation.json` | 534 asignaciones de categoría, 176 grupos automáticos de sinónimos y 1.439 relaciones automáticas; SHA `f610ea9753eab5b38c69748a2dbbdce339b7741e` |
| Registro canónico v0.1.3 | 24 instancias, 45 entidades y 14 contextos |
| `data/historical/Registro_historico_5228.txt` | Fuente activa única: 5.228 apariciones; SHA-256 `2a6ece70aec8a9ecc7ebf3476e5af68a5f1b51596fe964b350a2c9ffeabff60f`; 172 grupos año-mes, 2012-01 a 2026-04 |
| `historico.json` | 4.018 valores; retirado de la Biblioteca activa y enviado a la papelera; no es fuente de análisis |

La comparación secuencial confirmó que los 4.018 valores del archivo retirado son exactamente el prefijo inicial del registro canónico y omiten las últimas 1.210 apariciones. Los informes anteriores que utilizaron ese vector se conservan como antecedentes de auditoría, pero sus cifras no son resultados del histórico completo.

La fuente canónica fue copiada sin alterar orden, duplicados ni ceros iniciales. No se inventan fechas diarias: el contexto temporal disponible es año, mes y posición dentro de la secuencia mensual.

Validación implementada:
- `scripts/hsc/validate_historical_source.py`
- `tests/hsc/test_historical_source.py`
- `.github/workflows/hsc-historical-source.yml`

CI del histórico: run `49471868713`, conclusión `success`; los pasos de validación de la fuente y pruebas unitarias específicas finalizaron correctamente.

## 4. Representaciones G/H/T y validación estructural

| Artefacto | Contenido | Estado |
|---|---|---|
| `HSC_CANONICAL_RELATION_REGISTRY_SPEC_v0.1.0.md` | Especificación de identidad y procedencia relacional | Vigente |
| `schemas/hsc_relation_instance_registry.schema.json` | Vocabulario ampliado, versión 0.1.1 | Actualizado |
| `data/semantic-dictionary/relation_instances_v0.1.3.json` | Piloto de 24 relaciones, 45 entidades y 14 contextos | Nueva versión |
| `scripts/hsc/build_relation_views.py` | Generador G/H/T con validación del tipo relacional | Actualizado |
| `scripts/hsc/a1_closure_audit.py` | Conciliación automatizada fuente/registro A.1 | Incorporado |
| `tests/hsc/test_relation_views.py` | Reconstrucción, contexto, procedencia, no doble conteo y vocabulario | Suite ampliada |
| `tests/hsc/test_a1_closure.py` | Cobertura y estado de los 443 registros | Incorporado |
| `HSC_GHT_PILOT_APPLICATION_REPORT_v0.1.2.md` | Resultados y evidencia CI del piloto v0.1.3 | 13 pruebas; 24 aristas, 24 hiperaristas, 48 incidencias, 25 entradas tensoriales |

La instancia HSC-R-0024 registra la categoría popular de 96-01 «desafío» como asociación contextual. Sus dos contextos generan dos entradas tensoriales, pero sigue siendo una sola instancia y un solo ID de evidencia. El piloto real contiene relaciones binarias; la prueba n-aria continúa siendo sintética.

## 5. Procedencia de la curaduría semántica

`curation.json` conserva su contenido y SHA. La auditoría identificó:
- 534 asignaciones de categoría con revisor `JEDL-curator`.
- 176 grupos de sinónimos con revisor `WordNet-Auto`.
- 1.439 relaciones con revisor `WordNet-Auto`.

Los grupos y relaciones automáticos se tratan como candidatos de referencia, no como evidencia autoral activa. La auditoría registra 61 términos normalizados compartidos entre grupos, 6 grupos con duplicados internos normalizados y 8 tripletas término/predicado/término duplicadas. Las 1.439 relaciones están expresadas por términos, no por IDs de entrada. No se corrige ni elimina nada de `curation.json`; el runtime excluye esos candidatos hasta que exista adjudicación humana explícita.

Documento: `SEMANTIC_CURATION_PROVENANCE_AUDIT_v1.0.1.md`; artefacto CI run 49470678923.

## 6. Familias matemáticas reevaluadas

Documento de comparación formal ya archivado: `HSC_MODEL_FAMILY_REEVALUATION_v0.1.0.md`. Se conserva sin cambios como trabajo logrado.

La línea base matemática original, recuperada y conciliada en `HSC_MODEL_INITIAL_STATE_RECONCILIATION_v0.1.0.md`, es:
- estructura semántica adjudicada como contenido principal del estado H-SC;
- características de letras como moduladores lingüísticos potenciales de parámetros, no como estado semántico primario;
- sistema de Lorenz como referencia dinámica formulada, no seleccionada;
- cinco funciones pendientes: `Φ`, `Ψ`, `Γ`, `H` y `F`;
- tres arquitecturas iniciales I–III: estado inicial semántico del antecedente, estado inicial condicionado por candidato y trayectoria común seguida de transformación/comparación.

Los bloques B0–B5 y C1–C5 del informe comparativo se conservan como propuestas exploratorias añadidas posteriormente; no deben confundirse con decisiones originales aprobadas por el investigador. La exigencia de comparar familias completas permanece vigente. No hay ecuación seleccionada ni parámetros estimados.

## 7. Revalidación integral completada

Informe consolidado: `HSC_PRECORRECTION_REVALIDATION_REPORT_v1.0.0.md`. PR #42 se fusionó en main con merge commit `5151c0fd215a8a7e554c291330af9e5ff450c2f2`. Los cuatro flujos CI, ejecutados sobre el commit `fc454624c2cf7f74587706891cc5a80fd4685d6d`, concluyeron en success:

| Flujo | Run ID | Workflow | Resultado |
|---|---:|---:|---|
| Núcleo y arquitectura | 49470678941 | #111 | success |
| Motor semántico | 49470678923 | #56 | success |
| Gobernanza de skills | 49470678992 | #174 | success |
| Vistas relacionales H-SC | 49470678894 | #33 | success |

Artefactos: H-SC ID `16847107482`, SHA-256 `b2104b76508ae1a6dba32f153867318febcd1d1defd0826ba1821599626b1d19`; auditoría semántica ID `16847416178`, SHA-256 `dfc1396790f9e8e030df8e1fc60db221330b56b53710c9099983e05ba9aa7547`.

## 8. Próximos trabajos

1. Ampliar el registro canónico G/H/T desde relaciones explícitas de los diez bloques A.1, sin inferir por coaparición.
2. Investigar sistemáticamente familias alternativas de sistemas dinámicos y compararlas matemáticamente con Lorenz, sin seleccionar anticipadamente.
3. Definir dominios, codominios, restricciones e invariancias de `Φ`, `Ψ`, `Γ`, `H` y `F`.
4. Especificar pruebas analíticas y estructurales antes de cualquier estimación empírica.
5. Estimar parámetros únicamente con el histórico canónico validado de 5.228 apariciones y un protocolo temporal definido de antemano.
6. Realizar validación temporal cuando estén definidos el modelo, sus variables y el protocolo de evaluación.
7. Versionar cada hipótesis o implementación nueva; no modificar A.1 ni la reevaluación formal lograda salvo que una hipótesis o evidencia nueva obligue a revisarlas.

## 9. Trazabilidad

- A.1 cierre y reconciliación autoral: commits `471e725` y `3d00e37`; se conservan.
- Reevaluación matemática formal: commit `3c0646a`; se conserva.
- Revalidación integral del PR #42: merge commit `5151c0f`; cuatro flujos CI exitosos según el informe consolidado.
- Histórico canónico incorporado: `bc85563b7af53ecb5e1d37510a4759dbec541a51`.
- Documento de fuente canónica: `5c22c26ccba7f78249c7170e647c4bc5668076ec`.
- Línea base matemática inicial: `4e2ae7d03d5efef8101f61caf3724a4642af12cb`; notación corregida en `b63287da843ef656bef7dc412a8c69286af4adaa`.
- Validador histórico: `955d3274c4c01402cc12e1e300cb2538222d52cf`.
- Pruebas históricas: `591b0ae1bf6a6a8715574e948432bbc657b62b9c`.
- Workflow histórico: `0e536410b716080caadf1f26cc9421e5332b79d1`.
- CI histórico: run `49471868713`, conclusión `success`.
- El archivo de 4.018 valores fue retirado de la Biblioteca activa y enviado a la papelera.
- No se modificaron `source.json` ni `curation.json`.
- Índices v0.2.0–v0.2.7 conservados como antecedentes.


---

# Adenda de continuidad — índice v0.2.9

**Fecha:** 2026-12-15  
**Estado:** primera clasificación matemática general de sistemas dinámicos archivada; protocolo de indicadores establecido.  
**Documento nuevo:** `docs/research/HSC_DYNAMICAL_SYSTEMS_CLASSIFICATION_v0.1.0.md`  
**URL:** https://github.com/juancito860715-lgtm/JEDL-PRO-STUDIO/blob/main/docs/research/HSC_DYNAMICAL_SYSTEMS_CLASSIFICATION_v0.1.0.md

## A. Nueva directiva documental

Toda metodología, familia de sistemas, función, funcional, operador, propiedad o procedimiento matemático que se investigue deberá quedar documentado en GitHub y contar con indicadores de evaluación por evidencia. Se adopta el vector:

- **D:** definición.
- **H:** hipótesis y condiciones de aplicación.
- **T:** teoría y propiedades.
- **P:** prueba o demostración académica verificada.
- **E:** ejemplos y contraejemplos.
- **L:** límites y excepciones.
- **C:** comparación con alternativas.
- **R:** referencias académicas verificables.

Cada indicador admite `PENDIENTE`, `PARCIAL`, `VERIFICADO` o `NO_APLICA` justificado. No se calcula una puntuación global ponderada hasta justificar un método de ponderación; se conserva el vector de estados y sus evidencias.

## B. Clasificación general de sistemas dinámicos

El documento v0.1.0 establece ejes no excluyentes: tiempo continuo/discreto/híbrido; autonomía; linealidad; incertidumbre; dimensión y espacio de estados; y propiedades geométricas o físicas. Incluye un inventario inicial de EDO, mapas discretos, sistemas estocásticos, híbridos, EDP evolutivas, sistemas con retardo, Hamiltonianos, de gradiente, conservativos/disipativos, redes y sistemas algebraico-diferenciales.

Se documentan como teoremas/resultados que deben estudiarse: Peano, Picard–Lindelöf, Grönwall, continuación de soluciones, exponencial matricial y variación de constantes, estabilidad de Lyapunov, Hartman–Grobman y estabilidad local de mapas discretos.

## C. Estado real de la nueva entrega

La versión v0.1.0 es un mapa inicial y un programa de investigación, no una clasificación exhaustiva ni una certificación de todas las pruebas. La matriz de evaluación declara explícitamente los indicadores aún parciales o pendientes. No se declara una familia ganadora ni se modifica la línea base matemática, el cierre A.1 o la reevaluación formal archivada.

El trabajo se mantiene en el plano matemático general y educativo. No se realizarán pronósticos ni selección de resultados futuros.

## D. Trazabilidad de esta adenda

- Documento de clasificación: commit `8ebf93ef6a6e70c61e29ece430d10acc3c4258b5`.
- Índice v0.2.8 preservado como versión anterior.
- Esta adenda se publica como índice v0.2.9; no modifica `source.json`, `curation.json`, A.1 ni los informes previos.


---

# Adenda de corrección bibliográfica — índice v0.2.10

**Fecha:** 2026-12-15  
**Documento actualizado:** `docs/research/HSC_DYNAMICAL_SYSTEMS_CLASSIFICATION_v0.1.1.md`  
**URL:** https://github.com/juancito860715-lgtm/JEDL-PRO-STUDIO/blob/main/docs/research/HSC_DYNAMICAL_SYSTEMS_CLASSIFICATION_v0.1.1.md

La quinta referencia de la versión v0.1.0 contenía una atribución incorrecta de autor. La ficha editorial consultada identifica a **Thomas C. Sideris**, no a Gerald Teschl. Se publicó v0.1.1 para corregir los metadatos y conservar v0.1.0 como antecedente inmutable.

- Commit de v0.1.1: `06622170395e2098e74624f6c60c613538efe4e2`.
- La corrección no cambia la clasificación, las definiciones, los teoremas ni los estados de evaluación.
- El indicador R sigue PARCIAL en los elementos pertinentes: la bibliografía inicial aún requiere auditoría por capítulo y resultado.
- El índice v0.2.9 y los documentos anteriores permanecen preservados.


---

# Adenda — revisión comparativa de las 17 familias/estructuras, índice v0.2.11

**Fecha:** 2026-12-15  
**Documento:** `docs/research/HSC_COMPARATIVE_REVIEW_17_DYNAMIC_FAMILIES_v0.1.0.md`  
**URL:** https://github.com/juancito860715-lgtm/JEDL-PRO-STUDIO/blob/main/docs/research/HSC_COMPARATIVE_REVIEW_17_DYNAMIC_FAMILIES_v0.1.0.md  
**Commit del documento:** `1bd4d6286e9d77c645736907dbbc79a4de987286`.

## A. Trabajo ejecutado

Se realizó una revisión comparativa de las 17 entradas enumeradas en la clasificación inicial: EDO; EDO lineales; EDO no lineales; mapas discretos; sistemas periódicamente forzados; híbridos/conmutados; EDE/SDE; cadenas de Markov; EDP evolutivas; ecuaciones con retardo; Hamiltonianos/simplécticos; flujos de gradiente; conservativos/disipativos; redes/grafos; DAE; impulsivos/eventos/saltos; y sistemas infinitos-dimensionales/semigrupos.

El análisis identifica una corrección taxonómica importante: las 17 entradas no son clases mutuamente excluyentes. Algunas son subfamilias, otras son estructuras temporales, propiedades transversales o marcos analíticos. El documento conserva las 17 entradas como inventario de investigación, pero prohíbe tratarlas como una partición matemática disjunta.

## B. Resultado y evaluación

Se completó la comparación inicial de formulaciones, espacios de estado/datos iniciales, resultados de existencia/unicidad, estabilidad y comportamiento asintótico, conservación/disipación, limitaciones y herramientas características.

Estados consolidados de la etapa:
- D — Definición: VERIFICADO a nivel de ficha introductoria.
- H — Hipótesis: PARCIAL.
- T — Teoría: PARCIAL.
- P — Pruebas: PARCIAL; no se afirma que estén desarrolladas todas las demostraciones.
- E — Ejemplos: VERIFICADO a nivel ilustrativo.
- L — Límites: VERIFICADO a nivel de revisión comparativa.
- C — Comparación: VERIFICADO a nivel transversal.
- R — Referencias: PARCIAL; falta auditoría exacta capítulo-teorema por subfamilia.

## C. Cierre y continuidad

Se cierra la revisión comparativa inicial de las 17 entradas. No se elige una familia ganadora ni una ecuación. La profundización de teoremas, hipótesis, pruebas y contraejemplos queda registrada como siguiente trabajo; también continúan el catálogo de funciones, funcionales y operadores, las propiedades transversales y las preguntas matemáticas de la directiva anterior.

La siguiente fase no debe saltarse: se desarrollarán las fichas monográficas y pruebas pendientes, comenzando por los fundamentos de EDO y existencia/unicidad, y luego se avanzará por las demás familias y por las funciones/operadores en el orden documentado. No se altera A.1, el informe de reevaluación formal anterior ni los archivos fuente.


---

# Adenda — profundización EDO: existencia, unicidad y dependencia continua, índice v0.2.12

**Fecha:** 2026-12-15  
**Documento:** `docs/research/HSC_ODE_EXISTENCE_UNIQUENESS_v0.1.0.md`  
**URL:** https://github.com/juancito860715-lgtm/JEDL-PRO-STUDIO/blob/main/docs/research/HSC_ODE_EXISTENCE_UNIQUENESS_v0.1.0.md  
**Commit:** `5c100a31cee98e9f457a85fb5fd04456e8c863e1`.

## A. Trabajo ejecutado después del cierre comparativo de las 17 entradas

Se inició la profundización monográfica por EDO, según el orden establecido. El documento define el problema de valor inicial y diferencia existencia local, unicidad, dependencia continua, solución maximal y existencia global.

Se estudian Peano, Picard–Lindelöf, Grönwall y continuación. Se desarrolla una demostración educativa de Picard–Lindelöf mediante el teorema del punto fijo de Banach; se incluyen contraejemplos de existencia sin unicidad y de solución local sin prolongación global.

## B. Evaluación

- D — Definición: VERIFICADO.
- H — Hipótesis: PARCIAL.
- T — Teoría: PARCIAL.
- P — Pruebas: PARCIAL (prueba de Picard–Lindelöf incluida; Peano, Grönwall y continuación siguen pendientes).
- E — Ejemplos: VERIFICADO.
- L — Límites: VERIFICADO.
- C — Comparación: PARCIAL.
- R — Referencias: PARCIAL.

## C. Continuidad

No se declara concluida la teoría de EDO. Continúan pendientes la prueba completa de Peano, las pruebas formales de Grönwall y continuación, dependencia paramétrica, condiciones globales, estabilidad y comparación con otras teorías de solución.

La etapa comparativa de 17 familias sigue cerrada en el nivel declarado en v0.1.0. Se preservan A.1, la reevaluación formal previa y los archivos fuente.


---

# Adenda de corrección de secuencia — índice v0.2.13

**Fecha:** 2026-12-15

## 1. Aclaración obligatoria del alcance pendiente de las 17 entradas

La revisión comparativa inicial de las 17 familias/estructuras está archivada, pero no debe confundirse con la investigación profunda completa. La monografía inicial de EDO (`HSC_ODE_EXISTENCE_UNIQUENESS_v0.1.0.md`) también está archivada, pero su propia evaluación mantiene hipótesis, teoría, pruebas, comparación y referencias en estado PARCIAL.

**La directiva del investigador prevalece sobre cualquier secuencia sugerida anteriormente:** antes de considerar concluida la investigación de sistemas dinámicos y pasar a las demás líneas matemáticas, se debe completar el ciclo profundo de las 17 entradas. El estudio de EDO ya iniciado cuenta como parte de ese ciclo, no como autorización para dejar las otras 16 sin análisis.

## 2. Ciclo profundo obligatorio para las 17 entradas

Para cada entrada se completarán, según corresponda:

- definición formal, espacio de estados y datos iniciales;
- hipótesis de existencia, unicidad, dependencia y continuación;
- nociones de solución propias del marco;
- estabilidad local/global y comportamiento asintótico;
- equilibrios, órbitas, conjuntos invariantes, atractores y bifurcaciones cuando procedan;
- sensibilidad a condiciones iniciales y parámetros;
- conservación, disipación, reversibilidad y medidas invariantes;
- teoremas fundamentales con hipótesis exactas y demostraciones académicas verificadas;
- ejemplos y contraejemplos;
- limitaciones, comparación cruzada y referencias a secciones concretas;
- evaluación D/H/T/P/E/L/C/R con evidencia enlazada.

Las propiedades que no tengan sentido en una familia se marcarán NO_APLICA con justificación, no se forzarán artificialmente.

## 3. Puerta de cierre

No se pasará a la investigación general de funciones/funcionales/operadores, a la definición de `Φ, Ψ, Γ, H, F`, a la comparación de arquitecturas I–III ni a otros pendientes matemáticos hasta que:
1. las 17 fichas profundas estén completadas;
2. la comparación transversal esté actualizada;
3. los indicadores tengan estados respaldados por evidencia;
4. se publique un dictamen que distinga resultados demostrados, resultados de fuentes, ejemplos numéricos y cuestiones abiertas.

## 4. Continuidad de la directiva anterior

Después de superar esa puerta, se retomarán todos los pendientes heredados: catálogo de funciones y operadores; propiedades de dominio/codominio, regularidad, linealidad, invertibilidad, composición, acotación y estabilidad; funciones arquitectónicas `Φ, Ψ, Γ, H, F`; arquitecturas I–III; propiedades transversales; pruebas analíticas/estructurales; y ampliación G/H/T desde relaciones explícitas adjudicadas.

La estimación empírica y validación temporal quedan separadas y no se usarán para pronosticar ni seleccionar resultados futuros. El trabajo que continúe aquí se mantendrá en matemáticas generales, educación y análisis descriptivo no predictivo.

## 5. Corrección de archivo duplicado

Se eliminó el duplicado accidental `HSC_DYNAMICAL_SYSTEMS_17_FAMILIES_REVIEW_v0.1.0.md`; commit de eliminación: `e206d985ebb7465164efd8224541708a364ab027`. El documento canónico sigue siendo `HSC_COMPARATIVE_REVIEW_17_DYNAMIC_FAMILIES_v0.1.0.md`. No se modificaron A.1, la reevaluación formal previa, `source.json` ni `curation.json`.


---

# Adenda — auditoría de sistemas lineales afines, índice v0.2.14

**Fecha:** 2026-12-15  
**Documento:** HSC_AFFINE_LINEAR_SYSTEMS_AUDIT_v0.1.0.md  
**Estado:** análisis matemático general documentado; Skill Gate y siete pruebas unitarias ejecutados con éxito en GitHub Actions.

## A. Trabajo incorporado

Se documenta la familia autónoma afín X'=AX+b: existencia y clasificación del conjunto de equilibrios, traslación a sistema homogéneo, condiciones espectrales de estabilidad y distinción entre equilibrio instantáneo móvil y solución particular en el caso no autónomo.

## B. Verificación computacional delimitada

Se incorpora una utilidad independiente con aritmética racional exacta para resolver AX=-b, informar rango/nulidad, una solución particular y una base del núcleo, y calcular el residuo de una curva propuesta. La utilidad no consume ni modifica source.json, curation.json o el histórico; tampoco simula, estima parámetros ni selecciona un modelo.

La suite cubre los casos invertible/único, singular compatible/infinito, singular incompatible/sin equilibrio, residuo de trayectoria móvil, aritmética exacta y entradas inválidas. GitHub Actions run 49634346019 (run #5) concluyó SUCCESS sobre el commit 1c4575978c31b19fe60458a420a60b13cda09dbc: SKILL_GATE_OK y 7/7 pruebas unitarias aprobadas.

## C. Dictamen H-SC

Se conserva literalmente el dictamen metodológico: **desarrollado teóricamente; compatibilidad con H-SC sin demostrar**. La estructura semántica de A.1 no se presume vectorial; el significado de A, b y de los equilibrios no está establecido. No se selecciona una ecuación ni se estiman parámetros.

## D. Estado D/H/T/P/E/L/C/R

D, H, T, E y L se documentan para el ámbito matemático finito especificado; P, C y R permanecen parciales según el informe. La prueba computacional del clasificador algebraico no equivale a una demostración completa de estabilidad ni a compatibilidad semántica.

## E. Integridad y continuidad

No se modifican los documentos A.1 ni los archivos fuente/curación. La cabecera histórica v0.2.8 y las adendas v0.2.9–v0.2.13 quedan preservadas en el artefacto previo. La nueva versión v0.2.14 añade esta auditoría sin cambiar decisiones anteriores.


---

# H-SC — Índice de archivo, continuidad y próximos trabajos

**Versión:** 0.2.15  
**Fecha:** 2026-12-15  
**Documento anterior:** \`HSC_RESEARCH_ARCHIVE_INDEX_v0.2.14.md\`, preservado sin cambios.  
**Estado:** continuidad del ciclo profundo de las 17 familias; A.1 cerrada y congelada.

## Adenda — auditoría de sistemas no lineales de EDO

**Documento:** \`HSC_NONLINEAR_ODE_SYSTEMS_AUDIT_v0.1.0.md\`  
**Entrada:** 3 de 17 — sistemas no lineales de ecuaciones diferenciales ordinarias.  
**Estado:** desarrollo teórico sustantivo inicial; no cierra la entrada ni el ciclo profundo.

### A. Trabajo incorporado

Se profundizan la buena formulación local, continuación y crecimiento global; equilibrios no lineales; linealización y criterio espectral local; Hartman–Grobman; métodos directos de Lyapunov y LaSalle; primeras integrales; Poincaré–Bendixson y Bendixson–Dulac; persistencia de equilibrios y bifurcaciones representativas; ecuación variacional y sensibilidad; ejemplos y contraejemplos analíticos.

Se distingue expresamente el alcance local de la linealización, las hipótesis de hiperbolicidad, las condiciones de invariancia/compacidad y la restricción planar de Poincaré–Bendixson.

### B. Verificación computacional delimitada

Se añade una suite de siete comprobaciones numéricas de consistencia para fórmulas educativas cerradas: equilibrios logísticos, solución logística, decaimiento y crecimiento cúbico, degeneración del Jacobiano, conservación cuadrática en rotación y explosión en tiempo finito.

Estas pruebas verifican ejemplos particulares y no sustituyen demostraciones de teoremas. No consumen ni modifican \`source.json\`, \`curation.json\` ni el histórico canónico; no ajustan parámetros, no simulan datos H-SC y no evalúan candidatos.

### C. Dictamen H-SC

**Teoría matemática general desarrollada; compatibilidad con H-SC no demostrada.** No se elige esta familia ni una ecuación como modelo. A.1 y los documentos previos permanecen intactos.

### D. Estado D/H/T/P/E/L/C/R

- D — VERIFICADO para el alcance definido.
- H — PARCIAL; faltan variantes y auditoría exhaustiva por subcaso.
- T — PARCIAL; faltan subteorías cualitativas y globales.
- P — PARCIAL; no se reproducen todas las demostraciones de Hartman–Grobman, Poincaré–Bendixson y Hopf.
- E — VERIFICADO a nivel analítico ilustrativo.
- L — VERIFICADO para el alcance declarado.
- C — PARCIAL; falta comparación transversal actualizada de las 17 fichas profundas.
- R — PARCIAL; falta auditoría capítulo-teorema exhaustiva.

### E. Continuidad

La entrada 3 no se declara cerrada. La siguiente entrada prevista es la 4, mapas y ecuaciones en diferencias, manteniendo la puerta de cierre del ciclo profundo de las 17 entradas. No se pasa todavía al catálogo general de funciones y operadores ni a las funciones arquitectónicas \`Φ, Ψ, Γ, H, F\`.
