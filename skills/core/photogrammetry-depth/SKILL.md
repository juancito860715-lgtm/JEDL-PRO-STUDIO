---
id: photogrammetry-depth
version: 1.0.0
domains: [photogrammetry, depth, reconstruction, gaussian-splatting, nerf, mesh, texture]
source: local-original
---
# Photogrammetry, depth and scene reconstruction

- Confirm capture rights and collect overlapping views with consistent exposure and adequate parallax.
- Record camera intrinsics, image dimensions, orientation and capture conditions where possible.
- Distinguish monocular depth estimation from metric depth; never present relative depth as measured geometry.
- Evaluate reconstruction scale, alignment, holes, occlusions, texture seams and geometric artifacts.
- Clean meshes, normals, topology, UVs, textures and LODs before animation or real-time use.
- For NeRF or Gaussian splats, document model format, renderer requirements, view coverage and mobile performance limits.
- Preserve source images and reconstruction parameters; do not infer private location details from imagery.
- Test target formats and devices before adopting a reconstruction method in production.
