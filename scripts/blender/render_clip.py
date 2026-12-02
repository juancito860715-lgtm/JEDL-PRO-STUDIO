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
    # Blender emits numbered sequences only when frame markers are present.
    # Remove stale files so the frame-count assertion cannot pass on leftovers.
    for stale in frames.glob("frame_*.png"):
        stale.unlink()
    scene.render.image_settings.color_mode = "RGB"
    if args.engine == "CYCLES":
        scene.cycles.device = "CPU"
        scene.cycles.samples = 8
        scene.cycles.use_denoising = False
    elif args.engine.startswith("BLENDER_EEVEE"):
        if hasattr(scene, "eevee"):
            scene.eevee.taa_render_samples = 8

    # The scene is saved with NLA tracks muted for clean GLB export.
    # Enable one intentional action per character for the rendered proof.
    active_tracks = {"EMBER_RIG": "EMBER_gesture", "MINT_RIG": "MINT_walk"}
    for rig_name, active_track_name in active_tracks.items():
        rig = bpy.data.objects.get(rig_name)
        if rig is None or rig.animation_data is None:
            raise RuntimeError(f"RENDER_RIG_OR_ANIMATION_MISSING:{rig_name}")
        matches = [track for track in rig.animation_data.nla_tracks if track.name == active_track_name]
        if len(matches) != 1:
            raise RuntimeError(f"RENDER_ACTION_TRACK_MISSING:{rig_name}:{active_track_name}:found={len(matches)}")
        for track in rig.animation_data.nla_tracks:
            track.mute = track.name != active_track_name

    for frame in range(1, 61):
        scene.frame_set(frame)
        # write_still does not expand frame markers in a manually driven loop.
        # Give every render its final, explicit filename to prevent overwrites.
        scene.render.filepath = str(frames / f"frame_{frame:04d}.png")
        bpy.ops.render.render(write_still=True)

    expected_names = [f"frame_{frame:04d}.png" for frame in range(1, 61)]
    rendered_frames = sorted(frames.glob("frame_*.png"))
    actual_names = [path.name for path in rendered_frames]
    if actual_names != expected_names:
        raise RuntimeError(
            f"RENDER_FRAME_SEQUENCE_INVALID:expected={expected_names}:actual={actual_names}"
        )
    empty_frames = [str(path) for path in rendered_frames if path.stat().st_size == 0]
    if empty_frames:
        raise RuntimeError(f"RENDER_EMPTY_FRAME_FILES:{empty_frames}")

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
        "samples": 8,
        "device": "CPU" if args.engine == "CYCLES" else "software/runner OpenGL context",
        "frame_sequence": "frames/frame_%04d.png",
        "rendered_frame_files": len(rendered_frames),
        "active_animation_tracks": active_tracks,
        "blender_version": bpy.app.version_string,
        "ffmpeg_version": subprocess.run([args.ffmpeg, "-version"], check=True, capture_output=True, text=True).stdout.splitlines()[0],
        "ffmpeg_command": command,
        "encoder": "mpeg4",
        "distribution": "test-artifact",
    }
    (out / "render.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    print("BLENDER_RENDER_OK")
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
