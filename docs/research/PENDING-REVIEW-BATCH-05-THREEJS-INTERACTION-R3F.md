# Auditoría Pending Review — lote 05: Three.js interaction y React Three Fiber

**Snapshot:** `main@a7707238c9bccad14d6ed520598899ced723281c`  
**Fuente:** `CloudAI-X/threejs-skills@0e181866f095b5f06d005133876e926515390d95`  
**Resultado:** 2 documentos completos leídos y mapeados; 0 implementaciones aisladas; 0 pruebas ejecutadas.

## 1. Registro individual

| Skill | SHA-256 del manifiesto | Técnicas extraídas | Módulos JEDL | Evaluación |
|---|---|---|---|---|
| `threejs-interaction` | `46f60f3235aa11f2b89320cc2fb5b0adc167f3e8f0c717ba60ad1b006b41621f` | Raycaster, NDC, pointer events, hit data, planes, drag, Orbit/Map/Fly/FirstPerson/PointerLock/Trackball controls, TransformControls, DragControls, selection box, world/screen projection, lifecycle. | Editor, viewport, scene selection, camera controls, gizmos, picking, UI adapter. | Referencia útil para interacción de editor; no es parte del renderer de producción y requiere adaptarse a gestos/touch y controles del dispositivo objetivo. |
| `threejs-react-three-fiber` | `07c0f09516dce50c91c3d23c5baca83c35d161e1abe3d8460782aba56e9476fa` | Canvas, scene graph JSX, hooks, useFrame/useThree/useLoader, Suspense, pointer events, drei controls/helpers, instances/LOD, adaptive DPR, disposal, WebGPU factory y TSL. | UI/viewport React opcional, editor, scene adapter, asset loading, adaptive quality. | Condicional: solo aplica si el frontend se implementa con React Three Fiber. No es requisito del motor neutral ni del runtime PlayCanvas declarado en el README base. |

## 2. Conocimiento extraído

### Interaction
- Conversión de coordenadas de pointer a NDC usando el rectángulo del canvas, no el viewport global.
- Raycasting devuelve distancia, punto, cara, UV, normal, coordenadas baricéntricas e IDs de instancia/lote.
- Selección por capas, proxies invisibles y listas pequeñas de objetos para reducir el costo.
- Drag sobre planos mediante intersección de rayo-plano y gestión de casos paralelos/sin intersección.
- OrbitControls requiere update cuando hay damping/autoRotate; varios controles necesitan delta.
- TransformControls aporta gizmos y snapping; el objeto gizmo se agrega con getHelper.
- Box selection usa centros de bounding sphere dentro del rectángulo.
- Pointer events unifican mouse/touch/pen; la gestión de pointer capture permite arrastrar fuera de la superficie.
- Raycaster evalúa geometría CPU y no ve deformaciones que solo existan en vertex shader.

**Gap restante:** no aporta una capa de interacción completa para móvil, gestos multitouch específicos, accesibilidad, undo/redo, selección semántica, ni sincronización con un timeline de edición. El picking de geometría deformada necesita proxies o una representación de colisión explícita.

### React Three Fiber
- Canvas crea y administra renderer/scene/camera; JSX declara objetos y jerarquías.
- useFrame corre antes del render y favorece mutación mediante refs, no setState por frame.
- useLoader/useGLTF suspenden, cachean y comparten loaders; requieren Suspense.
- Pointer events usan raycasting y propagan eventos por la jerarquía.
- Drei encapsula controls, contact shadows, Environment, Text, Html, Bounds, Center, Instances, Detailed y adaptación de DPR.
- frameloop demand permite no renderizar cuando no hay cambios, pero los cambios imperativos necesitan invalidate.
- Disposal distingue objetos creados por JSX, primitives y recursos externos/cached.
- La ruta WebGPU necesita factory async, renderer.init y registro de elementos Three/WebGPU.
- Existen incompatibilidades concretas de helpers Drei con WebGPU o fallback WebGL2.

**Gap restante:** no enseña arquitectura del motor independiente de React, ni rendering offline, ni determinismo de timeline. useFrame y useLoader pertenecen al ciclo de React y no deben contaminar el core del proyecto.

## 3. Compatibilidad y decisión

- Ambas Skills apuntan a Three.js r186.
- React Three Fiber requiere React 19, @react-three/fiber 9.8 y @react-three/drei 10.7, según el documento.
- El runtime 3D descrito en el README base es PlayCanvas; por tanto, R3F queda clasificada como **condicional/no requerida** salvo que se decida construir el editor con React + Three.js.
- Los conceptos de selección, raycasting, camera control, lifecycle y adaptive quality se pueden trasladar a un adapter de editor, pero no sus APIs.
- Los controles que dependen de interacción de usuario no se usan en el renderer de exportación; la cámara de producción debe recibir un CameraTrack reproducible.
- Ningún ejemplo fue ejecutado y no se afirma compatibilidad móvil.

## 4. Pruebas aisladas exigidas

### Interaction
1. Fixture con objetos estáticos, skinned, instanced, proxy y shader-deformed.
2. Verificar NDC en canvas con scroll, escalado y safe areas.
3. Probar selección, drag, snapping, box selection y pointer capture.
4. Verificar selección táctil y cancelación de gestos.
5. Medir costo de raycasting y comprobar filtrado por layers/lista.
6. Confirmar que el editor no modifica CameraTrack de producción sin una acción explícita.

### React Three Fiber (solo si se elige)
1. Montaje/desmontaje y disposal sin fugas.
2. Suspense/cache, errores de carga y preloading.
3. frameloop always/demand/never y seeking.
4. Eventos y controles táctiles.
5. Backend WebGL/WebGPU y fallback real.
6. Dependencias/licencias, bundle size y rendimiento en dispositivo objetivo.

## 5. Estado de aceptación

| Requisito | Interaction | React Three Fiber |
|---|---|---|
| Documento completo leído | Sí | Sí |
| Técnicas extraídas | Sí | Sí |
| Mapeo modular | Sí | Sí |
| Necesidad para el core | Parcial/editor | Condicional |
| Compatibilidad de runtime probada | No | No |
| Implementación aislada | No | No |
| Pruebas/visual QA | No | No |
| MASTERED / READY TO APPLY | No | No |

## 6. Recuento acumulado Pending Review

- Three.js geometry, lighting, materials, postprocessing, shaders, performance.
- Three.js animation, fundamentals, loaders, asset pipeline.
- Three.js interaction, React Three Fiber.
- **Total leído y documentado: 12/146.**
- **Pendientes: 134/146.**
- Core + Imported: 25/25.
- Priority additions in PR #23: 24, pendientes de auditoría individual.
