#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from semantic_engine.curation import audit_files


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate provenance-first semantic curation records.")
    parser.add_argument("--source", default="data/semantic-dictionary/source.json")
    parser.add_argument("--curation", default="data/semantic-dictionary/curation.json")
    parser.add_argument("--output", default="artifacts/semantic-curation-audit.json")
    args = parser.parse_args()
    report = audit_files(args.source, args.curation)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("SEMANTIC_CURATION_OK " + json.dumps(report, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
