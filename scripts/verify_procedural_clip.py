#!/usr/bin/env python3
"""Independent ffprobe and full decode verification for the procedural clip."""
from __future__ import annotations
import hashlib, json, os, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
VIDEO=ROOT/"reports/procedural-clip.mp4"; REPORTS=ROOT/"reports"
EXPECTED={"width":1280,"height":720,"fps":"24/1","frames":72,"duration":3.0}

def run(argv:list[str])->subprocess.CompletedProcess[str]:
    return subprocess.run(argv,capture_output=True,text=True,check=False,timeout=120)

def verify(video:Path=VIDEO)->dict:
    REPORTS.mkdir(parents=True,exist_ok=True)
    probe_argv=["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(video)]
    probe=run(probe_argv)
    if probe.returncode!=0: raise RuntimeError(f"ffprobe failed ({probe.returncode}): {probe.stderr}")
    data=json.loads(probe.stdout)
    (REPORTS/"procedural-clip-ffprobe.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    streams=[s for s in data.get("streams",[]) if s.get("codec_type")=="video"]
    if len(streams)!=1: raise ValueError(f"expected exactly one video stream, found {len(streams)}")
    stream=streams[0]
    checks={"width":int(stream.get("width",-1))==EXPECTED["width"],"height":int(stream.get("height",-1))==EXPECTED["height"],"fps":stream.get("avg_frame_rate")==EXPECTED["fps"],"frames":int(stream.get("nb_frames",-1))==EXPECTED["frames"],"duration":abs(float(data.get("format",{}).get("duration",-1))-EXPECTED["duration"])<0.001,"codec":stream.get("codec_name")=="mpeg4"}
    if not all(checks.values()): raise ValueError(f"ffprobe acceptance checks failed: {checks}")
    scan_argv=["ffmpeg","-xerror","-v","error","-i",str(video),"-f","null","-"]
    scan=run(scan_argv); scan_data={"command":scan_argv,"returncode":scan.returncode,"stderr":scan.stderr,"stderr_empty":scan.stderr=="","stdout":scan.stdout,"passed":scan.returncode==0 and scan.stderr==""}
    (REPORTS/"procedural-clip-decode-scan.json").write_text(json.dumps(scan_data,indent=2)+"\n",encoding="utf-8")
    if not scan_data["passed"]: raise RuntimeError(f"decode scan failed (exit {scan.returncode}): stderr={scan.stderr!r}")
    digest=hashlib.sha256(video.read_bytes()).hexdigest()
    from PIL import __version__ as pillow_version
    ffmpeg_build=run(["ffmpeg","-buildconf"]); enc=run(["ffmpeg","-encoders"])
    buildconf=ffmpeg_build.stdout+ffmpeg_build.stderr; encoders=enc.stdout+enc.stderr
    libx264="--enable-libx264" in buildconf or "libx264" in encoders
    render_report=json.loads((REPORTS/"procedural-clip-render-report.json").read_text(encoding="utf-8"))
    manifest={"schema_version":"1.0.0","artifact":"reports/procedural-clip.mp4","sha256":digest,"duration_seconds":EXPECTED["duration"],"resolution":[EXPECTED["width"],EXPECTED["height"]],"fps":EXPECTED["fps"],"frames":EXPECTED["frames"],"codec":stream.get("codec_name"),"encoder_command":render_report["ffmpeg_argv"],"tools":{"python":sys.version.split()[0],"pillow":pillow_version,"ffmpeg":run(["ffmpeg","-version"]).stdout.splitlines()[0],"ffprobe":run(["ffprobe","-version"]).stdout.splitlines()[0]},"github":{"run_id":os.environ.get("GITHUB_RUN_ID"),"commit_sha":os.environ.get("GIT_COMMIT_SHA") or os.environ.get("GITHUB_SHA")},"libx264_detected_in_runner_ffmpeg":libx264,"distributable":not libx264,"distribution_note":"FFmpeg runner includes libx264; this render used mpeg4, but CI artifact is classified as test-only/non-distributable." if libx264 else "No libx264 detected in runner FFmpeg; render used mpeg4.","limitations":["sin audio","sin GLB","sin PlayCanvas","sin prueba en dispositivo"],"qa":{"ffprobe_checks":checks,"decode_scan":scan_data["passed"],"determinism_report":"reports/procedural-clip-determinism.json","contact_sheet":"reports/procedural-clip-contact-sheet.png"}}
    (REPORTS/"procedural-clip-manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    print("PROCEDURAL_VERIFY_OK "+json.dumps({"sha256":digest,"checks":checks,"decode_scan":scan_data["passed"]}))
    return manifest

if __name__=="__main__":
    try: verify()
    except Exception as exc:
        print(f"PROCEDURAL_VERIFY_ERROR: {exc}",file=sys.stderr); raise SystemExit(1)
