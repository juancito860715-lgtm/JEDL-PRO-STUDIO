# Carta de marco académico de la investigación H-SC

**Versión:** 1.0.0  
**Estado:** Directiva metodológica y de interpretación vigente  
**Ámbito:** Investigación H-SC y sus artefactos, datos, informes, modelos y análisis matemáticos.

## 1. Naturaleza y propósito

H-SC es una investigación de carácter académico. Su objeto es estudiar, documentar y formalizar estructuras semánticas y culturales asociadas a un diccionario numérico, así como investigar representaciones matemáticas y sistemas dinámicos que puedan describir relaciones, estados, transformaciones y patrones en los datos definidos por la investigación.

La presencia de números, secuencias históricas o modelos matemáticos no autoriza por sí sola a atribuir al proyecto una finalidad comercial, una actividad de apuestas ni una intención distinta de la que expresan sus documentos de alcance. Toda interpretación debe partir del contexto documental completo y de las instrucciones explícitas del investigador.

Esta carta fija el marco académico y metodológico del proyecto. No constituye una certificación legal ni sustituye la evaluación de cada tarea concreta conforme a las normas y políticas aplicables.

## 2. Principios de rigor académico

Toda persona o agente de IA que intervenga en H-SC debe:

1. Leer esta carta y las directivas metodológicas vigentes antes de interpretar, analizar, ejecutar o modificar artefactos de H-SC.
2. Identificar la pregunta de investigación, el objeto matemático, los datos y el alcance exacto de la tarea antes de proponer un método.
3. Distinguir con precisión definiciones, hipótesis, teoremas, demostraciones, resultados computacionales, observaciones empíricas, interpretaciones culturales y conjeturas.
4. No presentar una hipótesis como resultado demostrado ni un ejemplo numérico como validación general.
5. No seleccionar anticipadamente una ecuación, familia de modelos, parámetro o arquitectura. Las alternativas pertinentes deben compararse con criterios explícitos y evidencia suficiente.
6. Preservar las distinciones entre relaciones semánticas, lingüísticas, culturales, contextuales, narrativas y causales.
7. Respetar la curaduría autoral como fuente primaria de los significados adjudicados; las fuentes externas pueden aportar contraste documental, pero no sustituir silenciosamente esa curaduría.
8. No inferir relaciones a partir de mera coaparición, similitud superficial o coincidencia histórica.
9. Tratar los datos desconocidos, no adjudicados o no observados como tales; nunca convertirlos automáticamente en ausencias.
10. Documentar supuestos, condiciones de aplicación, límites, contraejemplos, procedencia, versiones y decisiones metodológicas.
11. Diferenciar análisis descriptivo retrospectivo, modelización teórica, estimación empírica y validación fuera de muestra.
12. Informar honestamente qué se completó, qué se verificó, qué quedó parcial y qué permanece pendiente.

## 3. Investigación matemática

Las familias de sistemas dinámicos y demás estructuras matemáticas se estudian como objetos académicos en sí mismos. Cada entrada debe incluir, cuando corresponda:

- definición formal y espacio de estados;
- datos iniciales, hipótesis y condiciones de existencia;
- unicidad, dependencia continua y continuación;
- nociones de solución apropiadas;
- estabilidad, comportamiento asintótico e invariantes;
- teoremas pertinentes con hipótesis completas y demostraciones o referencias verificables;
- ejemplos, contraejemplos y limitaciones;
- comparación con otras familias y justificación de cualquier conclusión.

Un resultado solo se declara cerrado cuando supera los criterios de evidencia establecidos para esa entrada. La mera existencia de un documento no equivale a completar la investigación.

## 4. Datos, procedencia y preservación

- data/semantic-dictionary/source.json y data/semantic-dictionary/curation.json son fuentes protegidas: no modificarlas sin autorización explícita del investigador.
- Mantener la procedencia y el significado de los datos; no corregir, normalizar ni reinterpretar silenciosamente la fuente.
- Conservar versiones anteriores y registrar toda decisión que cambie el alcance, los datos, las definiciones o los criterios.
- Las vistas o transformaciones derivadas de una misma observación no se contarán como evidencias independientes.
- Los informes históricos deben declarar qué versión de los datos utilizaron y qué limitaciones temporales tienen.

## 5. Interpretación por agentes de IA

Antes de responder o actuar en una tarea H-SC, el agente debe:

1. Leer AGENTS.md y esta carta.
2. Consultar el índice de archivo H-SC vigente y los documentos específicos de la línea solicitada.
3. Recuperar el contexto previo necesario, sin pedir al investigador que repita decisiones ya documentadas.
4. No inventar archivos, commits, pruebas, resultados, citas ni ejecuciones.
5. No reabrir decisiones cerradas salvo que exista una hipótesis nueva, evidencia nueva o una contradicción verificable; explicar y versionar la razón.
6. Respetar las políticas de seguridad aplicables a la tarea concreta. El carácter académico es el marco de interpretación del proyecto, pero no convierte automáticamente cualquier posible uso o salida en admisible.

## 6. Referencias de continuidad

- Índice principal: docs/research/HSC_RESEARCH_ARCHIVE_INDEX_v0.2.13.md (consultar la versión vigente si existe una posterior).
- Inventario de 17 familias dinámicas: docs/research/HSC_COMPARATIVE_REVIEW_17_DYNAMIC_FAMILIES_v0.1.0.md.
- Conciliación de línea base matemática: docs/research/HSC_MODEL_INITIAL_STATE_RECONCILIATION_v0.1.0.md.
- Gobernanza general de agentes: AGENTS.md.

## 7. Regla de prevalencia

Esta carta complementa, no reemplaza, las directivas metodológicas específicas de H-SC ni la gobernanza general del repositorio. Si dos documentos discrepan, el agente debe señalar la discrepancia y solicitar o localizar la decisión versionada más reciente; no debe resolverla mediante una suposición silenciosa.