from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import tempfile
from typing import Any

from semantic_engine import SemanticEngine, SkillRuntime
from semantic_engine.curation import audit_curation


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fingerprint(value: Any) -> str:
    payload = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def run_baseline_skills(source_path: Path) -> dict[str, Any]:
    engine = SemanticEngine.from_json(source_path)
    runtime = SkillRuntime(engine)
    catalog = runtime.list_skills()
    expected = [f"SK{i:02d}" for i in range(1, 17)]
    actual = [item["id"] for item in catalog]
    if actual != expected:
        raise AssertionError(f"SkillRuntime catalog mismatch: {actual}")

    payloads = {
        "SK01": {"number": "01"},
        "SK02": {},
        "SK03": {"text": "  CABALLO  "},
        "SK04": {"term": "caballo"},
        "SK05": {},
        "SK06": {},
        "SK07": {},
        "SK08": {"number": "01", "mode": "neighbors"},
        "SK09": {"text": "caballo"},
        "SK10": {"action": "list", "start": "2000-01-01", "end": "2000-01-01"},
        "SK11": {"number": "01"},
        "SK12": {},
        "SK13": {"query": "caballo", "mode": "exact"},
        "SK14": {"left": "01", "right": "02"},
        "SK15": {"left": "01", "right": "02"},
        "SK16": {"numbers": ["01", "02"]},
    }
    results = []
    for skill_id in expected:
        value = runtime.execute(skill_id, payloads[skill_id])
        results.append({
            "skill_id": skill_id,
            "status": "passed",
            "output_type": type(value).__name__,
            "output_sha256": fingerprint(value),
        })
    return {
        "registered": len(catalog),
        "executed": len(results),
        "passed": len(results),
        "failed": 0,
        "results": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-json", type=Path, required=True)
    parser.add_argument("--curation-json", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    source_before = sha256_file(args.source_json)
    curation_before = sha256_file(args.curation_json)
    source = json.loads(args.source_json.read_text(encoding="utf-8"))
    curation = json.loads(args.curation_json.read_text(encoding="utf-8"))

    baseline = run_baseline_skills(args.source_json)

    try:
        curation_audit = audit_curation(source, curation)
        validator = {"status": "passed", "summary": curation_audit, "error": None}
    except Exception as exc:
        validator = {
            "status": "blocked",
            "summary": None,
            "error_type": type(exc).__name__,
            "error": str(exc),
        }

    try:
        with tempfile.TemporaryDirectory(prefix="jedl-current-curation-") as directory:
            SemanticEngine.from_json(
                args.source_json,
                curation_path=args.curation_json,
                observations_path=Path(directory) / "observations.json",
            )
        engine_load = {"status": "passed", "error": None}
    except Exception as exc:
        engine_load = {
            "status": "blocked",
            "error_type": type(exc).__name__,
            "error": str(exc),
        }

    source_after = sha256_file(args.source_json)
    curation_after = sha256_file(args.curation_json)
    if source_before != source_after:
        raise AssertionError("source.json changed during compatibility audit")
    if curation_before != curation_after:
        raise AssertionError("curation.json changed during compatibility audit")

    report = {
        "schema_version": "1.0.0",
        "audit_name": "Current enriched curation compatibility with existing SemanticEngine",
        "source": {
            "path": args.source_json.as_posix(),
            "entry_count": len(source.get("entries", [])),
            "sha256_before": source_before,
            "sha256_after": source_after,
            "unchanged": True,
        },
        "curation": {
            "path": args.curation_json.as_posix(),
            "category_records": len(curation.get("categories", [])),
            "synonym_groups": len(curation.get("synonym_groups", [])),
            "relation_records": len(curation.get("relations", [])),
            "sha256_before": curation_before,
            "sha256_after": curation_after,
            "unchanged": True,
        },
        "existing_engine_baseline_without_curation": baseline,
        "current_curation_validation": validator,
        "current_curation_engine_load": engine_load,
        "interpretation": (
            "A successful baseline proves the existing 16 handlers run against source.json alone. "
            "It does not prove integration of the enriched curation when validator or loader is blocked."
        ),
        "no_source_or_curation_mutation": True,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "skills_passed": baseline["passed"],
        "curation_validator": validator["status"],
        "engine_curation_load": engine_load["status"],
        "source_unchanged": True,
        "curation_unchanged": True,
        "report": args.output.as_posix(),
    }, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
