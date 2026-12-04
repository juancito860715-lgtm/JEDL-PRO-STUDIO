from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import tempfile
import sys
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from semantic_engine import SemanticEngine, SkillRuntime
from semantic_engine.curation import audit_curation


EXPECTED_SKILLS = [f"SK{index:02d}" for index in range(1, 17)]
AUDIT_DATE = "2000-01-01"


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _fingerprint(value: Any) -> str:
    payload = json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _item_count(value: Any) -> int:
    if isinstance(value, (list, dict)):
        return len(value)
    return 1


def build_audit_report(source_path: str | Path, curation_path: str | Path) -> dict[str, Any]:
    source_file = Path(source_path)
    curation_file = Path(curation_path)
    source_before = _sha256(source_file)
    curation_before = _sha256(curation_file)
    source_data = json.loads(source_file.read_text(encoding="utf-8"))
    curation_data = json.loads(curation_file.read_text(encoding="utf-8"))

    if not source_data.get("entries"):
        raise ValueError("semantic dictionary must contain at least one entry")

    with tempfile.TemporaryDirectory(prefix="semantic-skill-audit-") as directory:
        observations_path = Path(directory) / "observations.json"
        engine = SemanticEngine.from_json(
            source_file,
            curation_path=curation_file,
            observations_path=observations_path,
        )
        runtime = SkillRuntime(engine)
        catalog = runtime.list_skills()
        skill_ids = [item["id"] for item in catalog]
        if skill_ids != EXPECTED_SKILLS:
            raise AssertionError(
                f"registered skill catalog mismatch: expected {EXPECTED_SKILLS}, got {skill_ids}"
            )

        first_entry = engine.entries[0]
        first_number = first_entry["number"]
        first_term = first_entry["term"]
        polysemy = runtime.execute("SK05")
        duplicate_groups = sorted(polysemy.items())
        if duplicate_groups:
            shared_term, shared_numbers = duplicate_groups[0]
            left, right = shared_numbers[:2]
        else:
            shared_term, left, right = None, first_number, first_number

        batch_numbers = list(dict.fromkeys(entry["number"] for entry in engine.entries))[:3]
        results: list[dict[str, Any]] = []

        def record(skill_id: str, value: Any) -> None:
            results.append({
                "skill_id": skill_id,
                "status": "passed",
                "result_type": type(value).__name__,
                "top_level_item_count": _item_count(value),
                "output_sha256": _fingerprint(value),
            })

        value = runtime.execute("SK01", {"number": first_number})
        if not value or any(item["number"] != first_number for item in value):
            raise AssertionError("SK01 did not return the selected number's source meanings")
        record("SK01", value)

        value = runtime.execute("SK02")
        if len(value) != len(source_data["entries"]):
            raise AssertionError("SK02 extraction count differs from the source snapshot")
        record("SK02", value)

        value = runtime.execute("SK03", {"text": f"  {first_term.upper()}  "})
        if value != engine.normalize_term(first_term):
            raise AssertionError("SK03 normalization does not match engine normalization")
        record("SK03", value)

        value = runtime.execute("SK04", {"term": first_term})
        if value is not None and not isinstance(value, str):
            raise AssertionError("SK04 returned an invalid synonym result")
        record("SK04", value)

        value = polysemy
        if not isinstance(value, dict):
            raise AssertionError("SK05 did not return a polysemy mapping")
        record("SK05", value)

        value = runtime.execute("SK06")
        if not isinstance(value, dict):
            raise AssertionError("SK06 did not return a category mapping")
        record("SK06", value)

        value = runtime.execute("SK07")
        if not isinstance(value, list):
            raise AssertionError("SK07 did not return a relation list")
        record("SK07", value)

        value = runtime.execute("SK08", {"number": first_number, "mode": "neighbors"})
        if value.get("number") != first_number or not isinstance(value.get("neighbors"), list):
            raise AssertionError("SK08 neighbor query returned an invalid structure")
        record("SK08", value)

        value = runtime.execute("SK09", {"text": f"Contexto de prueba: {first_term}."})
        if not isinstance(value, list) or not any(item.get("id") == first_entry.get("id") for item in value):
            raise AssertionError("SK09 failed to detect the literal source term")
        record("SK09", value)

        add_result = runtime.execute("SK10", {
            "action": "add",
            "date": AUDIT_DATE,
            "number": first_number,
            "note": "observación sintética aislada para verificar persistencia",
        })
        list_result = runtime.execute("SK10", {
            "action": "list",
            "start": AUDIT_DATE,
            "end": AUDIT_DATE,
        })
        if not add_result.get("saved") or len(list_result) != 1:
            raise AssertionError("SK10 isolated observation add/list round trip failed")
        record("SK10", {"add": add_result, "list": list_result})

        value = runtime.execute("SK11", {"number": first_number})
        if not isinstance(value, str) or first_term not in value:
            raise AssertionError("SK11 narrative does not contain its source meaning")
        record("SK11", value)

        value = runtime.execute("SK12")
        if value.get("entry_count") != len(source_data["entries"]):
            raise AssertionError("SK12 audit entry count differs from source snapshot")
        record("SK12", value)

        value = runtime.execute("SK13", {"query": first_term, "mode": "exact"})
        if not isinstance(value, list) or not any(item.get("id") == first_entry.get("id") for item in value):
            raise AssertionError("SK13 exact search failed to return the source entry")
        record("SK13", value)

        value = runtime.execute("SK14", {"left": left, "right": right})
        if duplicate_groups and not value.get("relation_found"):
            raise AssertionError("SK14 failed to compare a documented exact-match pair")
        record("SK14", value)

        value = runtime.execute("SK15", {"left": left, "right": right})
        if duplicate_groups and not value.get("connected"):
            raise AssertionError("SK15 failed to explain a documented exact-match pair")
        record("SK15", value)

        value = runtime.execute("SK16", {"numbers": batch_numbers})
        if [item["number"] for item in value] != batch_numbers:
            raise AssertionError("SK16 batch result order differs from requested order")
        record("SK16", value)

        engine_audit = runtime.execute("SK12")
        curation_audit = audit_curation(source_data, curation_data)

    source_after = _sha256(source_file)
    curation_after = _sha256(curation_file)
    if source_before != source_after:
        raise AssertionError("source dictionary changed during the audit")
    if curation_before != curation_after:
        raise AssertionError("curation manifest changed during the audit")

    return {
        "schema_version": "1.0.0",
        "audit_type": "descriptive_skill_runtime_execution",
        "scope": "SK01-SK16 execution, data integrity, deterministic outputs and documented provenance only",
        "predictive_evaluation": False,
        "historical_draw_data_loaded": False,
        "source_snapshot": {
            "path": source_file.as_posix(),
            "sha256_before": source_before,
            "sha256_after": source_after,
            "unchanged": True,
            "entry_count": len(source_data["entries"]),
        },
        "curation_manifest": {
            "path": curation_file.as_posix(),
            "sha256_before": curation_before,
            "sha256_after": curation_after,
            "unchanged": True,
            "audit": curation_audit,
        },
        "runtime": {
            "registered_skill_count": len(catalog),
            "executed_skill_count": len(results),
            "passed_skill_count": sum(item["status"] == "passed" for item in results),
            "failed_skill_count": 0,
            "skill_catalog": [
                {
                    "id": item["id"],
                    "name": item["name"],
                    "required_inputs": list(item["required_inputs"]),
                }
                for item in catalog
            ],
            "results": results,
            "engine_audit": engine_audit,
            "first_exact_match_fixture": {
                "term": shared_term,
                "left_number": left,
                "right_number": right,
                "fixture_source": "documented exact-match polysemy" if duplicate_groups else "same-entry fallback",
            },
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a descriptive SK01-SK16 runtime audit.")
    parser.add_argument("--source-json", required=True, type=Path)
    parser.add_argument("--curation-json", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    report = build_audit_report(args.source_json, args.curation_json)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "status": "passed",
        "registered_skill_count": report["runtime"]["registered_skill_count"],
        "executed_skill_count": report["runtime"]["executed_skill_count"],
        "passed_skill_count": report["runtime"]["passed_skill_count"],
        "failed_skill_count": report["runtime"]["failed_skill_count"],
        "source_entries": report["source_snapshot"]["entry_count"],
        "source_unchanged": report["source_snapshot"]["unchanged"],
        "curation_unchanged": report["curation_manifest"]["unchanged"],
        "output": args.output.as_posix(),
    }, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
