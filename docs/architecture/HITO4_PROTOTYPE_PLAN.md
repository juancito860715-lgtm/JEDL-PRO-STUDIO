# Hito 4 — prototipos y consistencia visual del video completo

## Requisito principal
JEDL admite tres rutas:
- **Code-first:** StoryScript JSON declarativo y parámetros procedurales dirigen escenas, cámaras, animación, composición y tiempo. El JSON no ejecuta código arbitrario.
- **Reference-first:** imágenes del usuario quedan como activos persistentes y anclas para identidad, vestuario, escenarios, objetos, iluminación, paleta y estilo.
- **Hybrid (preferido):** las imágenes fijan el diseño aprobado; el código dirige todas las tomas, movimientos, cámaras, transiciones y tiempos.

La referencia no vive en un prompt aislado: se conserva en una biblia visual versionada y cada plano declara qué anclas hereda.

## Consistencia
La biblia define IDs estables, imágenes fuente, procedencia/derechos, hashes cuando exista el archivo real, nivel de bloqueo e invariantes. Cada plano hereda el estilo global, la identidad de sus personajes y el entorno. Todo cambio intencional de un rasgo bloqueado exige motivo y aprobación.
Estados: `reference-only` (referencia sin asset animable), `asset-bound` (ligada a asset reutilizable), `approved-asset` (asset revisado).

## Límites
- Se puede comenzar con una imagen; las vistas no presentes quedan desconocidas. Frontal, tres cuartos y cuerpo completo ayudan a definir personajes.
- Una imagen 2D no se convierte automáticamente en un personaje 3D riggeado. La animación 3D necesita un modelo/rig real. En 2D/2.5D se pueden animar imagen/capas, con límites de rotación y oclusión.
- En image-to-video/reference-to-video la consistencia depende del modelo concreto. Una imagen inicial no garantiza identidad estable entre clips; cada toma debe revisarse.
- Los clips generados son tomas/activos; JEDL conserva dirección, montaje, continuidad, audio y subtítulos en su timeline.

## Matriz de prototipos
| Ruta | Candidato | Prueba |
|---|---|---|
| 2D | PixiJS | sprites/capas, máscaras, parallax, alpha, cámara y memoria |
| 3D A | Three.js | mismo GLB riggeado, materiales, cámara, clips, morph targets y seeking |
| 3D B | Babylon.js | exactamente el mismo GLB, luz, cámara, timeline y semilla |
| Autoría | Blender → GLB | rig, clips, materiales, morph targets y portabilidad |
| Motion graphics | Motion Canvas | texto/gráficos, timing, frame seeking y secuencia |
| Reference-to-video | adaptador opcional, modelo por determinar | referencias de personaje/escena entre tomas, drift, coste, derechos, privacidad y ejecución local/remota |

No se elige motor por preferencia ni se comparan escenas con assets o ajustes distintos. Los modelos generativos se evalúan aparte de los renderers deterministas.

## Fixture común
El ejemplo StoryScript de dos escenas incorpora referencias placeholder y una Visual Bible con ancla global de estilo, ancla por personaje y entorno, tres planos, parámetros declarativos y semilla fija. Cada renderer recibe el mismo proyecto, GLB, texturas, cámara, luz, duración, frame rate y semilla.

## Puertas de aceptación
**CI:** IDs únicos; referencias a imágenes existentes; derechos restringidos rechazados; cada plano hereda estilo, identidad y entorno; overrides bloqueados requieren aprobación; tiempos dentro de escena; modo code/hybrid requiere plan declarativo; reference/hybrid requiere imágenes.

**Render:** mismo asset/rig, materiales, cámara, luz y frame rate; sin cambios de identidad/vestuario/paleta/escala sin override; sin flicker, popping o deformaciones; seeking determinista; medir carga, FPS, memoria, paquete y térmica.

**Export:** archivo real, no preview; dimensiones, frame rate, duración, streams, frame count, decode, audio/subtítulos y checksum; prueba en dispositivos declarados.

## Alcance de esta entrega
Este primer tramo crea contrato de biblia visual, ejemplo code/reference/hybrid, validador y pruebas negativas. No integra motores, modelos, servicios ni assets reales de personajes. No es benchmark ni prueba móvil. La selección del primer adaptador queda pendiente de la siguiente iteración de Hito 4.
