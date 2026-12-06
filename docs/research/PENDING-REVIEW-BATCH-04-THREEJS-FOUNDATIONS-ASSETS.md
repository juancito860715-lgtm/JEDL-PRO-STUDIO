# Auditoría Pending Review — lote 04: Three.js fundamentals, loaders y asset pipeline

**Snapshot:** `main@a7707238c9bccad14d6ed520598899ced723281c`  
**Fuente:** `CloudAI-X/threejs-skills@0e181866f095b5f06d005133876e926515390d95`  
**Resultado:** 3 documentos completos leídos y mapeados; 0 implementaciones aisladas; 0 pruebas ejecutadas.

## 1. Registro individual

| Skill | SHA-256 del manifiesto | Técnicas extraídas | Módulos JEDL | Evaluación |
|---|---|---|---|---|
| `threejs-fundamentals` | `cb6a0db8f05bb7d8196cad0ca6ae245e2baec53da4675e1b94be4fa735ed8a09` | Scene, fog, perspective/orthographic/array/cube cameras, WebGL/WebGPU renderers, transforms, Object3D, vector/matrix/quaternion/color math, resize, tone mapping, color space, Timer, cleanup and bounds. | Core runtime, scene graph, camera, renderer, math adapter, lifecycle. | Es una guía API amplia; no sustituye un curso matemático ni la arquitectura de timeline determinista. |
| `threejs-loaders` | `ddf6ed2d7dfc809ce722482541fe88af7d349cd8066a4617fabaea865a2a831d` | LoadingManager, async loaders, GLTF/GLB, Draco, meshopt, KTX2, HDR/EXR/UltraHDR, textures, OBJ/MTL, FBX, STL, PLY, USD, URL modifier, cache, SkeletonUtils clone and disposal. | Asset registry, ingestion, material/texture pipeline, environment, character loading, runtime lifecycle. | Cobertura práctica fuerte; no verifica procedencia/hash/licencia por sí misma y no garantiza disponibilidad de codecs ni soporte móvil. |
| `threejs-asset-pipeline` | `25ca0a26ce01a1151c6757757569ef7bea56bc1af77b216c386c136060e5952d` | gltf-transform inspect/validate/optimize, Draco, meshopt, quantization, KTX2/Basis, WebP/AVIF, simplify, weld, join, instance, dedup, prune, SDK scripts and gltfjsx. | Asset build pipeline, CI, asset registry, runtime loaders, performance and delivery. | Referencia útil de compresión y validación; comandos, CLI y codecs deben fijarse por versión y probarse en CI antes de adoptar. |

## 2. Conocimiento extraído

### Three.js fundamentals
- Convención documentada: mano derecha, +Y arriba, +X derecha, +Z hacia el observador; cámara por defecto mira hacia −Z.
- Diferencia entre cámaras perspectiva y ortográfica; FOV, aspect, near/far y actualización de proyección.
- Jerarquía Object3D, matrices locales/mundo, reparenting con add/attach, layers, traversal y renderOrder.
- Vector3, Matrix4, Euler, Quaternion, composición/descomposición, SLERP y conversiones de color lineal/sRGB.
- Render loop con Timer, gestión de resize, WebGLRenderer, WebGPURenderer, TSL y cleanup de geometría/material/texturas.
- Frustum culling por bounding sphere, instancing, merging y LOD.

**Gap:** no desarrolla transformaciones en profundidad, óptica de cámara, cálculo de proyección derivado, geometría diferencial ni política de tiempo absoluto para rendering offline.

### Three.js loaders
- Barrera de carga y progreso coordinado con LoadingManager, Promise.all y loadAsync.
- Contratos de extensiones requeridas en glTF: Draco, meshopt y KTX2 necesitan loaders/decoders compatibles.
- Distinción entre texturas color sRGB y mapas de datos sin espacio de color.
- Carga de entornos HDR/EXR y reglas de mapping/PMREM.
- Diferencias entre formatos y conversión de atributos PLY Float64 para renderers que esperan Float32.
- Clonación correcta de personajes skinned con SkeletonUtils.clone y liberación recursiva de recursos.

**Gap:** no sustituye validación de manifiestos, hash, procedencia, licencias, sandbox de formatos, políticas de fallback ni pruebas de importación de todos los assets reales.

### Three.js asset pipeline
- Inspección antes/después de optimizar; validación oficial glTF como gate de CI.
- Elección de compresión según tipo de contenido: Draco, meshopt o quantization para geometría; KTX2/Basis para memoria GPU; WebP/AVIF para bytes de descarga.
- Trade-offs entre join, instance, weld, simplify, dedup y prune.
- Orden de operaciones: compresión final después de transformaciones que descomprimen geometría.
- Registro de extensiones y dependencias al usar NodeIO.
- Verificación del runtime loader correspondiente a cada extensión.

**Gap:** no define un catálogo propio de perfiles de calidad para personajes ni umbrales de error perceptual. Simplificación y cuantización deben medirse en silueta, deformación, normales, UV, animación y close-up; no se aprueban por reducción de tamaño solamente.

## 3. Riesgos de integración

1. **Versiones:** los tres documentos apuntan a Three.js r186. Crimson Loong se inspeccionó con r180. El runtime base JEDL declara PlayCanvas; no se copian APIs Three.js directamente.
2. **Dependencias de build:** gltf-transform CLI/SDK, Draco, meshopt, KTX-Software y sharp requieren versiones fijadas, licencia revisada, SBOM y CI reproducible.
3. **Carga determinista:** el renderer no puede iniciar la captura hasta que todos los assets requeridos estén resueltos o se haya aplicado un fallback declarado. Los eventos de progreso no son contrato de disponibilidad.
4. **Procedencia:** un loader no verifica SHA-256 ni derechos de redistribución. Asset registry debe comprobar hash, fuente, licencia, tamaño, extensiones y versión.
5. **Seguridad:** validar paths, URLs, tipos, tamaños, extensiones y errores; no ejecutar contenido arbitrario ni confiar en nombres o metadatos de archivos.
6. **Disposal:** los recursos pueden compartirse entre meshes; se necesita ownership/ref-counting o política equivalente para no liberar texturas todavía usadas.
7. **Móvil:** no hay prueba iOS/Android, de memoria real, tiempo de carga ni soporte de compresión GPU. Debe medirse por dispositivo y backend.
8. **Calidad:** simplificación/quantization/compression requieren comparativa visual y funcional con el original, especialmente en rigs, morph targets, normals y close-ups.

## 4. Pruebas aisladas exigidas

- Fixture glTF estático, riggeado, con morph targets, múltiples materiales, texturas ORM, HDR y cada extensión comprimida.
- Validar archivos originales y transformados con el validador glTF.
- Confirmar extensiones `extensionsUsed` y `extensionsRequired` y que cada archivo se carga con la combinación exacta de loaders.
- Round-trip de GLB: importar, inspeccionar, optimizar, reimportar y comparar transforms, clips, morphs, materials, UV y bounds.
- Medir bytes en disco, memoria GPU estimada/real, tiempo de carga, CPU y draw calls.
- Comprobar hash, licencia y provenance en el registro.
- Probar cancelación, fallo de red, archivo corrupto, recurso faltante y fallback.
- Verificar disposal y que assets compartidos continúen renderizando.
- Comparar frames antes/después de optimización y revisar artefactos de silueta/deformación.
- Ejecutar en CI con versiones fijadas y en dispositivo objetivo antes de declarar compatibilidad.

## 5. Estado de aceptación

| Requisito | Estado |
|---|---|
| Documentos completos leídos | 3/3 |
| Técnicas y APIs extraídas | Sí |
| Mapeo modular | Sí |
| Versiones/riesgos identificados | Sí |
| Licencia y hash legal verificados | Pendiente |
| Implementación aislada | 0 |
| Pruebas automatizadas | 0 |
| Visual QA y móvil | 0 |
| MASTERED / READY TO APPLY | Ninguna |

## 6. Recuento acumulado Pending Review

- Three.js geometry, lighting, materials, postprocessing, shaders, performance: 6.
- Three.js animation, fundamentals, loaders, asset pipeline: 4.
- **Total leído y documentado: 10/146.**
- **Pendientes: 136/146.**
- Core + Imported: 25/25.
- Priority additions in PR #23: 24, pendientes de auditoría individual.
