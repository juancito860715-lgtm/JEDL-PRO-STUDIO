# Matriz maestra de capacidades, algoritmos y módulos JEDL

**Estado:** especificación de cobertura y aceptación — fase documental inicial.  
**Base:** JEDL-PRO-STUDIO `main@a7707238c9bccad14d6ed520598899ced723281c`; lectura de 25 Skills Core/Imported registrada en `CORE-IMPORTED-SKILLS-DEEP-AUDIT.md`.  
**Propósito:** convertir la lista de conocimientos en requisitos de ingeniería verificables. El número de Skills no limita el alcance: se incorporan referencias nuevas hasta cubrir las capacidades necesarias.

## 1. Regla de cobertura

Un dominio solo se considera cubierto cuando cada capacidad relevante dispone de:

1. Fundamento y definiciones.
2. Matemática: ecuaciones, unidades, convenciones, supuestos y límites.
3. Algoritmo: pasos, pseudocódigo, complejidad y casos degenerados.
4. Implementación independiente y versionada.
5. Contrato de entradas, salidas, errores y dependencias.
6. Pruebas automatizadas, pruebas negativas y evidencia visual/técnica.
7. Compatibilidad demostrada con el runtime y el dispositivo objetivo.

Una Skill es una fuente de conocimiento, no una prueba de dominio. La matriz se mantiene abierta: si una auditoría descubre una capacidad adicional, se añade una fila, no se fuerza dentro de una categoría inadecuada.

## 2. Matriz de los 15 dominios obligatorios

| Dominio | Conocimientos que deben quedar cubiertos | Matemáticas / algoritmos exigidos | Implementación y pruebas de aceptación |
|---|---|---|---|
| 1. Ingeniería matemática | Álgebra lineal 2D/3D, trigonometría, geometría euclidiana, geometría diferencial, cálculo, probabilidad, estadística, optimización y métodos numéricos. | Vectores, matrices, bases, transformaciones homogéneas, productos punto/cruz, cuaterniones, interpolación, splines, derivadas, integración, error, estabilidad y tolerancias. | Biblioteca matemática independiente con unidades y convenciones explícitas; fixtures de casos normales, límites, degenerados y comparación contra soluciones de referencia. |
| 2. Construcción de personajes | Anatomía, proporción, silueta, topología, escultura, retopología, UV, materiales, rigging y diseño de expresiones. | Perfiles paramétricos, superficies, normales, curvatura, pesos de skinning, deformación, morph targets y restricciones articulares. | Personajes de prueba con close-ups, articulaciones y expresiones; revisión de silueta, volumen, deformación, textura y consistencia multivista. |
| 3. Entornos procedurales | Terreno, erosión, arquitectura, vegetación, biomas, rocas, cielo, nubes, agua, clima y distribución de assets. | Ruido coherente, fractales, campos escalares, SDF, triangulación, Poisson disk, instanciación, erosión y modelos de oleaje. | Generador con seeds reproducibles, controles art-directable, LOD, límites de memoria y pruebas de repetición/cobertura/artefactos. |
| 4. Animación y coreografía | Keyframes, curvas, constraints, FK/IK, rig, skinning, locomoción, interacción, mocap, física y movimiento secundario. | Cinemática directa/inversa, cuaterniones, splines, frames locales, integración temporal, spring-damper, contactos y retargeting. | Personajes bípedos y no humanoides; pruebas de seek temporal, continuidad, contacto, foot sliding, límites articulares y repetibilidad. |
| 5. Cinematografía | Gramática de planos, composición, óptica, focal, sensor/FOV, exposición, foco, blocking, eje, continuidad, edición y ritmo. | Proyección perspectiva/ortográfica, profundidad de campo, trayectorias, look-at robusto, restricciones, suavizado temporal y sincronización con beats. | CameraTrack reproducible por tiempo absoluto; fixtures de plano inicial/medio/final, cortes, eje, eyelines y safe areas en varios formatos. |
| 6. Iluminación, materiales y shaders | Radiometría, color management, PBR, BRDF, sombras, IBL, HDR, GLSL, texturas, UV, normal maps y NPR. | Fresnel, microfacet/GGX, geometría y distribución, filtrado, muestreo, tone mapping, espacio lineal y anti-aliasing. | Shader testbed con materiales patrón, luces controladas, comparativas de color, estabilidad, compatibilidad GPU y perfiles de calidad. |
| 7. VFX y postproducción | Partículas, fuego, humo, lluvia, nieve, agua, volumetría, tracking, mattes, composición, grading, bloom, AO y motion blur. | Campos vectoriales, sistemas de partículas, advección, integración, profundidad, convolución/blur, composición alfa y muestreo temporal. | Escenas patrón para cada efecto; pruebas de alpha, flicker, determinismo, costo GPU, color y continuidad entre cuadros. |
| 8. Audio | Síntesis, DSP, voces, diálogo, música, SFX, espacialización, mezcla, loudness, stems, captions y lipsync. | Frecuencia, fase, filtros, FFT, envolventes, convolución, RMS, true peak, sample clock, sincronización y visemas. | Audio offline de referencia, stems, cue sheets, sync A/V, loudness, clipping, codecs y validación de la mezcla final. |
| 9. Ingeniería modular | Diseño de dominio, separación de responsabilidades, interfaces, eventos, contratos, dependencias, lifecycle, errores y versionado. | Grafos dirigidos, detección de ciclos, scheduling, orden topológico, estados y transacciones. | Cada módulo tiene contrato, mocks, pruebas unitarias/integración, inicialización/teardown y diagnóstico; ninguna dependencia implícita. |
| 10. Algoritmos de producción | Generación procedural, simulación, planificación, búsqueda, optimización, cachés, streaming y recuperación. | Complejidad temporal/espacial, estructuras de datos, seeds, Monte Carlo cuando proceda, métodos iterativos, tolerancias y error acumulado. | Benchmarks reproducibles, límites de recursos, pruebas adversariales y comparación contra casos patrón. |
| 11. Three.js y WebGL | Scene graph, geometría, buffers, materiales, cámaras, loaders, animación, WebGL, GLSL, postprocessing y GPU. | Proyección, normales, tangentes, indexación, buffers, shader stages, muestreo y sincronización CPU/GPU. | Adaptador con versión fijada; pruebas de render por tiempo absoluto, gestión de recursos, contexto perdido, memoria y visual regression. |
| 12. Rendimiento y escalabilidad | CPU/GPU, draw calls, batching, instancing, LOD, culling, compresión, texturas, memoria, temperatura y batería. | Complejidad, presupuestos por frame, overdraw, fill rate, memoria por recurso, percentiles y análisis de perfiles. | Perfilado en dispositivos objetivo; límites P50/P95, memoria, startup, thermal throttling y degradación de calidad controlada. |
| 13. Control de calidad | Pruebas de contratos, código, escenas, animación, audio, render, exportación, seguridad y regresión visual. | Métricas de error, tolerancias, similitud, detección de outliers, análisis temporal y muestreo. | Fixtures de referencia, reportes automáticos, revisión humana, pruebas negativas, reproducibilidad y artefactos de CI identificados por SHA. |
| 14. Ingeniería de Skills | Descubrimiento, lectura individual, procedencia, licencia, duplicados, riesgos, compatibilidad, extracción y evaluación de conocimiento. | Matriz de cobertura, trazabilidad, puntuación basada en evidencia y detección de solapamientos/gaps. | Registro por Skill con SHA, fuente, contenido, dominios, algoritmos, módulos, licencia, riesgos, estado y pruebas de capacidad. |
| 15. Reproducción de calidad cinematográfica | Dirección, arte, personajes, entornos, animación, cámara, luz, VFX, audio, edición, continuidad y acabado. | Métricas temporales y espaciales, composición, estabilidad, respuesta de materiales, coherencia de escala y sincronización. | Benchmark de secuencias de dificultad creciente, muestras renderizadas, comparación visual, revisión cuadro a cuadro y aceptación humana. |

## 3. Ecuaciones y procedimientos que deben formar parte del conocimiento implementable

Esta sección define un mínimo matemático, no un límite. Cada fórmula debe tener derivación, unidades, convención de coordenadas, casos límite, pruebas y fuente técnica.

### 3.1 Transformaciones y orientación

- Transformación homogénea: `p_world = M_world · p_local`.
- Composición: `M_world = M_parent · M_local`.
- Interpolación de orientación: SLERP entre cuaterniones normalizados, con tratamiento de antipodalidad.
- Cámara perspectiva: `x_clip = P · V · M · x_local`; documentar handedness, eje forward y convención de profundidad.

### 3.2 Curvas y movimiento

- Hermite cúbica: `p(u) = h00 p0 + h10 m0 + h01 p1 + h11 m1`, con `h00=2u³−3u²+1`, `h10=u³−2u²+u`, `h01=−2u³+3u²`, `h11=u³−u²`.
- Longitud de arco: aproximación acumulada `s_i = s_(i−1) + ||p_i−p_(i−1)||`; inversión de `s(t)` mediante búsqueda/interpolación monotónica.
- Tiempo de animación: todo frame se evalúa desde `state = evaluate(project, absoluteTime, seed)`; no se permite depender de deltas acumulados cuando se requiere seeking determinista.

### 3.3 Frames de transporte para cuerpos largos

- Tangente: `T_i = normalize(p_(i+1)−p_(i−1))`.
- Eje entre tangentes: `a = normalize(T_i × T_(i+1))`; ángulo `θ = atan2(||T_i × T_(i+1)||, T_i · T_(i+1))`.
- Transportar el vector normal con una rotación alrededor de `a) por `θ`, reortogonalizar y construir binormal `B = T × N`.
- Implementar casos casi paralelos y antiparalelos, evitar torsión no deseada, comparar Frenet vs rotation-minimizing/parallel-transport frames y medir continuidad angular.
- Construir superficies por anillos: `v(s,φ)=c(s)+r_n(s,φ)N(s)cosφ+r_b(s,φ)B(s)sinφ`; validar costuras, normales y degeneración en extremos.

### 3.4 IK de dos segmentos

Para longitudes `a,b` y distancia objetivo `d`, limitar `d` al rango alcanzable `|a−b| ≤ d ≤ a+b`; usar ley de cosenos `cos θ=(a²+b²−d²)/(2ab)`. Definir pole vector, plano de flexión, singularidades y orientación final. La solución debe probarse con targets dentro, fuera y en los límites del alcance.

### 3.5 Dinámica secundaria

Modelo amortiguado de referencia: `x'' + 2ζω x' + ω²(x−x_target)=0`. Definir `ζ), `ω), integración, paso fijo, estabilidad, unidades y reset determinista. No usar la ecuación como sustituto de una simulación completa cuando existan colisiones o constraints múltiples.

### 3.6 Oleaje y agua

Onda lineal de referencia: `η(x,t)=A cos(k·x−ωt+φ)`; dispersión de onda gravitatoria: `ω²=gk tanh(kh)`. Documentar límites de aproximación, superposición, normal/tangente, interacción con costa y sincronización de espuma/partículas. Para fluidos más complejos, estudiar modelos shallow-water, Navier–Stokes y métodos numéricos según el nivel de fidelidad requerido.

### 3.7 Materiales PBR

- Fresnel Schlick: `F = F0 + (1−F0)(1−V·H)^5`.
- Distribución GGX: `D = α² / [π((N·H)²(α²−1)+1)²]`; declarar convención de roughness y `α`.
- Completar con geometría/visibilidad, energía conservada, color space y validación de valores.
- No confundir material PBR con apariencia realista automática: escala, iluminación, textura, geometría y postproducción también condicionan el resultado.

### 3.8 Relojes de audio y vídeo

- Índice de muestra: `n = round(t · sampleRate)`.
- Índice de frame con FPS racional `f_num/f_den): `i = round(t · f_num/f_den)`, con política de redondeo declarada.
- Mantener timestamps enteros/racionales y validar deriva acumulada, discontinuidades y límites de cuadro.

### 3.9 DSP

Cubrir osciladores, fase, envolventes ADSR, filtros FIR/IIR, biquads, FFT, convolución, reverberación, espacialización, dinámica, loudness integrado, true peak y sincronización. Toda implementación necesita señales de prueba conocidas, análisis espectral y medición de salida.

## 4. Arquitectura de módulos y responsabilidades

| Módulo | Entradas | Salidas | Dependencias permitidas | Pruebas esenciales |
|---|---|---|---|---|
| Project/Config | manifiesto, versiones, perfiles | proyecto validado | contratos, almacenamiento | migración, IDs, datos incompletos |
| StoryScript parser | JSON y schema version | AST/eventos tipados | contratos | JSON inválido, referencias faltantes, campos desconocidos |
| Semantic validator | AST + registries | diagnóstico y plan validado | assets, personajes, escenas, timeline | IDs duplicados, tiempo fuera de rango, conflictos |
| Director/Shot planner | guion, referencias, duración | shot list y beats | análisis de referencia, continuidad | cobertura narrativa, duración, eje y geografía |
| Visual Bible/Style | referencias y estilo | anchors y style package | assets, contratos | herencia, overrides, drift |
| Asset registry | manifests, archivos, hashes | assets resueltos | storage, provenance | hash, licencia, rutas, dependencias |
| Scene graph | entidades, transforms, layers | escena neutral | contratos, assets | jerarquía, ciclo, orden, bounds |
| Environment generator | seed, parámetros, biome | geometría/materiales/instances | math, shaders, assets | seed, densidad, límites, LOD |
| Character builder | perfil anatómico, modelo, rig | personaje y anchors | geometría, materiales, rig | anatomía, silueta, escala, topología |
| Character deformation | skeleton/curve/pose | malla deformada | math, geometry | volumen, twist, normales, degeneración |
| Rig/IK | rig, targets, constraints | transforms articulares | math, character | alcance, singularidades, contacto |
| Animation scheduler | clips, events, time | pose en tiempo absoluto | timeline, rig, physics | seek fuera de orden, transiciones, determinismo |
| Mocap/retarget | landmarks/take + rig map | clip limpio | capture, rig, math | jitter, occlusion, foot sliding, units |
| Camera system | CameraTrack, targets, time | camera transform/projection | director, scene graph | framing, easing, continuity, seeking |
| Lighting/materials | style, lights, surfaces | render state | renderer, assets | color space, response, exposure |
| VFX/atmosphere | events, fields, seed, time | effects layers | scene, shaders, simulation | deterministic seeds, flicker, compositing |
| Audio engine | cues, stems, dialogue, sample clock | synchronized mix | timeline, media | drift, clipping, loudness, channel layout |
| Renderer adapters | normalized render plan | frames/previews | core contracts + one engine | API version, assets, deterministic capture |
| Post/media/export | frame/audio sequences, profile | encoded deliverable | renderer, audio, codecs | decode scan, metadata, frames, audio sync |
| QA/evidence | renders, logs, manifests | pass/fail report | all modules | regression, evidence SHA, visual review |

**Regla de dependencia:** el core no importa APIs privadas de motores. Los adapters traducen contratos. Ningún módulo debe ejecutar código arbitrario contenido en JSON. Los ciclos de dependencias se rechazan salvo que exista un contrato explícito de eventos.

## 5. Ciclo de ejecución que debe quedar documentado

1. Descubrir capacidades reales del dispositivo/runtime.
2. Cargar proyecto, validar versión y migrar si procede.
3. Validar schema, IDs, referencias y unidades.
4. Resolver assets y verificar hashes/licencias.
5. Construir Visual Bible, StylePackage y continuity anchors.
6. Compilar StoryScript a un plan normalizado.
7. Inicializar adapters y recursos con ownership explícito.
8. Evaluar la escena a tiempo absoluto.
9. Evaluar personajes, animación, cámara, VFX y audio desde el mismo reloj.
10. Renderizar cuadros y audio con seeds fijadas.
11. Componer, codificar y muxear.
12. Reabrir el archivo con herramientas independientes.
13. Ejecutar QA visual/técnico y registrar hashes, toolchain y evidencia.
14. Publicar únicamente si todos los gates obligatorios pasan.

Este orden es un **contrato objetivo**; no se declara todavía como orden real de inicialización del código existente. Cada adapter debe documentar su propio lifecycle y teardown.

## 6. Pruebas de capacidad por módulo

Cada módulo necesita, como mínimo:
- Prueba unitaria de cada algoritmo público.
- Casos límite y degenerados.
- Fixture de integración con sus módulos vecinos.
- Reproducción determinista desde tiempo absoluto.
- Prueba de recursos y teardown.
- Benchmark con perfil y versión fijados.
- Evidencia visual o de audio cuando el resultado sea perceptual.
- Diagnóstico legible ante capacidades no soportadas.
- Registro de versión, SHA de inputs y artefactos de salida.

## 7. Gaps explícitos que siguen abiertos tras la auditoría Core/Imported

1. Currículo matemático riguroso y derivaciones implementables.
2. Algoritmos de cuerpos largos y rotation-minimizing frames.
3. Anatomía procedural y deformación orgánica avanzada.
4. Locomoción, equilibrio y contactos de criaturas no humanoides.
5. Modelos y solvers de agua, fluidos, humo, nubes y volumetría.
6. Shader/BRDF y pipeline de color avanzado.
7. Cámara procedural y seguimiento determinista.
8. Síntesis DSP y mezcla offline completa.
9. Render determinista con checkpoint/recovery y render distribuido opcional.
10. Benchmark visual de anatomía, movimiento, materiales, composición, iluminación y flicker.
11. Auditoría individual de 146 Pending Review y 24 Priority.
12. Reconciliación de las decisiones de motor y versiones entre Skills, README, contratos y adapters.

## 8. Criterio de cierre global

La auditoría final solo puede declararse completa cuando:
- Todos los documentos de Skills y referencias que se decida conservar tienen ficha individual.
- Todos los 15 dominios y todos los módulos aplicables están mapeados sin celdas vacías injustificadas.
- Cada algoritmo requerido tiene fuente, fórmula, pseudocódigo, implementación y pruebas.
- Cada módulo tiene contrato, dependencias, lifecycle, errores y aceptación.
- Las referencias externas tienen procedencia, licencia y compatibilidad revisadas.
- No quedan contradicciones entre Skills, registro, README, arquitectura y código.
- Las capacidades críticas han pasado pruebas aisladas y de integración.
- Las afirmaciones de compatibilidad y calidad tienen evidencia reproducible.

Una capacidad no demostrada permanece marcada como abierta. No se oculta ni se presenta como cubierta.
