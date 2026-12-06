# Auditoría Pending Review — lote 02: Three.js shaders, postprocessing y performance

**Snapshot:** `main@a7707238c9bccad14d6ed520598899ced723281c`  
**Fuente:** `CloudAI-X/threejs-skills@0e181866f095b5f06d005133876e926515390d95`  
**Resultado:** 3 documentos completos leídos y mapeados; 0 implementaciones aisladas; 0 pruebas ejecutadas.

## 1. Registro individual

| Skill | SHA-256 del manifiesto | Técnicas extraídas | Módulos JEDL | Evaluación |
|---|---|---|---|---|
| `threejs-postprocessing` | `0063f5f544215748ed666d878f1d69112094e662792228445a3ab9a56d209fb1` | EffectComposer, RenderPass, OutputPass, bloom, selective bloom, Bokeh/DOF, SSAO, outline, film/glitch/halftone, ShaderPass, HDR buffers, built-in effects y RenderPipeline/TSL para WebGPU. | Post, compositor, cámara, VFX, color pipeline, renderer. | Gran referencia de API y orden de pases. No prueba seeking determinista; FilmPass/GlitchPass y el reloj interno requieren adaptación. |
| `threejs-shaders` | `8dc55ed6cc348abaad60851ae9f3f5ebcc6e3027dd7f7a55acc1832c73f11bca` | ShaderMaterial/RawShaderMaterial, GLSL ES 3.00, uniforms, varying, output color transforms, displacement, Fresnel, dissolve, instanced attributes, onBeforeCompile, chunks, debug, TSL/NodeMaterial. | Shader library, materials, deformation, atmosphere, VFX, post. | Aporta ejemplos concretos y diferencias WebGL/WebGPU. Faltan derivaciones completas, pruebas GPU y contratos de shader. |
| `threejs-performance` | `dacbf6a43ed280bdfcda2ce9fcf7a3f0ae54c25ed264e62f6e9a0117d6534285` | renderer.info, draw calls, triangles, geometries/textures/programs, merge/instancing/BatchedMesh/LOD, VRAM, KTX2, disposal, fill-rate, overdraw, shadows, CPU loop, raycasting, shader compile y compute GPU. | Performance, assets, renderer, scene, environment, simulation. | Excelente catálogo de medidas y optimizaciones; los contadores no son equivalentes a tiempos GPU y deben contrastarse con profiling real en móvil. |

## 2. Conocimiento extraído y limitaciones

### Postprocessing
- En WebGL, la cadena de pases debe conservar color lineal y aplicar tone mapping/output color space una sola vez con `OutputPass`.
- El orden de passes importa: render, efectos lineales, AA compatible, salida final.
- Bloom selectivo necesita separar la contribución emisiva y recomponerla con la imagen base.
- DOF consume profundidad; SSAO requiere geometría/depth/normal y tiene parámetros sensibles a escala.
- La vía WebGPU no es EffectComposer: usa RenderPipeline y nodos TSL.
- `renderer.setEffects()` tiene precondiciones HDR y limitaciones para efectos dependientes de delta time.

**Riesgo JEDL:** una cadena de postprocesado basada en el reloj interno de EffectComposer no garantiza que un frame solicitado fuera de orden sea idéntico. Se requiere un adapter que inyecte tiempo absoluto, seeds deterministas y estado explícito. El ejemplo de GlitchPass usa comportamiento aleatorio; no se adopta sin control de seed.

### Shaders
- ShaderMaterial compila como GLSL ES 3.00; RawShaderMaterial necesita declaraciones y configuración explícita.
- Uniforms se actualizan mediante `.value`; hay nombres reservados que colisionan con atributos/uniforms automáticos.
- La conversión de color y tone mapping debe estar en el shader o en el pipeline final, no duplicarse.
- Fresnel requiere comparar vectores en el mismo espacio de coordenadas; el documento ilustra un exponente artístico y no sustituye Fresnel-Schlick completo.
- `onBeforeCompile` modifica shaders integrados y requiere cache key cuando hay variantes.
- TSL/NodeMaterial sustituye ShaderMaterial/onBeforeCompile en WebGPU.

**Gap restante:** matemáticas BRDF/BSDF, normales bajo escalas no uniformes, derivadas de ruido, antialiasing temporal, precisión numérica y pruebas cruzadas de GPU no están desarrolladas como un curso completo.

### Performance
- Medir draw calls, triángulos, geometrías, texturas y programas antes de optimizar.
- Entender que sombras agregan pases; transparencia aumenta overdraw sin que draw calls reflejen el costo total.
- Merging, instancing y batching reducen llamadas, pero pueden degradar culling por bounds amplios.
- LOD reduce triángulos, no necesariamente draw calls.
- Texturas KTX2/Basis reducen memoria cuando el formato GPU comprimido es compatible; la fallback puede descomprimir.
- Disposición de recursos y ownership son esenciales para evitar re-subidas y leaks.
- Perfilado CPU y GPU son distintos: medir el tiempo de llamada JS a render no equivale a medir ejecución GPU terminada.
- Compute shaders permiten mover simulación de partículas al GPU, con costo de complejidad y sincronización.

**Riesgo JEDL:** varios ejemplos usan `Math.random()` y estados que se actualizan por delta; deben sustituirse por seeds y evaluación absoluta. La estimación de memoria WebGPU puede subestimar texturas comprimidas. Los límites de desktop no se trasladan a iPhone/Android sin medición.

## 3. Compatibilidad y transferencia

- Los tres documentos apuntan a **Three.js r186**.
- Crimson Loong usa una base previamente inspeccionada de **Three.js r180**: hay cambios de API documentados entre revisiones (por ejemplo, nombres de loaders, Timer y postprocessing).
- El runtime 3D seleccionado en el README base es PlayCanvas; estas Skills se conservan como conocimiento de referencia, no como decisión para volver a Three.js.
- Si se implementan conceptos en PlayCanvas, hay que traducir el algoritmo y probar el resultado, no copiar clases o nombres de Three.js.
- Licencia registrada en el vendor manifest; su hash, atribución y alcance de redistribución deben verificarse en el gate legal independiente.

## 4. Estado de aceptación

| Requisito | Estado |
|---|---|
| Documentos completos leídos | 3/3 en este lote |
| Técnicas/algoritmos extraídos | Sí |
| Mapeo a módulos | Sí |
| Versiones/riesgos identificados | Sí; compatibilidad de runtime sin probar |
| Licencia y hash legal verificados | Pendiente |
| Implementación aislada | 0 |
| Pruebas automatizadas | 0 |
| Capturas/benchmarks visuales | 0 |
| MASTERED / READY TO APPLY | Ninguna |

## 5. Recuento acumulado Pending Review

- Three.js geometry: leído.
- Three.js lighting: leído.
- Three.js materials: leído.
- Three.js postprocessing: leído.
- Three.js shaders: leído.
- Three.js performance: leído.

**Total Pending Review leído y documentado hasta este lote: 6/146.** Los otros 140 siguen sin contabilizarse como leídos. Los documentos Core e Imported se auditan por separado (25/25).
