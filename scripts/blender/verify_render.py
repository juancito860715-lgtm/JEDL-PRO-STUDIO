#!/usr/bin/env python3
"""Independent MP4 probe and full decode verification."""
from __future__ import annotations
import argparse
import hashlib
import json
import pathlib
import subprocess
import sys


def run(argv):
    result = subprocess.run(argv, check=False, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(f"COMMAND_FAILED:{argv!r}:exit={result.returncode}:stderr={result.stderr}")
    return result.stdout, result.stderr


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mp4", type=pathlib.Path)
    parser.add_argument("--report", type=pathlib.Path, required=True)
    parser.add_argument("--ffprobe", default="ffprobe")
    parser.add_argument("--ffmpeg", default="ffmpeg")
    args = parser.parse_args()
    try:
        probe_argv = [args.ffprobe, "-v", "error", "-count_frames", "-select_streams", "v:0",
                      "-show_entries", "stream=codec_name,width,height,r_frame_rate,nb_read_frames",
                      "-show_entries", "format=duration", "-of", "json", str(args.mp4)]
        probe_text, probe_stderr = run(probe_argv)
        probe = json.loads(probe_text)
        streams = probe.get("streams", [])
        if len(streams) != 1:
            raise ValueError(f"EXPECTED_ONE_VIDEO_STREAM:found={len(streams)}")
        stream = streams[0]
        duration = float(probe.get("format", {}).get("duration", 0.0))
        checks = {
            "resolution": stream.get("width") == 1280 and stream.get("height") == 720,
            "fps": stream.get("r_frame_rate") == "30/1",
            "frames": int(stream.get("nb_read_frames", 0)) == 60,
            "duration_seconds": abs(duration - 2.0) <= (1 / 30),
            "codec": stream.get("codec_name") == "mpeg4",
        }
        if not all(checks.values()):
            raise ValueError(f"VIDEO_CRITERIA_FAILED:{checks}:stream={stream}")
        decode_argv = [args.ffmpeg, "-xerror", "-v", "error", "-i", str(args.mp4), "-f", "null", "-"]
        _, decode_stderr = run(decode_argv)
        if decode_stderr.strip():
            raise ValueError(f"DECODE_STDERR_NOT_EMPTY:{decode_stderr}")
        raw = args.mp4.read_bytes()
        report = {
            "status": "passed",
            "file": str(args.mp4),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "ffprobe_command": probe_argv,
            "ffprobe_stderr": probe_stderr,
            "ffprobe": probe,
            "criteria": checks,
            "decode_scan": {"command": decode_argv, "stderr": decode_stderr, "status": "passed"},
            "distribution": "test-artifact-not-approved-for-product-distribution",
        }
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
        print(json.dumps(report, indent=2))
        return 0
    except Exception as exc:
        print(f"VIDEO_VERIFICATION_FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
