# Auditoría Pending Review — lote 03: Three.js animation

**Snapshot:** `main@a7707238c9bccad14d6ed520598899ced723281c`  
**Fuente:** `CloudAI-X/threejs-skills@0e181866f095b5f06d005133876e926515390d95`  
**Documento:** `threejs-animation`  
**SHA-256 del manifiesto:** `0ab1b79cb977a1b5b03b247f9ef677acc76c3ee80d42904afb1b66838a19c481`  
**Resultado:** documento completo leído y mapeado; 0 implementaciones aisladas; 0 pruebas ejecutadas.

## 1. Técnicas extraídas

- Modelo de animación Three.js: AnimationClip (datos), AnimationMixer (evaluación sobre un root) y AnimationAction (control de reproducción).
- Tracks escalares, vectoriales, quaternion, color y booleanos; rutas a propiedades de nodos, materiales, huesos y morph targets.
- Interpolación lineal, smooth/cubic, discreta y Bezier con tangentes.
- Loop, reverse, pause, timeScale, clampWhenFinished, fades, crossfades, additive animation y mezcla por pesos.
- Carga de clips glTF y uso de SkeletonUtils.clone para clonar jerarquías skinned sin compartir skeleton indebidamente.
- Control de huesos después de mixer.update cuando se desea sobreescribir clips.
- Morph targets por nombre/índice y construcción manual de atributos.
- Retarget no está cubierto como algoritmo; la Skill se centra en el sistema de animación del runtime.
- Procedural motion con `MathUtils.damp`, que necesita delta time.
- TSL para deformación/colores animados en GPU, usando `time`, `deltaTime` y `positionLocal`.
- Gestión de bounding spheres de SkinnedMesh y liberación de caches del mixer.

## 2. Mapeo a módulos JEDL

| Módulo | Aplicación |
|---|---|
| Character rig / skeleton | Reproducir clips de GLB, localizar huesos, validar nombres y jerarquías. |
| Animation scheduler | Tracks, acciones, pesos, crossfades, additive layers y eventos de clip. |
| Facial animation | Morph target influences y tracks de visemas/expresión. |
| Procedural deformation | TSL/Shader displacement sobre pose ya skinned. |
| Timeline / StoryScript | Resolver clip, tiempo, pesos y estados desde el reloj maestro. |
| Asset registry | Validar clip names, morph names, skeleton y provenance del GLB. |
| QA | Revisar bounds, culling, pose, transiciones y seeking. |

## 3. Límites y riesgos de aplicación

- El ejemplo común `mixer.update(delta)` acumula estado; no equivale a evaluación pura por tiempo absoluto. JEDL necesita un adaptador determinista que permita seek no secuencial y que pruebe que la pose en el tiempo T no depende del orden de render.
- Los nodos TSL `time`/`deltaTime` reflejan el reloj del renderer; no deben sustituir silenciosamente el reloj canónico de StoryScript.
- El control procedural de huesos debe ocurrir en un orden explícito respecto a mixer/constraints, o un clip puede sobrescribirlo.
- Los morph tracks requieren nombres/índices que coincidan exactamente con el GLB.
- La deformación por shader necesita suficiente subdivisión y no corrige por sí sola las normales ni colisiones.
- La Skill no aporta anatomía, biomecánica, cinemática inversa avanzada, locomoción de criaturas, contacto con suelo, equilibrio, foot locking ni física de interacción.
- Apunta a Three.js r186; Crimson Loong fue inspeccionado con r180. No se asume compatibilidad directa.
- No se transfiere automáticamente a PlayCanvas; se reutilizan conceptos y contratos, no APIs de Three.js.

## 4. Requisitos para implementación aislada

1. Fixture GLB con rig, dos clips, morph targets y bounds conocidos.
2. Reproducción a 30/60 fps con misma pose en timestamp idéntico.
3. Seek fuera de orden (T2, T0, T1, T2) y comparación de transforms/morph weights.
4. Pruebas de loop, reverse, pause, crossfade, additive y final de clip.
5. Verificación de que dos instancias de personaje no comparten skeleton.
6. Prueba de bounds/culling durante animaciones que desplazan el personaje.
7. Capturas frontales/laterales y close-ups de articulaciones y expresiones.
8. Medición de CPU por mixer y número de personajes en dispositivo objetivo.

## 5. Estado de aceptación

| Requisito | Estado |
|---|---|
| Documento completo leído | Sí |
| Técnicas extraídas | Sí |
| Mapeo modular | Sí |
| Fórmulas/algoritmos derivados por completo | No; guía de API, no texto matemático exhaustivo |
| Compatibilidad de runtime probada | No |
| Implementación aislada | No |
| Pruebas/visual QA | No |
| MASTERED / READY TO APPLY | No |

## 6. Recuento acumulado

- Pending Review leídas y documentadas: **7/146**.
- Core e Imported leídas y documentadas: **25/25**.
- Prioridad importadas en PR #23: **24**, todavía pendientes de auditoría individual.
