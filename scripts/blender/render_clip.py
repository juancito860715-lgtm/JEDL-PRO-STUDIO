#!/usr/bin/env python3
"""Render a 2-second Blender scene with Cycles CPU or EEVEE, then encode PNG frames."""
from __future__ import annotations
import argparse
import json
import pathlib
import subprocess
import sys
import bpy


def args_after_separator():
    argv = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--engine", choices=("CYCLES", "BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"), required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--ffmpeg", default="ffmpeg")
    return parser.parse_args(argv)


def main():
    args = args_after_separator()
    out = pathlib.Path(args.out).resolve()
    frames = out / "frames"
    frames.mkdir(parents=True, exist_ok=True)
    scene = bpy.context.scene
    scene.render.engine = args.engine
    scene.render.resolution_x, scene.render.resolution_y = 1280, 720
    scene.render.resolution_percentage = 100
    scene.render.fps = 30
    scene.frame_start, scene.frame_end = 1, 60
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = str(frames / "frame_")
    scene.render.image_settings.color_mode = "RGB"
    if args.engine == "CYCLES":
        scene.cycles.device = "CPU"
        scene.cycles.samples = 8
        scene.cycles.use_denoising = False
    elif args.engine.startswith("BLENDER_EEVEE"):
        if hasattr(scene, "eevee"):
            scene.eevee.taa_render_samples = 8
    for frame in range(1, 61):
        scene.frame_set(frame)
        bpy.ops.render.render(write_still=True)
    command = [
        args.ffmpeg, "-hide_banner", "-y", "-framerate", "30",
        "-start_number", "1", "-i", str(frames / "frame_%04d.png"),
        "-frames:v", "60", "-c:v", "mpeg4", "-q:v", "4",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out / "clip.mp4")
    ]
    completed = subprocess.run(command, check=False, capture_output=True, text=True)
    if completed.returncode:
        raise RuntimeError(f"FFMPEG_EXIT_{completed.returncode}: {completed.stderr.strip()}")
    report = {
        "status": "rendered",
        "engine": args.engine,
        "resolution": "1280x720",
        "fps": 30,
        "frames": 60,
        "duration_seconds": 2,
        "samples": 8 if args.engine == "CYCLES" else None,
        "device": "CPU" if args.engine == "CYCLES" else "software/runner OpenGL context",
        "encoder": "mpeg4",
        "distribution": "test-artifact",
    }
    (out / "render.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    print("BLENDER_RENDER_OK")
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
