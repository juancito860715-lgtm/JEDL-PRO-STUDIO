#!/usr/bin/env python3
"""Deterministic, loss-aware projections from the H-SC canonical relation registry.

Only canonical relation instances are evidence units. Projection rows are views,
never additional observations. No pairwise clique is generated for n-ary relations.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from typing import Any

ALLOWED_RELATION_TYPES = {
    "identity_charadera", "cultural_religious_correspondence",
    "contextual_equivalence", "functional_proximity",
    "linguistic_synonymy", "linguistic_hypernymy", "part_whole",
    "agent_activity", "object_function", "attribute", "opposition",
    "narrative_association", "other", "cultural_popular_opposition",
    "zoological_resemblance", "lexical_core_with_modifier",
    "institutional_relation", "contextual_association",
    "regional_lexical_proximity",
}

FIELDS = (
    "id", "relation_type", "participants", "arity", "directionality",
    "context_ids", "provenance", "epistemic_status", "record_kind", "notes",
)

def load_registry(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    validate_registry(data)
    return data

def validate_registry(data: dict[str, Any]) -> None:
    for key in ("schema_version", "registry_id", "contexts", "entities", "relation_instances"):
        if key not in data:
            raise ValueError(f"Missing registry key: {key}")
    entity_ids = [x["id"] for x in data["entities"]]
    context_ids = [x["id"] for x in data["contexts"]]
    relation_ids = [x["id"] for x in data["relation_instances"]]
    if len(entity_ids) != len(set(entity_ids)):
        raise ValueError("Duplicate entity ID")
    if len(context_ids) != len(set(context_ids)):
        raise ValueError("Duplicate context ID")
    if len(relation_ids) != len(set(relation_ids)):
        raise ValueError("Duplicate relation ID")
    known_entities, known_contexts = set(entity_ids), set(context_ids)
    for rel in data["relation_instances"]:
        if rel.get("relation_type") not in ALLOWED_RELATION_TYPES:
            raise ValueError(f"Unknown relation type in {rel['id']}: {rel.get('relation_type')}")
        if rel["arity"] != len(rel["participants"]):
            raise ValueError(f"Arity mismatch: {rel['id']}")
        if rel["arity"] < 2:
            raise ValueError(f"Relation arity must be >= 2: {rel['id']}")
        for p in rel["participants"]:
            if p["entity_id"] not in known_entities:
                raise ValueError(f"Unknown participant in {rel['id']}: {p['entity_id']}")
        for context_id in rel["context_ids"]:
            if context_id not in known_contexts:
                raise ValueError(f"Unknown context in {rel['id']}: {context_id}")
        if rel.get("record_kind") != "primary":
            raise ValueError(f"Pilot projection only accepts primary evidence: {rel['id']}")

def relation_payload(rel: dict[str, Any]) -> dict[str, Any]:
    return {field: rel[field] for field in FIELDS if field in rel}

def build_views(registry: dict[str, Any]) -> dict[str, Any]:
    validate_registry(registry)
    entities = registry["entities"]
    entity_index = {entity["id"]: i for i, entity in enumerate(entities)}
    relation_types = sorted({r["relation_type"] for r in registry["relation_instances"]})
    contexts = sorted({c["id"] for c in registry["contexts"]})
    type_index = {v: i for i, v in enumerate(relation_types)}
    context_index = {v: i for i, v in enumerate(contexts)}

    graph_edges, hyperedges, incidence, tensor_entries = [], [], [], []
    for rel in registry["relation_instances"]:
        payload = relation_payload(rel)
        members = [
            {"entity_id": p["entity_id"], "role": p["role"], "participant_index": i}
            for i, p in enumerate(rel["participants"])
        ]
        # Graph view: binary relations only. N-ary relations remain intact in H/T.
        if rel["arity"] == 2:
            graph_edges.append({
                **payload,
                "source": members[0]["entity_id"],
                "target": members[1]["entity_id"],
                "projection_kind": "directed_edge" if rel["directionality"] == "directed" else "undirected_edge",
                "evidence_unit_id": rel["id"],
            })
        # One hyperedge per canonical relation, irrespective of arity.
        hyperedges.append({
            **payload,
            "members": members,
            "evidence_unit_id": rel["id"],
        })
        for member in members:
            incidence.append({
                "relation_id": rel["id"],
                "entity_id": member["entity_id"],
                "participant_index": member["participant_index"],
                "role": member["role"],
                "evidence_unit_id": rel["id"],
            })
        # Sparse contextual tensor: retain each context coordinate, but keep
        # the canonical relation ID so context slices are never counted as
        # independent observations.
        for context_id in rel["context_ids"]:
            tensor_entries.append({
                "coordinate": [
                    entity_index[members[0]["entity_id"]],
                    entity_index[members[1]["entity_id"]],
                    type_index[rel["relation_type"]],
                    context_index[context_id],
                ] if rel["arity"] == 2 else None,
                "participants": members,
                "relation_id": rel["id"],
                "relation_type": rel["relation_type"],
                "context_id": context_id,
                "provenance": rel["provenance"],
                "directionality": rel["directionality"],
                "arity": rel["arity"],
                "epistemic_status": rel["epistemic_status"],
                "record_kind": rel["record_kind"],
                "notes": rel.get("notes"),
                "evidence_unit_id": rel["id"],
            })
    return {
        "projection_schema_version": "0.1.0",
        "source_registry_id": registry["registry_id"],
        "source_registry_schema_version": registry["schema_version"],
        "entity_order": [e["id"] for e in entities],
        "relation_type_order": relation_types,
        "context_order": contexts,
        "graph": {"edges": graph_edges, "nonprojected_nary_relation_ids": [r["id"] for r in registry["relation_instances"] if r["arity"] > 2], "nary_policy": "not_projected_as_clique"},
        "hypergraph": {"hyperedges": hyperedges, "incidence": incidence},
        "tensor": {
            "shape": [len(entities), len(entities), len(relation_types), len(contexts)],
            "axes": ["participant_0", "participant_1", "relation_type", "context"],
            "entries": tensor_entries,
            "nary_policy": "participants_preserved; pair_coordinate_null",
        },
        "evidence_accounting": {
            "canonical_relation_count": len(registry["relation_instances"]),
            "nary_relation_count": sum(1 for r in registry["relation_instances"] if r["arity"] > 2),
            "graph_edge_count": len(graph_edges),
            "hyperedge_count": len(hyperedges),
            "incidence_row_count": len(incidence),
            "tensor_coordinate_count": len(tensor_entries),
            "rule": "Count evidence by unique relation_id/evidence_unit_id, never by projection row.",
        },
    }

def reconstruct_from_view(view: dict[str, Any], kind: str) -> list[dict[str, Any]]:
    if kind == "graph":
        rows = view["graph"]["edges"]
    elif kind == "hypergraph":
        rows = view["hypergraph"]["hyperedges"]
    elif kind == "tensor":
        # Tensor context slices may repeat relation IDs. Reconstruct one
        # canonical relation per ID and restore the full context list.
        grouped: dict[str, dict[str, Any]] = {}
        for row in view["tensor"]["entries"]:
            rid = row["relation_id"]
            if rid not in grouped:
                grouped[rid] = {
                    "id": rid,
                    "relation_type": row["relation_type"],
                    "participants": [
                        {"entity_id": p["entity_id"], "role": p["role"]}
                        for p in row["participants"]
                    ],
                    "arity": row["arity"],
                    "directionality": row["directionality"],
                    "context_ids": [],
                    "provenance": row["provenance"],
                    "epistemic_status": row["epistemic_status"],
                    "record_kind": row["record_kind"],
                    "notes": row["notes"],
                }
            if row["context_id"] not in grouped[rid]["context_ids"]:
                grouped[rid]["context_ids"].append(row["context_id"])
        return [grouped[k] for k in sorted(grouped)]
    else:
        raise ValueError("kind must be graph, hypergraph, or tensor")
    return [{field: row[field] for field in FIELDS if field in row} for row in rows]

def write_views(registry_path: Path, output_path: Path) -> dict[str, Any]:
    registry = load_registry(registry_path)
    view = build_views(registry)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(view, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return view

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    view = write_views(args.input, args.output)
    print(json.dumps(view["evidence_accounting"], ensure_ascii=False, sort_keys=True))

if __name__ == "__main__":
    main()
