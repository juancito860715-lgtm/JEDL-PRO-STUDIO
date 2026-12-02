#!/usr/bin/env python3
"""Independent standard-library GLB container and animation/skin validator."""
from __future__ import annotations
import argparse
import hashlib
import json
import pathlib
import struct
import sys


def read_glb(path: pathlib.Path):
    raw = path.read_bytes()
    if len(raw) < 20:
        raise ValueError("GLB_TOO_SMALL")
    magic, version, total_length = struct.unpack_from("<4sII", raw, 0)
    if magic != b"glTF":
        raise ValueError(f"GLB_BAD_MAGIC:{magic!r}")
    if version != 2:
        raise ValueError(f"GLB_UNSUPPORTED_VERSION:{version}")
    if total_length != len(raw):
        raise ValueError(f"GLB_LENGTH_MISMATCH:header={total_length}:actual={len(raw)}")
    offset, document = 12, None
    while offset < len(raw):
        if offset + 8 > len(raw):
            raise ValueError("GLB_TRUNCATED_CHUNK_HEADER")
        length, kind = struct.unpack_from("<I4s", raw, offset)
        offset += 8
        chunk = raw[offset:offset+length]
        if len(chunk) != length:
            raise ValueError("GLB_TRUNCATED_CHUNK")
        if kind == b"JSON":
            document = json.loads(chunk.rstrip(b" \t\r\n\0").decode("utf-8"))
        offset += length
    if document is None:
        raise ValueError("GLB_JSON_CHUNK_MISSING")
    return raw, document


def validate(path: pathlib.Path):
    raw, doc = read_glb(path)
    nodes = doc.get("nodes", [])
    skins = doc.get("skins", [])
    meshes = doc.get("meshes", [])
    animations = doc.get("animations", [])
    rig_nodes = [n for n in nodes if n.get("name", "").endswith("_RIG")]
    skinned_nodes = [n for n in nodes if "skin" in n and "mesh" in n]
    if len(rig_nodes) != 2:
        raise ValueError(f"EXPECTED_TWO_RIG_NODES:found={len(rig_nodes)}")
    if len(skins) < 2:
        raise ValueError(f"EXPECTED_TWO_SKINS:found={len(skins)}")
    if len(skinned_nodes) < 2:
        raise ValueError(f"EXPECTED_TWO_SKINNED_MESH_NODES:found={len(skinned_nodes)}")
    for node in skinned_nodes:
        mesh = meshes[node["mesh"]]
        for primitive in mesh.get("primitives", []):
            attributes = primitive.get("attributes", {})
            if "JOINTS_0" not in attributes or "WEIGHTS_0" not in attributes:
                raise ValueError(f"SKIN_VERTEX_ATTRIBUTES_MISSING:{node.get('name')}")
    if any(not skin.get("joints") for skin in skins[:2]):
        raise ValueError("SKIN_WITHOUT_JOINTS")
    if len(animations) < 6:
        raise ValueError(f"EXPECTED_SIX_ANIMATIONS:found={len(animations)}")
    animation_results = []
    for animation in animations:
        name = animation.get("name", "")
        if not name:
            raise ValueError("ANIMATION_NAME_MISSING")
        durations = []
        for sampler in animation.get("samplers", []):
            accessor = doc.get("accessors", [])[sampler["input"]]
            bounds = accessor.get("min"), accessor.get("max")
            if bounds[0] and bounds[1]:
                durations.append(float(bounds[1][0]) - float(bounds[0][0]))
        duration = max(durations, default=0.0)
        if duration <= 0:
            raise ValueError(f"ANIMATION_DURATION_MISSING:{name}")
        animation_results.append({"name": name, "duration_seconds": round(duration, 6)})
    names = [item["name"].lower() for item in animation_results]
    for prefix in ("ember", "mint"):
        for clip in ("idle", "gesture", "walk"):
            if not any(name.startswith(prefix) and clip in name for name in names):
                raise ValueError(f"MISSING_CLIP:{prefix}_{clip}")
    result = {
        "status": "passed",
        "file": str(path),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "bytes": len(raw),
        "version": 2,
        "rig_nodes": [n["name"] for n in rig_nodes],
        "skin_count": len(skins),
        "skinned_mesh_nodes": len(skinned_nodes),
        "animation_count": len(animations),
        "animations": animation_results,
        "mesh_count": len(meshes),
    }
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("glb", type=pathlib.Path)
    parser.add_argument("--report", type=pathlib.Path)
    args = parser.parse_args()
    try:
        result = validate(args.glb)
        text = json.dumps(result, indent=2)
        print(text)
        if args.report:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(text+"\n", encoding="utf-8")
        return 0
    except Exception as exc:
        print(f"GLB_VALIDATION_FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
