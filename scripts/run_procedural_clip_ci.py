#!/usr/bin/env python3
"""Run tests, render and independent verification; preserve literal failure evidence."""
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; REPORTS=ROOT/"reports"

def execute(step:str,argv:list[str])->None:
    result=subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,check=False,timeout=300)
    if result.returncode!=0:
        literal=result.stderr.strip() or result.stdout.strip() or f"exit code {result.returncode}"
        failure={"step":step,"error_literal":literal,"cause_verified":"El proceso terminó con código distinto de cero; no se atribuye una causa raíz que la salida no demuestre.","evidence":{"command":argv,"returncode":result.returncode,"stdout":result.stdout,"stderr":result.stderr}}
        REPORTS.mkdir(parents=True,exist_ok=True)
        (REPORTS/"procedural-clip-failure.json").write_text(json.dumps(failure,indent=2)+"\n",encoding="utf-8")
        raise SystemExit(f"{step} failed: {literal}")
    print(result.stdout,end="")

def main()->int:
    REPORTS.mkdir(parents=True,exist_ok=True); failure=REPORTS/"procedural-clip-failure.json"
    if failure.exists(): failure.unlink()
    execute("python-tests",[sys.executable,"scripts/test_procedural_clip.py"])
    execute("render",[sys.executable,"scripts/render_procedural_clip.py","--script","examples/procedural-clip/shots.json","--output","reports/procedural-clip.mp4","--reports-dir","reports"])
    execute("verification",[sys.executable,"scripts/verify_procedural_clip.py"])
    print("PROCEDURAL_CLIP_PIPELINE_OK"); return 0

if __name__=="__main__": raise SystemExit(main())
