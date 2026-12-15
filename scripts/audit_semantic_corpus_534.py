from __future__ import annotations

import argparse
import hashlib
import json
from itertools import combinations
from pathlib import Path
import sys
import tempfile
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from semantic_engine import SemanticEngine, SkillRuntime
from semantic_engine.curation import audit_curation, is_automatic_reference_candidate

EXPECTED_SKILLS = [f"SK{i:02d}" for i in range(1, 17)]
EXPECTED_CURATION_ASSIGNMENTS = 534


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fingerprint(value: Any) -> str:
    payload = json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def build_audit_report(source_path: str | Path, curation_path: str | Path) -> dict[str, Any]:
    source_file = Path(source_path)
    curation_file = Path(curation_path)
    source_hash_before = sha256_file(source_file)
    curation_hash_before = sha256_file(curation_file)
    source = json.loads(source_file.read_text(encoding="utf-8"))
    curation = json.loads(curation_file.read_text(encoding="utf-8"))

    if len(curation.get("categories", [])) != EXPECTED_CURATION_ASSIGNMENTS:
        raise AssertionError(
            f"expected {EXPECTED_CURATION_ASSIGNMENTS} category records, "
            f"found {len(curation.get('categories', []))}"
        )

    curation_audit = audit_curation(source, curation)
    if curation_audit["approved_category_assignments"] != EXPECTED_CURATION_ASSIGNMENTS:
        raise AssertionError("curation validator did not account for all 534 assignments")
    if curation_audit["entries_with_categories"] != len(source["entries"]):
        raise AssertionError("not every source entry has at least one curated category")
    if curation_audit["entries_without_categories"] != 0:
        raise AssertionError("source entries remain without curated categories")

    with tempfile.TemporaryDirectory(prefix="jedl-semantic-534-") as temp_dir:
        observations_path = Path(temp_dir) / "observations" / "audit.json"
        engine = SemanticEngine.from_json(
            source_file, curation_path=curation_file, observations_path=observations_path
        )
        runtime = SkillRuntime(engine)
        catalog = runtime.list_skills()
        skill_ids = [skill["id"] for skill in catalog]
        if skill_ids != EXPECTED_SKILLS:
            raise AssertionError(f"expected SK01-SK16, received {skill_ids}")

        entries = source["entries"]
        numbers = [f"{number:02d}" for number in range(100)]
        entries_by_number = {
            number: [entry for entry in entries if str(entry["number"]).zfill(2) == number]
            for number in numbers
        }
        entries_by_id = {entry["id"]: entry for entry in entries}
        if len(entries_by_id) != len(entries):
            raise AssertionError("source IDs are not unique")

        # Verify every one of the 534 reviewed category assignments reaches its source entry.
        for assignment in curation["categories"]:
            source_entry = entries_by_id.get(assignment["entry_id"])
            if source_entry is None:
                raise AssertionError(f"unknown curation entry ID: {assignment['entry_id']}")
            engine_entry = next(
                item for item in engine.entries if item.get("id") == assignment["entry_id"]
            )
            if assignment["category"] not in engine_entry.get("curated_categories", []):
                raise AssertionError(f"curation assignment not loaded: {assignment['id']}")
        assignment_count = len(curation["categories"])

        skill_results: list[dict[str, Any]] = []

        def record(skill_id: str, tested_items: int, output: Any) -> None:
            skill_results.append({
                "skill_id": skill_id,
                "status": "passed",
                "tested_items": tested_items,
                "output_sha256": fingerprint(output),
            })

        # SK01: every number, including empty numbers.
        output = {}
        for number in numbers:
            result = runtime.execute("SK01", {"number": number})
            expected_ids = [entry["id"] for entry in entries_by_number[number]]
            if [item.get("id") for item in result] != expected_ids:
                raise AssertionError(f"SK01 source lookup mismatch for {number}")
            output[number] = result
        record("SK01", 100, output)

        # SK02: lossless extraction of the complete source corpus.
        result = runtime.execute("SK02")
        if [item.get("id") for item in result] != [item["id"] for item in entries]:
            raise AssertionError("SK02 did not preserve all source entries and order")
        record("SK02", len(entries), result)

        # SK03: normalization of every source term.
        result = [
            runtime.execute("SK03", {"text": entry["term"]})
            for entry in entries
        ]
        expected = [engine.normalize_term(entry["term"]) for entry in entries]
        if result != expected:
            raise AssertionError("SK03 normalization mismatch in full source corpus")
        record("SK03", len(entries), result)

        # SK04: only author-reviewed synonym groups are active; WordNet-Auto remains candidate-only.
        active_synonym_groups = [
            group for group in curation["synonym_groups"]
            if not is_automatic_reference_candidate(group)
        ]
        synonym_inputs = [
            term for group in active_synonym_groups
            for term in [group["canonical"], *group["variants"]]
        ]
        if synonym_inputs:
            result = [runtime.execute("SK04", {"term": term}) for term in synonym_inputs]
            expected = [
                engine.normalize_term(group["canonical"])
                for group in active_synonym_groups
                for _ in [group["canonical"], *group["variants"]]
            ]
            if result != expected:
                raise AssertionError("SK04 author-reviewed synonym resolution mismatch")
            record("SK04", len(synonym_inputs), result)
        else:
            candidate_inputs = [
                term for group in curation["synonym_groups"]
                if is_automatic_reference_candidate(group)
                for term in [group["canonical"], *group["variants"]]
            ]
            result = [runtime.execute("SK04", {"term": term}) for term in candidate_inputs]
            if any(item is not None for item in result):
                raise AssertionError("SK04 loaded automatic WordNet candidates as curated synonyms")
            record("SK04", len(candidate_inputs), result)

        # SK05: full-corpus exact polysemy.
        result = runtime.execute("SK05")
        if result != engine.polysemy():
            raise AssertionError("SK05 polysemy output differs from the engine index")
        record("SK05", len(result), result)

        # SK06: every curated category is reflected in the classification index.
        result = runtime.execute("SK06")
        expected_categories: dict[str, set[str]] = {}
        for entry in engine.entries:
            for category in entry.get("curated_categories", []):
                expected_categories.setdefault(category, set()).add(entry["number"])
        expected = {key: sorted(value) for key, value in sorted(expected_categories.items())}
        if result != expected:
            raise AssertionError("SK06 classification index mismatch")
        record("SK06", assignment_count, result)

        # SK07: only author-reviewed, source-entry-linked relations are active.
        result = runtime.execute("SK07")
        if not isinstance(result, list):
            raise AssertionError("SK07 must return a relation list")
        active_relations = [
            relation for relation in curation["relations"]
            if not is_automatic_reference_candidate(relation)
        ]
        for relation in active_relations:
            if not any(
                item.get("source") == "curated"
                and item.get("entry_ids") == [
                    relation["subject_entry_id"], relation["object_entry_id"]
                ]
                and item.get("type") == relation["predicate"]
                for item in result
            ):
                raise AssertionError(f"SK07 omitted author-reviewed relation {relation['id']}")
        if len(engine.curated_relations) != len(active_relations):
            raise AssertionError("SK07 loaded automatic reference candidates as curated relations")
        record("SK07", len(result), result)

        # SK08: neighbor and connected-component queries for all 100 nodes.
        output = {}
        for number in numbers:
            neighbors = runtime.execute("SK08", {"number": number, "mode": "neighbors"})
            component = runtime.execute("SK08", {"number": number, "mode": "component"})
            if neighbors.get("number") != number or component.get("number") != number:
                raise AssertionError(f"SK08 node identity mismatch for {number}")
            if number not in component.get("component", []):
                raise AssertionError(f"SK08 component omits its own node {number}")
            if not set(neighbors.get("neighbors", [])).issubset(set(numbers)):
                raise AssertionError(f"SK08 emitted an invalid neighbor for {number}")
            output[number] = {"neighbors": neighbors, "component": component}
        record("SK08", 200, output)

        # SK09: every source term must be discoverable in its own literal context.
        output = []
        for entry in entries:
            hits = runtime.execute("SK09", {"text": f"Contexto de auditoría: {entry['term']}."})
            if not any(hit.get("id") == entry["id"] for hit in hits):
                raise AssertionError(f"SK09 missed source entry {entry['id']}")
            output.append({"entry_id": entry["id"], "hit_count": len(hits)})
        record("SK09", len(entries), output)

        # SK10: isolated temporal round-trip for all 100 numeric values.
        for number in numbers:
            runtime.execute("SK10", {
                "action": "add", "date": "2000-01-01", "number": number,
                "note": f"synthetic-ci-observation-{number}",
            })
        result = runtime.execute("SK10", {
            "action": "list", "start": "2000-01-01", "end": "2000-01-01"
        })
        if len(result) != 100 or [item["number"] for item in result] != numbers:
            raise AssertionError("SK10 temporal store failed the 100-number round trip")
        record("SK10", 100, result)

        # SK11: descriptive narrative for all 100 numbers.
        output = {}
        for number in numbers:
            narrative = runtime.execute("SK11", {"number": number})
            expected_terms = [entry["term"] for entry in entries_by_number[number]]
            if any(term not in narrative for term in expected_terms):
                raise AssertionError(f"SK11 omitted a source term for {number}")
            output[number] = narrative
        record("SK11", 100, output)

        # SK12: aggregate audit must reconcile to source and curation counts.
        result = runtime.execute("SK12")
        if result["entry_count"] != len(entries):
            raise AssertionError("SK12 source entry count mismatch")
        if result["curated_category_assignments"] != EXPECTED_CURATION_ASSIGNMENTS:
            raise AssertionError("SK12 did not count all 534 category assignments")
        if result["empty_categories"] != 0:
            raise AssertionError("SK12 reports source entries without categories")
        record("SK12", len(entries) + assignment_count, result)

        # SK13: exact search of every distinct normalized source term.
        unique_terms = sorted({engine.normalize_term(entry["term"]) for entry in entries})
        output = {}
        for term in unique_terms:
            hits = runtime.execute("SK13", {"query": term, "mode": "exact"})
            expected_ids = sorted(
                entry["id"] for entry in entries
                if engine.normalize_term(entry["term"]) == term
            )
            if sorted(item["id"] for item in hits) != expected_ids:
                raise AssertionError(f"SK13 exact search mismatch for {term}")
            output[term] = hits
        record("SK13", len(unique_terms), output)

        # SK14 and SK15: compare and explain every unordered pair of 00-99.
        compare_output = []
        explain_output = []
        relation_pairs = {
            frozenset(item["numbers"]) for item in engine.relations
        }
        for left, right in combinations(numbers, 2):
            compared = runtime.execute("SK14", {"left": left, "right": right})
            left_terms = {item["normalized"] for item in engine.meanings(left)}
            right_terms = {item["normalized"] for item in engine.meanings(right)}
            left_synonyms = {
                engine.canonical_synonym(item["term"])
                for item in engine.meanings(left)
                if engine.canonical_synonym(item["term"])
            }
            right_synonyms = {
                engine.canonical_synonym(item["term"])
                for item in engine.meanings(right)
                if engine.canonical_synonym(item["term"])
            }
            expected_relation = bool(
                left_terms.intersection(right_terms)
                or left_synonyms.intersection(right_synonyms)
            )
            if compared.get("relation_found") != expected_relation:
                raise AssertionError(f"SK14 pairwise comparison mismatch: {left}/{right}")
            compare_output.append({
                "pair": [left, right],
                "relation_found": compared["relation_found"],
            })

            explained = runtime.execute("SK15", {"left": left, "right": right})
            expected_connected = frozenset((left, right)) in relation_pairs
            if explained.get("connected") != expected_connected:
                raise AssertionError(f"SK15 relation explanation mismatch: {left}/{right}")
            explain_output.append({
                "pair": [left, right],
                "connected": explained["connected"],
                "evidence_count": len(explained.get("evidence", [])),
            })
        pair_count = len(compare_output)
        record("SK14", pair_count, compare_output)
        record("SK15", pair_count, explain_output)

        # SK16: all 100 dictionary numbers in one batch.
        result = runtime.execute("SK16", {"numbers": numbers})
        if [item["number"] for item in result] != numbers:
            raise AssertionError("SK16 did not preserve all 100 requested numbers")
        if sum(len(item["meanings"]) for item in result) != len(entries):
            raise AssertionError("SK16 batch does not account for all source entries")
        record("SK16", 100, result)

        engine_audit = runtime.execute("SK12")

    source_hash_after = sha256_file(source_file)
    curation_hash_after = sha256_file(curation_file)
    if source_hash_before != source_hash_after:
        raise AssertionError("source.json changed during the audit")
    if curation_hash_before != curation_hash_after:
        raise AssertionError("curation.json changed during the audit")

    return {
        "schema_version": "1.0.0",
        "audit_type": "full_corpus_descriptive_runtime",
        "scope": "534 curator-reviewed category assignments, 176 automatic synonym candidates, 1439 automatic relation candidates, 443 source entries, 100 numbers, SK01-SK16",
        "predictive_evaluation": False,
        "historical_draw_data_loaded": False,
        "source": {
            "path": source_file.as_posix(),
            "entry_count": len(entries),
            "number_count": 100,
            "sha256_before": source_hash_before,
            "sha256_after": source_hash_after,
            "unchanged": True,
        },
        "curation": {
            "path": curation_file.as_posix(),
            "category_assignments": assignment_count,
            "unique_entries_classified": curation_audit["entries_with_categories"],
            "unclassified_entries": curation_audit["entries_without_categories"],
            "category_count": len(engine_audit.get("classifications", {})) if "classifications" in engine_audit else len(runtime.execute("SK06")),
            "synonym_groups": curation_audit["approved_synonym_groups"],
            "automatic_synonym_candidates": curation_audit["automatic_synonym_candidates"],
            "automatic_synonym_overlap_terms": curation_audit["automatic_synonym_overlap_terms"],
            "automatic_synonym_groups_with_internal_duplicates": curation_audit["automatic_synonym_groups_with_internal_duplicates"],
            "relations": curation_audit["approved_relations"],
            "automatic_relation_candidates": curation_audit["automatic_relation_candidates"],
            "automatic_relation_duplicate_term_triples": curation_audit["automatic_relation_duplicate_term_triples"],
            "automatic_relation_candidates_term_only": curation_audit["automatic_relation_candidates_term_only"],
            "automatic_reference_candidates_loaded": False,
            "audit": curation_audit,
            "sha256_before": curation_hash_before,
            "sha256_after": curation_hash_after,
            "unchanged": True,
        },
        "runtime": {
            "registered_skills": len(catalog),
            "executed_skills": len(skill_results),
            "passed_skills": sum(item["status"] == "passed" for item in skill_results),
            "failed_skills": 0,
            "pairwise_number_comparisons": pair_count,
            "results": skill_results,
            "engine_audit": engine_audit,
        },
        "limitations": [
            "Descriptive corpus and software validation only; no prediction or candidate generation.",
            "CI execution does not establish semantic correctness beyond the documented source and provenance checks.",
            "No mobile-device rendering or production-media export is covered by this semantic-engine audit.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Exhaustive semantic runtime audit over the curated corpus.")
    parser.add_argument("--source-json", type=Path, required=True)
    parser.add_argument("--curation-json", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    report = build_audit_report(args.source_json, args.curation_json)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print("SEMANTIC_534_AUDIT_OK " + json.dumps({
        "source_entries": report["source"]["entry_count"],
        "curation_assignments": report["curation"]["category_assignments"],
        "classified_entries": report["curation"]["unique_entries_classified"],
        "categories": report["curation"]["category_count"],
        "skills_passed": report["runtime"]["passed_skills"],
        "skills_failed": report["runtime"]["failed_skills"],
        "pairwise_comparisons": report["runtime"]["pairwise_number_comparisons"],
        "source_unchanged": report["source"]["unchanged"],
        "curation_unchanged": report["curation"]["unchanged"],
        "report": args.output.as_posix(),
    }, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
