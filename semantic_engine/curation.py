from __future__ import annotations

from datetime import date
from pathlib import Path
import json
from typing import Any

from .engine import normalize

RELATION_TYPES = {
    "broader_than",
    "narrower_than",
    "part_of",
    "has_part",
    "used_for",
    "associated_with",
    "contrasts_with",
}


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
    """Validate approved annotations against immutable source entry IDs."""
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

    synonym_terms: set[str] = set()
    for index, record in enumerate(manifest["synonym_groups"]):
        label = f"synonym_groups[{index}]"
        if not isinstance(record, dict):
            raise ValueError(f"{label} must be an object")
        unique_id(record, label)
        canonical = _require_text(record.get("canonical"), f"{label}.canonical")
        variants = record.get("variants")
        if not isinstance(variants, list) or not variants:
            raise ValueError(f"{label}.variants must be a non-empty array")
        terms = [canonical, *[_require_text(v, f"{label}.variants[]") for v in variants]]
        normalized = [normalize(term) for term in terms]
        if any(not term for term in normalized) or len(set(normalized)) != len(normalized):
            raise ValueError(f"{label} contains empty or duplicate normalized terms")
        overlap = synonym_terms.intersection(normalized)
        if overlap:
            raise ValueError(f"synonym term appears in multiple groups: {sorted(overlap)[0]}")
        synonym_terms.update(normalized)
        _validate_review(record, label)

    relation_pairs: set[tuple[str, str, str]] = set()
    for index, record in enumerate(manifest["relations"]):
        label = f"relations[{index}]"
        if not isinstance(record, dict):
            raise ValueError(f"{label} must be an object")
        unique_id(record, label)
        subject = _require_text(record.get("subject_entry_id"), f"{label}.subject_entry_id")
        object_id = _require_text(record.get("object_entry_id"), f"{label}.object_entry_id")
        predicate = _require_text(record.get("predicate"), f"{label}.predicate")
        if subject not in known_ids or object_id not in known_ids:
            raise ValueError(f"{label} references unknown source entry")
        if subject == object_id:
            raise ValueError(f"{label} cannot relate an entry to itself")
        if predicate not in RELATION_TYPES:
            raise ValueError(f"{label}.predicate is not an allowed relation type")
        key = (subject, predicate, object_id)
        if key in relation_pairs:
            raise ValueError(f"duplicate relation: {key}")
        relation_pairs.add(key)
        _validate_review(record, label)

    return {
        "source_entry_count": len(source_ids),
        "approved_category_assignments": len(manifest["categories"]),
        "entries_with_categories": len(categorized_entries),
        "entries_without_categories": len(source_ids) - len(categorized_entries),
        "approved_synonym_groups": len(manifest["synonym_groups"]),
        "approved_relations": len(manifest["relations"]),
        "curation_records_total": len(all_ids),
        "source_dictionary_modified": False,
        "inference_used": False,
    }


def audit_files(source_path: str | Path, manifest_path: str | Path) -> dict[str, Any]:
    source = json.loads(Path(source_path).read_text(encoding="utf-8"))
    manifest = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    return audit_curation(source, manifest)
