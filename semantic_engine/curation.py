from __future__ import annotations

from collections import defaultdict
from datetime import date
from pathlib import Path
import json
from typing import Any

from .engine import normalize

RELATION_TYPES = {
    "broader_than", "narrower_than", "part_of", "has_part",
    "used_for", "associated_with", "contrasts_with",
}
AUTOMATIC_REFERENCE_REVIEWER = "WordNet-Auto"


def is_automatic_reference_candidate(record: dict[str, Any]) -> bool:
    """Automatic WordNet imports remain candidates, never active curated evidence."""
    evidence = record.get("evidence")
    return (
        isinstance(evidence, dict)
        and evidence.get("source_type") == "reference"
        and record.get("reviewed_by") == AUTOMATIC_REFERENCE_REVIEWER
    )


def _require_text(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be non-empty text")
    return value.strip()


def _validate_review(record: dict[str, Any], label: str) -> None:
    if record.get("status") != "approved":
        raise ValueError(f"{label} must have status='approved'")
    _require_text(record.get("reviewed_by"), f"{label}.reviewed_by")
    reviewed_at = _require_text(record.get("reviewed_at"), f"{label}.reviewed_at")
    try:
        if date.fromisoformat(reviewed_at).isoformat() != reviewed_at:
            raise ValueError
    except ValueError as exc:
        raise ValueError(f"{label}.reviewed_at must use YYYY-MM-DD") from exc
    evidence = record.get("evidence")
    if not isinstance(evidence, dict):
        raise ValueError(f"{label}.evidence must be an object")
    if evidence.get("source_type") not in {"primary", "reference"}:
        raise ValueError(f"{label}.evidence.source_type must be primary or reference")
    _require_text(evidence.get("source_name"), f"{label}.evidence.source_name")
    _require_text(evidence.get("locator"), f"{label}.evidence.locator")
    _require_text(evidence.get("excerpt"), f"{label}.evidence.excerpt")


def audit_curation(source: dict[str, Any], manifest: dict[str, Any]) -> dict[str, Any]:
    """Validate author-reviewed curation and isolate automatic reference candidates."""
    if not isinstance(source, dict) or not isinstance(source.get("entries"), list):
        raise ValueError("source dictionary must contain an entries array")
    if source.get("entry_count") != len(source["entries"]):
        raise ValueError("source entry_count does not match entries")
    source_ids = [row.get("id") for row in source["entries"] if isinstance(row, dict)]
    if len(source_ids) != len(source["entries"]) or any(not isinstance(x, str) or not x for x in source_ids):
        raise ValueError("every source entry must have a non-empty id")
    if len(set(source_ids)) != len(source_ids):
        raise ValueError("source dictionary contains duplicate entry IDs")
    known_ids = set(source_ids)

    if not isinstance(manifest, dict) or manifest.get("schema_version") != "1.0.0":
        raise ValueError("unsupported curation schema_version")
    collections = ("categories", "synonym_groups", "relations")
    if any(not isinstance(manifest.get(key), list) for key in collections):
        raise ValueError("curation manifest collections must be arrays")

    all_ids: set[str] = set()
    category_pairs: set[tuple[str, str]] = set()
    categorized_entries: set[str] = set()

    def unique_id(record: dict[str, Any], label: str) -> str:
        identifier = _require_text(record.get("id"), f"{label}.id")
        if identifier in all_ids:
            raise ValueError(f"duplicate curation id: {identifier}")
        all_ids.add(identifier)
        return identifier

    for index, record in enumerate(manifest["categories"]):
        label = f"categories[{index}]"
        if not isinstance(record, dict):
            raise ValueError(f"{label} must be an object")
        unique_id(record, label)
        entry_id = _require_text(record.get("entry_id"), f"{label}.entry_id")
        category = _require_text(record.get("category"), f"{label}.category")
        if entry_id not in known_ids:
            raise ValueError(f"{label} references unknown source entry: {entry_id}")
        pair = (entry_id, normalize(category))
        if pair in category_pairs:
            raise ValueError(f"duplicate category assignment: {entry_id}/{category}")
        category_pairs.add(pair)
        categorized_entries.add(entry_id)
        _validate_review(record, label)

    approved_synonym_terms: set[str] = set()
    automatic_synonym_term_groups: dict[str, set[str]] = defaultdict(set)
    approved_synonym_groups = 0
    automatic_synonym_candidates = 0
    automatic_synonym_groups_with_internal_duplicates = 0

    for index, record in enumerate(manifest["synonym_groups"]):
        label = f"synonym_groups[{index}]"
        if not isinstance(record, dict):
            raise ValueError(f"{label} must be an object")
        identifier = unique_id(record, label)
        canonical = _require_text(record.get("canonical"), f"{label}.canonical")
        variants = record.get("variants")
        if not isinstance(variants, list) or not variants:
            raise ValueError(f"{label}.variants must be a non-empty array")
        terms = [canonical, *[_require_text(v, f"{label}.variants[]") for v in variants]]
        normalized = [normalize(term) for term in terms]
        if any(not term for term in normalized):
            raise ValueError(f"{label} contains an empty normalized term")
        _validate_review(record, label)

        if is_automatic_reference_candidate(record):
            automatic_synonym_candidates += 1
            if len(set(normalized)) != len(normalized):
                automatic_synonym_groups_with_internal_duplicates += 1
            for term in set(normalized):
                automatic_synonym_term_groups[term].add(identifier)
            continue

        if len(set(normalized)) != len(normalized):
            raise ValueError(f"{label} contains duplicate normalized terms")
        overlap = approved_synonym_terms.intersection(normalized)
        if overlap:
            raise ValueError(f"synonym term appears in multiple groups among approved groups: {sorted(overlap)[0]}")
        approved_synonym_terms.update(normalized)
        approved_synonym_groups += 1

    automatic_synonym_overlap_terms = sum(
        len(group_ids) > 1 for group_ids in automatic_synonym_term_groups.values()
    )

    approved_relation_pairs: set[tuple[str, str, str]] = set()
    approved_relations = 0
    automatic_relation_candidates = 0
    automatic_relation_candidate_keys: dict[tuple[str, str, str], int] = defaultdict(int)
    automatic_relation_candidates_term_only = 0

    for index, record in enumerate(manifest["relations"]):
        label = f"relations[{index}]"
        if not isinstance(record, dict):
            raise ValueError(f"{label} must be an object")
        unique_id(record, label)
        predicate = _require_text(record.get("predicate"), f"{label}.predicate")
        if predicate not in RELATION_TYPES:
            raise ValueError(f"{label}.predicate is not an allowed relation type")
        _validate_review(record, label)

        if is_automatic_reference_candidate(record):
            subject_term = _require_text(record.get("subject_term"), f"{label}.subject_term")
            object_term = _require_text(record.get("object_term"), f"{label}.object_term")
            key = (normalize(subject_term), predicate, normalize(object_term))
            automatic_relation_candidate_keys[key] += 1
            automatic_relation_candidates += 1
            if "subject_entry_id" not in record or "object_entry_id" not in record:
                automatic_relation_candidates_term_only += 1
            continue

        subject = _require_text(record.get("subject_entry_id"), f"{label}.subject_entry_id")
        object_id = _require_text(record.get("object_entry_id"), f"{label}.object_entry_id")
        if subject not in known_ids or object_id not in known_ids:
            raise ValueError(f"{label} references unknown source entry")
        if subject == object_id:
            raise ValueError(f"{label} cannot relate an entry to itself")
        key = (subject, predicate, object_id)
        if key in approved_relation_pairs:
            raise ValueError(f"duplicate relation: {key}")
        approved_relation_pairs.add(key)
        approved_relations += 1

    automatic_relation_duplicate_triples = sum(
        count > 1 for count in automatic_relation_candidate_keys.values()
    )

    return {
        "source_entry_count": len(source_ids),
        "approved_category_assignments": len(manifest["categories"]),
        "entries_with_categories": len(categorized_entries),
        "entries_without_categories": len(source_ids) - len(categorized_entries),
        "approved_synonym_groups": approved_synonym_groups,
        "automatic_synonym_candidates": automatic_synonym_candidates,
        "automatic_synonym_overlap_terms": automatic_synonym_overlap_terms,
        "automatic_synonym_groups_with_internal_duplicates": automatic_synonym_groups_with_internal_duplicates,
        "approved_relations": approved_relations,
        "automatic_relation_candidates": automatic_relation_candidates,
        "automatic_relation_duplicate_term_triples": automatic_relation_duplicate_triples,
        "automatic_relation_candidates_term_only": automatic_relation_candidates_term_only,
        "curation_records_total": len(all_ids),
        "automatic_reference_policy": "candidate_only_not_loaded_as_curated_evidence",
        "source_dictionary_modified": False,
        "inference_used": False,
    }


def audit_files(source_path: str | Path, manifest_path: str | Path) -> dict[str, Any]:
    source = json.loads(Path(source_path).read_text(encoding="utf-8"))
    manifest = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    return audit_curation(source, manifest)
