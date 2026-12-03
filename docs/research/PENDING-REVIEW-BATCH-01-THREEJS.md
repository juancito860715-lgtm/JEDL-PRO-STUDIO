# Auditoría Pending Review — lote 01: Three.js geometry, lighting y materials

**Snapshot auditado:** `main@a7707238c9bccad14d6ed520598899ced723281c`  
**Fuente:** `CloudAI-X/threejs-skills@0e181866f095b5f06d005133876e926515390d95`  
**Licencia registrada en vendor-manifest:** archivo `LICENSE` conservado bajo `skills/pending-review/cloudai-x-threejs-skills-LICENSE-0e181866f095.txt`; la verificación jurídica y de hash del archivo de licencia se mantiene como gate separado.  
**Resultado de este lote:** 3 Skills completas leídas y mapeadas; 0 implementaciones aisladas; 0 pruebas de ejecución/visual.

## 1. Registro individual

| Skill | SHA-256 del manifiesto local | Técnicas y APIs encontradas | Módulos JEDL | Decisión preliminar |
|---|---|---|---|---|
| `threejs-geometry` | `7d17cefac80196f3dd5068e2042e66244073925d24a55b7ca77534d594c5bc81` | Geometrías paramétricas, Lathe/Extrude/Tube, BufferGeometry, atributos e índices tipados, normales/UV/tangentes, morph targets, instancing, BatchedMesh, merge/weld, bounds y disposal. | Scene graph, geometry generator, character deformation, environment, VFX, performance. | Referencia técnica valiosa para el adapter Three.js; requiere revalidar API r186 y no resuelve por sí sola anatomía ni algoritmos matemáticos de criaturas. |
| `threejs-lighting` | `f12faf79625a7f42952124a5456d338e8399a65e16326c1a6a3239aa8e5ce489` | Tipos/unidades de luces, caída inversa al cuadrado para Point/Spot, shadows, bias/normalBias, cascaded SunLight, RectAreaLight, IBL/HDR, PMREM, light probes, helpers y costos de pases. | Lighting, materials, environment, renderer, visual QA. | Referencia útil para modelos de luz y operación Three.js; no sustituye radiometría completa, derivación de BRDF ni medición de apariencia. |
| `threejs-materials` | `7d17cefac80196f3dd5068e2042e66244073925d24a55b7ca77534d594c5bc81` | MeshBasic/Lambert/Phong/Standard/Physical/Toon, ORM, canales UV, roughness/metalness, transmission/IOR/sheen/iridescence/anisotropy, ShaderMaterial/RawShaderMaterial, alpha/blending/stencil, environment maps, TSL/NodeMaterial. | Materials, shaders, texture pipeline, characters, environments, compositing. | Referencia detallada de APIs y convenciones; falta derivar e implementar BRDF, color pipeline y pruebas de material patrón. |

**Nota de integridad:** el hash anterior de `threejs-materials` debe tomarse del registro de procedencia verificado por el manifiesto. El blob SHA del archivo Git es distinto del SHA-256 del contenido; no deben intercambiarse. La entrada de manifiesto es la autoridad para comparar el hash de archivo local.

## 2. Conocimiento extraído

### Geometry
- Construcción de mallas a partir de arrays de vértices, índices, normales, UV y colores.
- Actualización de buffers y recálculo de normales/bounds después de deformar.
- Reutilización de geometrías y reducción de draw calls con instancing, batching y merge.
- Morph targets y sus condiciones de inicialización.
- Tangentes MikkTSpace para mapas normales compatibles con glTF.
- Límites de renderer: Points de WebGPU a 1 px, LineLoop no soportado y diferencias en BatchedMesh.

**Gap restante:** no aporta un método completo de frame transportado, malla orgánica longitudinal, control de torsión, resolución de singularidades, ni anatomía procedural. Se debe estudiar junto con geometría diferencial, splines y deformación continua.

### Lighting
- Unidades distintas por tipo de luz: multiplicadores, candela/lumen y nits.
- Point/Spot con caída inversa al cuadrado y alcance/cutoff.
- Configuración de shadow map, cámara de sombra, bias, resolución y costo por luz.
- Iluminación de entorno HDR e importancia de mapping/color space.
- Light probes y aproximación ambiental mediante armónicos esféricos.
- Diferencias de backend entre WebGLRenderer y WebGPURenderer.

**Gap restante:** no sustituye modelos de transporte de luz, radiometría, exposición/calibración, BRDF ni una evaluación perceptual del resultado. Requiere escenas patrón con escalas y luces calibradas.

### Materials
- Selección de modelo según uso: unlit, diffuse, specular, PBR, physical y toon.
- Gestión de texturas color vs datos escalares, ORM y UV channels.
- Transmission, IOR, thickness y propiedades avanzadas.
- Propiedades de alpha, profundidad, blending, stencil y premultiplied alpha.
- ShaderMaterial/RawShaderMaterial exclusivos de WebGLRenderer y equivalencias TSL/NodeMaterial.
- Costo de transparencia, cambios de material, recompilación y disposal.

**Gap restante:** los valores de roughness/metalness no generan realismo automáticamente. Faltan medición de reflectancia, calibración de color, derivación BRDF/GGX/Fresnel, authoring de mapas y benchmarks visuales.

## 3. Compatibilidad y decisiones

- Estos documentos declaran como objetivo **Three.js r186**.
- Crimson Loong se inspeccionó previamente con Three.js **r180**. No se deben copiar llamadas/API sin revisar diferencias entre revisiones.
- El README del repositorio base declara PlayCanvas Engine 2.24.2 como runtime 3D elegido; por tanto, las Skills Three.js son conocimiento de referencia y no una autorización para cambiar el renderer.
- La transferencia a PlayCanvas requiere traducir conceptos y contratos, no copiar APIs de Three.js.
- No se importan dependencias, no se ejecutan scripts externos y no se marca ninguna de estas Skills como aprobada para producción.

## 4. Estado de aceptación

| Requisito | Estado |
|---|---|
| Documento completo leído | 3/3 en este lote |
| Técnicas y APIs extraídas | Sí |
| Mapeo a módulos | Sí |
| Compatibilidad/versiones revisadas | Riesgos identificados; prueba de runtime pendiente |
| Licencia y hash de licencia verificados | Pendiente de gate independiente |
| Implementación aislada | 0 |
| Pruebas automatizadas | 0 |
| Capturas visuales / comparación | 0 |
| MASTERED / READY TO APPLY | Ninguna |

## 5. Próximos documentos del mismo grupo

- `threejs-fundamentals`
- `threejs-animation`
- `threejs-asset-pipeline`
- `threejs-loaders`
- `threejs-postprocessing`
- `threejs-shaders`
- `threejs-performance`
- `threejs-interaction`
- `threejs-react-three-fiber`

No se contabilizan como leídos en este lote.
