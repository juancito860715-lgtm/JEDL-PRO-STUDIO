#!/usr/bin/env python3
import argparse,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from semantic_engine import SemanticEngine
def main():
    p=argparse.ArgumentParser()
    source=p.add_mutually_exclusive_group(required=True)
    source.add_argument("--workbook")
    source.add_argument("--source-json")
    p.add_argument("--output",default="artifacts/semantic-engine-audit.json")
    p.add_argument("--curation", help="Optional reviewed curation manifest to load with --source-json")
    a=p.parse_args()
    if a.curation and not a.source_json:
        p.error("--curation requires --source-json")
    engine=SemanticEngine.from_excel(a.workbook) if a.workbook else SemanticEngine.from_json(a.source_json, curation_path=a.curation)
    report=engine.report()
    Path(a.output).parent.mkdir(parents=True,exist_ok=True)
    Path(a.output).write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("SEMANTIC_ENGINE_OK "+json.dumps(report["audit"],ensure_ascii=False))
    return 1 if report["audit"]["missing_numbers"] else 0
if __name__=="__main__": raise SystemExit(main())
