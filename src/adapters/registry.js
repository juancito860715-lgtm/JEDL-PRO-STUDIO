export const ENGINE_ADAPTER_CATALOG = Object.freeze([
  Object.freeze({ id: "playcanvas-3d", kind: "3d-renderer", status: "selected", runtime: "playcanvas", version: "2.24.2" }),
  Object.freeze({ id: "pixijs-2d", kind: "2d-renderer", status: "selected", runtime: "pixi.js", version: "8.23.0" }),
  Object.freeze({ id: "threejs-3d", kind: "3d-renderer", status: "comparison-only", runtime: "three", version: null }),
  Object.freeze({ id: "babylonjs-3d", kind: "3d-renderer", status: "comparison-only", runtime: "@babylonjs/core", version: null }),
  Object.freeze({ id: "ffmpeg-media", kind: "media-processing", status: "independent", runtime: "ffmpeg+ffprobe", version: null }),
]);

export function createAdapterRegistry({ selected3d = "playcanvas-3d" } = {}) {
  const selected = ENGINE_ADAPTER_CATALOG.find((entry) => entry.id === selected3d && entry.kind === "3d-renderer");
  if (!selected || selected.status !== "selected") {
    throw new RangeError("Only an explicitly selected 3D adapter can be activated.");
  }
  return Object.freeze({
    selected3d: selected.id,
    get(id) {
      return ENGINE_ADAPTER_CATALOG.find((entry) => entry.id === id) ?? null;
    },
    forKind(kind) {
      if (kind === "3d-renderer") return selected;
      return ENGINE_ADAPTER_CATALOG.filter((entry) => entry.kind === kind && entry.status === "selected");
    },
    comparisonCandidates() {
      return ENGINE_ADAPTER_CATALOG.filter((entry) => entry.kind === "3d-renderer" && entry.status === "comparison-only");
    },
    catalog: ENGINE_ADAPTER_CATALOG,
  });
}
