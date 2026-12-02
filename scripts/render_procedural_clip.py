#!/usr/bin/env python3
"""Deterministic procedural 2D clip renderer. No external visual assets."""
from __future__ import annotations
import argparse, hashlib, json, math, subprocess, sys
from pathlib import Path
from typing import Any
from jsonschema import Draft202012Validator
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT, TOTAL_FRAMES, SCENE_WIDTH = 1280, 720, 72, 1536

def load_and_validate(script_path: Path) -> dict[str, Any]:
    script = json.loads(script_path.read_text(encoding="utf-8"))
    schema = json.loads(script_path.with_name("shots.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    errors = sorted(Draft202012Validator(schema).iter_errors(script), key=lambda e: list(e.path))
    if errors:
        raise ValueError("Invalid shot script: " + "; ".join(f"{list(e.path)}: {e.message}" for e in errors))
    shots = script["shots"]
    if shots[0]["start_frame"] != 0 or shots[0]["end_frame"] + 1 != shots[1]["start_frame"]:
        raise ValueError("Shots must be contiguous and start at frame 0")
    if shots[-1]["end_frame"] != script["duration_frames"] - 1:
        raise ValueError("Last shot must end at duration_frames - 1")
    if script["camera_pan"]["start_frame"] > script["camera_pan"]["end_frame"]:
        raise ValueError("camera_pan start_frame must be <= end_frame")
    return script

def smoothstep(value: float) -> float:
    t = max(0.0, min(1.0, value))
    return t*t*(3.0-2.0*t)

def font(size: int, bold: bool=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for path in (Path("/usr/share/fonts/truetype/dejavu")/name, Path("/usr/share/fonts/truetype/liberation2")/("LiberationSans-Bold.ttf" if bold else "LiberationSans-Regular.ttf")):
        if path.is_file(): return ImageFont.truetype(str(path), size=size)
    return ImageFont.load_default()

def box(a: tuple[int,int], b: tuple[int,int]) -> tuple[int,int,int,int]:
    return (a[0], a[1], b[0], b[1])

def arm_pose(frame_index: int, bpm: int, seed: int) -> float:
    phase = (frame_index / 24.0 * bpm / 60.0) * (2.0*math.pi) + (seed % 997)/997.0
    return -0.92 + 0.52*math.sin(phase)

def draw_background(canvas: Image.Image, seed: int) -> None:
    d=ImageDraw.Draw(canvas); w,h=canvas.size
    top=(12,18,38); bottom=(55,31,62)
    for y in range(h):
        t=y/max(1,h-1); c=tuple(int(top[i]*(1-t)+bottom[i]*t) for i in range(3))
        d.line((0,y,w,y),fill=c)
    glow=Image.new("RGBA",canvas.size,(0,0,0,0)); gd=ImageDraw.Draw(glow)
    gd.ellipse((int(w*.32),35,int(w*.88),625),fill=(255,133,90,30))
    canvas.paste(glow,(0,0),glow)
    d=ImageDraw.Draw(canvas); d.rectangle((0,566,w,h),fill=(15,17,31))
    for x in range(0,w,96): d.line((x,566,x-130,h),fill=(43,42,62),width=2)
    for i in range(24):
        x=(i*173+seed*7)%w; y=60+((i*83+seed)%420)
        d.ellipse((x,y,x+3,y+3),fill=(196,158,154))

def draw_drummer(canvas: Image.Image, frame_index: int, bpm: int, seed: int, close: bool) -> None:
    d=ImageDraw.Draw(canvas); scale=1.32 if close else 1.0; ox=-130 if close else 0
    def pt(x,y): return (int(ox+x*scale),int(y*scale))
    d.ellipse(box(pt(560,552),pt(1135,620)),fill=(5,8,20))
    cx,cy=pt(1000,510)
    d.ellipse((cx-int(125*scale),cy-int(34*scale),cx+int(125*scale),cy+int(34*scale)),fill=(181,103,78),outline=(245,190,147),width=5)
    d.rectangle((cx-int(125*scale),cy,cx+int(125*scale),cy+int(90*scale)),fill=(91,49,61),outline=(224,158,125),width=4)
    d.ellipse((cx-int(125*scale),cy+int(60*scale),cx+int(125*scale),cy+int(112*scale)),fill=(44,31,49),outline=(190,126,110),width=4)
    for x in (-92,-30,30,92):
        d.line((cx+int(x*scale),cy+int(10*scale),cx+int(x*scale),cy+int(88*scale)),fill=(224,166,130),width=3)
    head=pt(720,174); r=int(55*scale)
    d.ellipse((head[0]-r,head[1]-r,head[0]+r,head[1]+r),fill=(207,151,120),outline=(247,203,165),width=4)
    d.arc((head[0]-r+12,head[1]-r+14,head[0]+r-12,head[1]+r-5),190,340,fill=(76,44,49),width=9)
    d.ellipse((head[0]+int(12*scale),head[1]-int(8*scale),head[0]+int(21*scale),head[1]+int(1*scale)),fill=(25,24,37))
    d.polygon([pt(650,246),pt(790,246),pt(850,455),pt(610,455)],fill=(45,83,105),outline=(117,171,181))
    d.line((pt(650,270),pt(605,420),pt(670,510)),fill=(207,151,120),width=int(30*scale),joint="curve")
    angle=arm_pose(frame_index,bpm,seed)
    shoulder=pt(805,285); elbow=pt(870+15*math.sin(angle),330+35*math.cos(angle)); hand=pt(930+35*math.cos(angle),400+55*math.sin(angle))
    d.line((shoulder,elbow,hand),fill=(222,164,130),width=int(31*scale),joint="curve")
    d.ellipse((hand[0]-int(15*scale),hand[1]-int(15*scale),hand[0]+int(15*scale),hand[1]+int(15*scale)),fill=(235,185,148))
    stick_angle=angle-0.95; end=(hand[0]+int(math.cos(stick_angle)*180*scale),hand[1]+int(math.sin(stick_angle)*180*scale))
    d.line((hand,end),fill=(238,207,158),width=max(3,int(7*scale)))
    d.ellipse((end[0]-4,end[1]-4,end[0]+4,end[1]+4),fill=(255,229,184))
    d.line((pt(1090,380),pt(1090,545)),fill=(181,185,196),width=4)
    d.ellipse(box(pt(1000,365),pt(1180,394)),fill=(191,153,85),outline=(246,208,137),width=4)
    d.ellipse(box(pt(1075,372),pt(1105,385)),fill=(242,208,137))

def render_frame_image(frame_index: int, script: dict[str,Any]) -> Image.Image:
    if not isinstance(frame_index,int) or isinstance(frame_index,bool) or not 0<=frame_index<script["duration_frames"]:
        raise IndexError(f"frame index out of range: {frame_index}")
    shot=next((s for s in script["shots"] if s["start_frame"]<=frame_index<=s["end_frame"]),None)
    if shot is None: raise ValueError(f"No shot covers frame {frame_index}")
    scene=Image.new("RGB",(SCENE_WIDTH,HEIGHT),(12,18,38)); draw_background(scene,script["seed"])
    draw_drummer(scene,frame_index,script["arm_bpm"],script["seed"],shot["framing"]=="medium")
    offset=0; pan=script["camera_pan"]
    if shot["id"]==script["shots"][0]["id"] and pan["start_frame"]<=frame_index<=pan["end_frame"]:
        span=max(1,pan["end_frame"]-pan["start_frame"])
        t=smoothstep((frame_index-pan["start_frame"])/span)
        offset=round(pan["start_offset_px"]+(pan["end_offset_px"]-pan["start_offset_px"])*t)
    frame=scene.crop((offset,0,offset+WIDTH,HEIGHT))
    overlay=Image.new("RGBA",frame.size,(0,0,0,0)); od=ImageDraw.Draw(overlay)
    od.rectangle((0,0,WIDTH,76),fill=(7,11,24,150))
    od.text((58,25),"JEDL  /  PROCEDURAL STUDY",font=font(22,True),fill=(224,211,200,235))
    od.text((WIDTH-270,25),f"{frame_index+1:02d} / {TOTAL_FRAMES}",font=font(20),fill=(224,211,200,220))
    od.rounded_rectangle((74,602,WIDTH-74,684),radius=18,fill=(7,10,22,205),outline=(224,161,128,170),width=2)
    subtitle=shot["subtitle"]; sf=font(26,True); tw=od.textbbox((0,0),subtitle,font=sf)[2]
    od.text(((WIDTH-tw)//2,626),subtitle,font=sf,fill=(255,242,226,255))
    return Image.alpha_composite(frame.convert("RGBA"),overlay).convert("RGB")

def render_frame_rgb(frame_index: int, script: dict[str,Any]) -> bytes:
    return render_frame_image(frame_index,script).tobytes()

def determinism_table(script: dict[str,Any]) -> list[dict[str,Any]]:
    indices=sorted({round(i*(script["duration_frames"]-1)/9) for i in range(10)})
    forward={i:hashlib.sha256(render_frame_rgb(i,script)).hexdigest() for i in indices}
    reverse={i:hashlib.sha256(render_frame_rgb(i,script)).hexdigest() for i in reversed(indices)}
    return [{"frame":i,"sha256_forward":forward[i],"sha256_reverse":reverse[i],"match":forward[i]==reverse[i]} for i in indices]

def create_contact_sheet(script: dict[str,Any], destination: Path) -> None:
    indices=[0,8,17,26,35,36,44,53,62,71]; tw,th=384,216
    sheet=Image.new("RGB",(tw*2,th*5),(12,16,30))
    for n,index in enumerate(indices):
        sheet.paste(render_frame_image(index,script).resize((tw,th),Image.Resampling.LANCZOS),((n%2)*tw,(n//2)*th))
    destination.parent.mkdir(parents=True,exist_ok=True); sheet.save(destination,format="PNG",optimize=True)

def render_video(script_path: Path, output_path: Path, reports_dir: Path) -> None:
    script=load_and_validate(script_path); output_path.parent.mkdir(parents=True,exist_ok=True); reports_dir.mkdir(parents=True,exist_ok=True)
    argv=["ffmpeg","-hide_banner","-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{script['width']}x{script['height']}","-r",f"{script['fps_num']}/{script['fps_den']}","-i","-","-an","-c:v","mpeg4","-q:v","3","-pix_fmt","yuv420p","-movflags","+faststart",str(output_path)]
    process=subprocess.Popen(argv,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    try:
        assert process.stdin is not None
        for index in range(script["duration_frames"]): process.stdin.write(render_frame_rgb(index,script))
        process.stdin.close()
        stderr=process.stderr.read().decode("utf-8",errors="replace") if process.stderr else ""
        stdout=process.stdout.read().decode("utf-8",errors="replace") if process.stdout else ""
        code=process.wait(timeout=120)
    except Exception:
        process.kill(); process.wait(); raise
    if code!=0: raise RuntimeError(f"FFmpeg render failed (exit {code}): {stderr or stdout}")
    table=determinism_table(script)
    if not all(row["match"] for row in table): raise RuntimeError("Determinism hash mismatch between forward and reverse frame evaluation")
    (reports_dir/"procedural-clip-determinism.json").write_text(json.dumps({"sample_count":len(table),"all_match":True,"hashes":table},indent=2)+"\n",encoding="utf-8")
    create_contact_sheet(script,reports_dir/"procedural-clip-contact-sheet.png")
    (reports_dir/"procedural-clip-render-report.json").write_text(json.dumps({"frames_written":script["duration_frames"],"frame_size":[script["width"],script["height"]],"fps":f"{script['fps_num']}/{script['fps_den']}","encoder":"mpeg4","ffmpeg_argv":argv,"stdout":stdout,"stderr":stderr},indent=2)+"\n",encoding="utf-8")

def main() -> int:
    parser=argparse.ArgumentParser()
    parser.add_argument("--script",type=Path,default=ROOT/"examples/procedural-clip/shots.json")
    parser.add_argument("--output",type=Path,default=ROOT/"reports/procedural-clip.mp4")
    parser.add_argument("--reports-dir",type=Path,default=ROOT/"reports")
    args=parser.parse_args()
    try:
        render_video(args.script,args.output,args.reports_dir)
        print(f"PROCEDURAL_RENDER_OK frames={TOTAL_FRAMES} size={WIDTH}x{HEIGHT} fps=24/1")
        return 0
    except Exception as exc:
        print(f"PROCEDURAL_RENDER_ERROR: {exc}",file=sys.stderr); return 1

if __name__=="__main__": raise SystemExit(main())
