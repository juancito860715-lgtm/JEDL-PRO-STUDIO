#!/usr/bin/env python3
import argparse,json
from pathlib import Path
from semantic_engine import SemanticEngine
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--workbook",required=True)
    p.add_argument("--output",default="artifacts/semantic-engine-audit.json")
    a=p.parse_args(); engine=SemanticEngine.from_excel(a.workbook); report=engine.report()
    Path(a.output).parent.mkdir(parents=True,exist_ok=True)
    Path(a.output).write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\\n",encoding="utf-8")
    print("SEMANTIC_ENGINE_OK "+json.dumps(report["audit"],ensure_ascii=False))
    return 1 if report["audit"]["missing_numbers"] else 0
if __name__=="__main__": raise SystemExit(main())
