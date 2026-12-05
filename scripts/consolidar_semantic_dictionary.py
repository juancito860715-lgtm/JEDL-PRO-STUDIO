#!/usr/bin/env python3
"""Consolida nueve lotes de curación contra el snapshot inmutable del diccionario.

El resultado es un manifiesto de CANDIDATOS, no el manifiesto aprobado que consume
SemanticEngine. El motor exige evidencia, revisor y fecha para cada anotación
aprobada; por eso este script nunca sobrescribe curation.json ni fabrica esa
procedencia.

Uso:
  python scripts/consolidar_semantic_dictionary.py
  python scripts/consolidar_semantic_dictionary.py --source-json ... --batches-dir ...
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

TOTAL_ESPERADO = 443
INDICES_VALIDOS = set(range(TOTAL_ESPERADO))

CATEGORIAS_VALIDAS = {
    "animales", "plantas", "personas_roles", "cuerpo_salud",
    "objetos_herramientas", "vestimenta_accesorios",
    "naturaleza_fenomenos", "lugares_espacios", "transporte",
    "alimentos_sustancias", "acciones_eventos", "emociones_estados",
    "conceptos_culturales", "tiempo_cantidad",
}
ESTADOS_VALIDOS = {"clasificado", "requiere_revision_humana"}

# Parches acumulados de los nueve lotes. Nunca modifican identidad de fuente.
CORRECCIONES: dict[str, dict[str, Any]] = {
    # Lote 2
    "07-03": {"categories": ["cuerpo_salud"], "status": "requiere_revision_humana"},
    # Lote 3
    "17-03": {"categories": ["objetos_herramientas"], "status": "requiere_revision_humana"},
    "12-01": {"categories": ["personas_roles"], "status": "requiere_revision_humana"},
    "17-02": {"categories": ["personas_roles"], "status": "requiere_revision_humana"},
    "18-03": {"categories": ["conceptos_culturales"], "status": "requiere_revision_humana"},
    "16-02": {"status": "requiere_revision_humana"},
    # Lote 4
    "21-01": {"categories": [], "status": "requiere_revision_humana"},
    "10-06": {"categories": ["transporte"], "status": "clasificado"},
    # Lote 6
    "22-02": {"status": "requiere_revision_humana"},
    "09-04": {"status": "requiere_revision_humana"},
    "46-01": {"categories": [], "status": "requiere_revision_humana"},
    # Lote 7
    "63-01": {"categories": ["personas_roles"], "status": "clasificado"},
    "50-05": {"categories": ["personas_roles"], "status": "clasificado"},
    "61-02": {"categories": ["objetos_herramientas"], "status": "requiere_revision_humana"},
    "54-04": {"categories": ["objetos_herramientas"], "status": "requiere_revision_humana"},
    # Lote 8
    "73-06": {"categories": ["conceptos_culturales"], "status": "requiere_revision_humana"},
    "69-04": {"categories": ["personas_roles"], "status": "clasificado"},
    "68-02": {"categories": ["objetos_herramientas"], "status": "requiere_revision_humana"},
    "65-02": {"categories": ["alimentos_sustancias", "acciones_eventos"], "status": "requiere_revision_humana"},
    # Lote 8: pendientes
    "53-03": {"status": "requiere_revision_humana"},
    "28-02": {"status": "clasificado"},
    "84-01": {"categories": ["personas_roles"], "status": "clasificado"},
    "77-03": {"categories": ["lugares_espacios", "conceptos_culturales"]},
    "86-01": {"categories": ["lugares_espacios", "conceptos_culturales"]},
    "76-02": {"categories": ["naturaleza_fenomenos"], "status": "clasificado"},
    "78-04": {"categories": ["cuerpo_salud"], "status": "requiere_revision_humana"},
    # Lote 9
    "92-02": {"categories": ["acciones_eventos"], "status": "clasificado"},
    "98-02": {"categories": ["acciones_eventos"], "status": "clasificado"},
    "98-03": {"categories": ["personas_roles", "conceptos_culturales"], "status": "clasificado"},
    "88-03": {"categories": ["objetos_herramientas", "cuerpo_salud"], "status": "requiere_revision_humana"},
}

IDENTITY_FIELDS = ("source_id", "source_index", "number", "term")
PATCH_FIELDS = {"categories", "status", "inference", "reason"}


class ConsolidationError(ValueError):
    """Raised when a source, batch, correction or assignment violates its contract."""


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ConsolidationError(f"Archivo obligatorio ausente: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ConsolidationError(f"JSON inválido en {path}: {exc}") from exc


def load_source(path: Path) -> tuple[dict[str, dict[str, Any]], str]:
    data = read_json(path)
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        raise ConsolidationError("source.json debe contener un array 'entries'.")
    rows = data["entries"]
    if data.get("entry_count") != TOTAL_ESPERADO or len(rows) != TOTAL_ESPERADO:
        raise ConsolidationError(
            f"source.json debe declarar y contener {TOTAL_ESPERADO} entradas; "
            f"declara {data.get('entry_count')!r} y contiene {len(rows)}."
        )

    source: dict[str, dict[str, Any]] = {}
    seen_indices: set[int] = set()
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            raise ConsolidationError(f"source.json entries[{index}] no es un objeto.")
        source_id = row.get("id")
        if not isinstance(source_id, str) or not source_id:
            raise ConsolidationError(f"source.json entries[{index}] carece de id válido.")
        if source_id in source:
            raise ConsolidationError(f"source_id duplicado en source.json: {source_id}")
        if index in seen_indices or index not in INDICES_VALIDOS:
            raise ConsolidationError(f"Índice de fuente inválido o duplicado: {index}")
        for field in ("number", "term"):
            if not isinstance(row.get(field), str) or not row[field]:
                raise ConsolidationError(f"{source_id}: {field} ausente o inválido en source.json.")
        source[source_id] = {
            "source_id": source_id,
            "source_index": index,  # source.json no guarda source_index: es la posición original.
            "number": row["number"],
            "term": row["term"],
        }
        seen_indices.add(index)

    if seen_indices != INDICES_VALIDOS:
        missing = sorted(INDICES_VALIDOS - seen_indices)
        raise ConsolidationError(f"Índices de fuente faltantes: {missing}")
    return source, sha256_file(path)


def validate_patch_definitions(source: dict[str, dict[str, Any]]) -> None:
    for source_id, patch in CORRECCIONES.items():
        if source_id not in source:
            raise ConsolidationError(f"Corrección apunta a source_id inexistente: {source_id}")
        forbidden = set(patch) & set(IDENTITY_FIELDS)
        if forbidden:
            raise ConsolidationError(
                f"Patch de {source_id} intenta modificar identidad: {sorted(forbidden)}"
            )
        unknown = set(patch) - PATCH_FIELDS
        if unknown:
            raise ConsolidationError(
                f"Patch de {source_id} contiene campos no permitidos: {sorted(unknown)}"
            )


def extract_batches(
    batches_dir: Path,
    source: dict[str, dict[str, Any]],
) -> tuple[dict[str, dict[str, Any]], dict[str, str]]:
    entries: dict[str, dict[str, Any]] = {}
    origins: dict[str, str] = {}

    for batch_number in range(1, 10):
        path = batches_dir / f"lote{batch_number}.json"
        batch = read_json(path)
        if not isinstance(batch, dict):
            raise ConsolidationError(f"{path}: la raíz debe ser un objeto JSON.")
        assignments = batch.get("category_assignments")
        if assignments is None:
            assignments = batch.get("entries")
        if not isinstance(assignments, list):
            raise ConsolidationError(
                f"{path}: falta category_assignments (o entries) como array."
            )

        for position, assignment in enumerate(assignments):
            if not isinstance(assignment, dict):
                raise ConsolidationError(
                    f"{path}, entrada {position}: se esperaba un objeto."
                )
            source_id = assignment.get("source_id")
            if not isinstance(source_id, str) or not source_id:
                raise ConsolidationError(
                    f"{path}, entrada {position}: source_id ausente o inválido."
                )
            if source_id in entries:
                raise ConsolidationError(
                    f"source_id duplicado detectado antes de cualquier sobrescritura: "
                    f"{source_id} aparece en {origins[source_id]} y {path}."
                )
            if source_id not in source:
                raise ConsolidationError(
                    f"{path}: source_id no existe en source.json: {source_id}"
                )

            expected = source[source_id]
            for field in IDENTITY_FIELDS:
                actual = assignment.get(field)
                if actual != expected[field]:
                    raise ConsolidationError(
                        f"{source_id}: {field} no coincide con source.json; "
                        f"lote={actual!r}, fuente={expected[field]!r}."
                    )

            entries[source_id] = dict(assignment)
            origins[source_id] = str(path)

    return entries, origins


def apply_corrections(
    entries: dict[str, dict[str, Any]],
    source: dict[str, dict[str, Any]],
) -> tuple[int, int]:
    processed = 0
    changed = 0
    for source_id, patch in CORRECCIONES.items():
        if source_id not in entries:
            if source_id != "10-06":
                raise ConsolidationError(
                    f"Falta entrada para corrección obligatoria {source_id}; "
                    "solo 10-06 admite recuperación desde source.json."
                )
            recovered = dict(source[source_id])
            recovered.update({"categories": [], "status": "requiere_revision_humana"})
            entries[source_id] = recovered

        before = {key: entries[source_id].get(key) for key in patch}
        entries[source_id].update(patch)
        after = {key: entries[source_id].get(key) for key in patch}
        if before != after:
            changed += 1
        entries[source_id]["corrected"] = True
        processed += 1

    return processed, changed


def validate_entries(
    entries: dict[str, dict[str, Any]],
    source: dict[str, dict[str, Any]],
) -> dict[str, int]:
    errors: list[str] = []
    if set(entries) != set(source):
        missing = sorted(set(source) - set(entries))
        extra = sorted(set(entries) - set(source))
        if missing:
            errors.append(f"source_id ausentes: {missing}")
        if extra:
            errors.append(f"source_id desconocidos: {extra}")

    index_owner: dict[int, str] = {}
    for source_id, entry in entries.items():
        if source_id not in source:
            continue
        expected = source[source_id]
        for field in IDENTITY_FIELDS:
            if entry.get(field) != expected[field]:
                errors.append(
                    f"{source_id}: identidad alterada en {field}: "
                    f"{entry.get(field)!r} != {expected[field]!r}"
                )

        categories = entry.get("categories")
        status = entry.get("status")
        if not isinstance(categories, list):
            errors.append(f"{source_id}: categories debe ser un array.")
            continue
        if any(not isinstance(category, str) for category in categories):
            errors.append(f"{source_id}: categories contiene valores no textuales.")
            continue
        if len(categories) != len(set(categories)):
            errors.append(f"{source_id}: categories contiene duplicados.")
        invalid = set(categories) - CATEGORIAS_VALIDAS
        if invalid:
            errors.append(f"{source_id}: categorías no válidas: {sorted(invalid)}")
        if status not in ESTADOS_VALIDOS:
            errors.append(f"{source_id}: estado inválido: {status!r}")
        if status == "clasificado" and not categories:
            errors.append(f"{source_id}: clasificado sin categoría.")
        if not categories and status != "requiere_revision_humana":
            errors.append(
                f"{source_id}: sin categorías debe requerir revisión humana."
            )

        index = entry.get("source_index")
        if not isinstance(index, int) or isinstance(index, bool) or index not in INDICES_VALIDOS:
            errors.append(f"{source_id}: source_index inválido: {index!r}")
        elif index in index_owner:
            errors.append(
                f"Índice duplicado {index}: {index_owner[index]} y {source_id}."
            )
        else:
            index_owner[index] = source_id

    missing_indices = sorted(INDICES_VALIDOS - set(index_owner))
    if missing_indices:
        errors.append(f"Índices faltantes: {missing_indices}")
    if len(entries) != TOTAL_ESPERADO:
        errors.append(f"Total de entradas {len(entries)}; se esperaban {TOTAL_ESPERADO}.")

    if errors:
        raise ConsolidationError("Validación fallida:\n- " + "\n- ".join(errors))

    classified = sum(item["status"] == "clasificado" for item in entries.values())
    review_with_categories = sum(
        item["status"] == "requiere_revision_humana" and bool(item["categories"])
        for item in entries.values()
    )
    review_without_categories = sum(
        item["status"] == "requiere_revision_humana" and not item["categories"]
        for item in entries.values()
    )
    if classified + review_with_categories + review_without_categories != TOTAL_ESPERADO:
        raise ConsolidationError("La suma de estados no coincide con 443.")

    return {
        "total": len(entries),
        "clasificados": classified,
        "revision_con_categoria": review_with_categories,
        "revision_sin_categoria": review_without_categories,
    }


def build_candidate_manifest(
    entries: dict[str, dict[str, Any]],
    source_sha256: str,
) -> dict[str, Any]:
    assignments = []
    for entry in sorted(entries.values(), key=lambda item: item["source_index"]):
        assignments.append({
            "source_id": entry["source_id"],
            "source_index": entry["source_index"],
            "number": entry["number"],
            "term": entry["term"],
            "categories": entry["categories"],
            "status": entry["status"],
            "engine_approved": False,
            "inference": entry.get("inference", ""),
            "reason": entry.get("reason", ""),
            "corrected": bool(entry.get("corrected", False)),
        })
    return {
        "schema_version": "1.0.0",
        "document_type": "semantic_curation_candidates",
        "description": (
            "Asignaciones candidatas de los nueve lotes. No son anotaciones "
            "aprobadas por SemanticEngine: requieren evidencia, revisor y fecha "
            "antes de convertirse en categorías aprobadas del manifiesto curation.json."
        ),
        "source_snapshot": {
            "path": "data/semantic-dictionary/source.json",
            "sha256": source_sha256,
            "entry_count": TOTAL_ESPERADO,
        },
        "category_assignments": assignments,
        "synonym_groups": [],
        "relations": [],
    }


def build_audit(
    metrics: dict[str, int],
    source_sha256: str,
    corrections_processed: int,
    corrections_changed: int,
) -> dict[str, Any]:
    return {
        "schema_version": "1.0.0",
        "audit_type": "nine_batch_semantic_curation_consolidation",
        "source_snapshot": {
            "path": "data/semantic-dictionary/source.json",
            "sha256": source_sha256,
            "entry_count": TOTAL_ESPERADO,
            "identity_fields_verified": list(IDENTITY_FIELDS),
            "source_index_rule": "zero-based position in source.json entries array",
            "source_modified": False,
        },
        "batch_integrity": {
            "expected_batches": 9,
            "loaded_batches": 9,
            "duplicate_source_ids": 0,
            "duplicate_indices": 0,
            "missing_source_ids": 0,
            "missing_indices": 0,
        },
        "corrections": {
            "declared": len(CORRECCIONES),
            "processed": corrections_processed,
            "changed": corrections_changed,
            "identity_fields_modified": 0,
        },
        "summary": metrics,
        "motor_compatibility": {
            "directly_loadable_as_curation_json": False,
            "reason": (
                "SemanticEngine exige registros aprobados con status, reviewed_by, "
                "reviewed_at y evidence. Este archivo conserva estados de curación "
                "y no inventa esa procedencia."
            ),
            "existing_curation_json_overwritten": False,
        },
        "validation": {
            "source_identity": "passed",
            "batch_duplicates": "passed",
            "taxonomy": "passed",
            "statuses": "passed",
            "indices": "passed",
            "mandatory_corrections": "passed",
        },
    }


def _write_atomic(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    try:
        temporary.write_text(content, encoding="utf-8")
        temporary.replace(path)
    finally:
        if temporary.exists():
            temporary.unlink()


def consolidate(
    source_path: Path,
    batches_dir: Path,
    candidate_output: Path,
    audit_output: Path,
) -> tuple[dict[str, Any], dict[str, Any]]:
    source, source_sha256 = load_source(source_path)
    validate_patch_definitions(source)
    entries, _origins = extract_batches(batches_dir, source)

    # apply_corrections recupera 10-06 desde la fuente si el lote no la incluye.
    processed, changed = apply_corrections(entries, source)
    metrics = validate_entries(entries, source)

    # Revalida identidad después de todos los patches.
    for source_id, entry in entries.items():
        if any(entry.get(field) != source[source_id][field] for field in IDENTITY_FIELDS):
            raise ConsolidationError(
                f"{source_id}: un patch alteró la identidad de la fuente."
            )

    if sha256_file(source_path) != source_sha256:
        raise ConsolidationError("source.json cambió durante la consolidación.")

    candidate = build_candidate_manifest(entries, source_sha256)
    audit = build_audit(metrics, source_sha256, processed, changed)

    # Serializar ambos documentos antes de tocar el sistema de archivos.
    candidate_text = json.dumps(candidate, ensure_ascii=False, indent=2) + "\n"
    audit_text = json.dumps(audit, ensure_ascii=False, indent=2, sort_keys=True) + "\n"

    # Las dos salidas solo se escriben después de superar todas las validaciones.
    _write_atomic(candidate_output, candidate_text)
    _write_atomic(audit_output, audit_text)
    return candidate, audit


def main() -> int:
    parser = argparse.ArgumentParser(description="Consolida y audita nueve lotes semánticos.")
    parser.add_argument("--source-json", type=Path, default=Path("data/semantic-dictionary/source.json"))
    parser.add_argument("--batches-dir", type=Path, default=Path("lotes"))
    parser.add_argument(
        "--candidate-output",
        type=Path,
        default=Path("data/semantic-dictionary/curation-candidates.json"),
    )
    parser.add_argument("--audit-output", type=Path, default=Path("consolidado_completo.json"))
    args = parser.parse_args()

    try:
        candidate, audit = consolidate(
            args.source_json, args.batches_dir, args.candidate_output, args.audit_output
        )
    except (ConsolidationError, OSError, TypeError, ValueError) as exc:
        print(f"CONSOLIDATION_FAILED: {exc}", file=sys.stderr)
        return 1

    summary = audit["summary"]
    print("SEMANTIC_CONSOLIDATION_OK " + json.dumps({
        "entries": summary["total"],
        "classified": summary["clasificados"],
        "review_with_category": summary["revision_con_categoria"],
        "review_without_category": summary["revision_sin_categoria"],
        "corrections_processed": audit["corrections"]["processed"],
        "corrections_changed": audit["corrections"]["changed"],
        "candidate_output": args.candidate_output.as_posix(),
        "audit_output": args.audit_output.as_posix(),
        "engine_curation_manifest_preserved": True,
        "candidate_assignments": len(candidate["category_assignments"]),
    }, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
