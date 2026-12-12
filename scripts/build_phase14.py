#!/usr/bin/env python3
"""Build cumulative v1.6: documentary, lexical and WordNet-provenance audit."""
import argparse
import collections
import copy
import hashlib
import json
import re
import unicodedata
from pathlib import Path

EXPECTED = {"dictionary_entries": 443, "category_records": 534,
            "synonym_groups": 176, "synonym_variants": 698, "relations": 1439}
GENERIC_EXCERPTS = {"clasificacion en lote", "pendiente", "sin evidencia"}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def canonical_sha256(obj):
    data = json.dumps(obj, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")
    return sha256(data)


def norm(value):
    value = unicodedata.normalize("NFD", str(value).casefold())
    return re.sub(r"\s+", " ", "".join(
        char for char in value if unicodedata.category(char) != "Mn"
    )).strip()


def counts(values):
    return dict(sorted(collections.Counter(values).items()))


def missing_fields(records, fields):
    return {field: sum(record.get(field) in (None, "", []) for record in records)
            for field in fields}


def evidence_missing(records):
    fields = ("source_type", "source_name", "locator", "excerpt")
    return {field: sum(not (record.get("evidence") or {}).get(field)
                       for record in records) for field in fields}


def duplicate_values(values):
    counter = collections.Counter(values)
    return [{"value": list(value) if isinstance(value, tuple) else value, "count": amount}
            for value, amount in sorted(counter.items(), key=lambda item: str(item[0]))
            if amount > 1]


def unique_ids(records):
    ids = [record.get("id") for record in records]
    return len(ids) == len(set(ids)) and all(ids)


def audit_category_records(rows, entries_by_id):
    categories = counts(row.get("category", "(missing)") for row in rows)
    by_entry = collections.defaultdict(list)
    records = []
    generic, non_generic, blank = [], [], []
    missing_source_ids = []
    reviewers = counts(row.get("reviewed_by", "(missing)") for row in rows)
    dates = counts(row.get("reviewed_at", "(missing)") for row in rows)
    statuses = counts(row.get("status", "(missing)") for row in rows)
    for row in rows:
        evidence = row.get("evidence") or {}
        excerpt = str(evidence.get("excerpt", "")).strip()
        quality = ("generic_placeholder" if norm(excerpt) in GENERIC_EXCERPTS
                   else "blank_or_missing" if not excerpt
                   else "non_generic_excerpt_unverified")
        item = {
            "curation_id": row.get("id"), "entry_id": row.get("entry_id"),
            "category": row.get("category"), "status": row.get("status"),
            "reviewed_by": row.get("reviewed_by"), "reviewed_at": row.get("reviewed_at"),
            "evidence": {key: evidence.get(key) for key in
                         ("source_type", "source_name", "locator", "excerpt")},
            "evidence_quality": quality,
            "semantic_validation": "not_independently_demonstrated"
        }
        records.append(item)
        if quality == "generic_placeholder":
            generic.append(item)
        elif quality == "blank_or_missing":
            blank.append(item)
        else:
            non_generic.append(item)
        if any(not evidence.get(key) for key in ("source_type", "source_name", "locator")):
            missing_source_ids.append(row.get("id"))
        if row.get("entry_id") in entries_by_id:
            by_entry[row["entry_id"]].append(row.get("category"))
    multi = []
    for entry_id, assigned in sorted(by_entry.items()):
        distinct = sorted(set(assigned))
        if len(distinct) > 1:
            entry = entries_by_id[entry_id]
            multi.append({
                "entry_id": entry_id, "number": entry.get("number"),
                "term": entry.get("term"), "categories": distinct,
                "annotation_count": len(assigned),
                "distinct_category_count": len(distinct),
                "interpretation": "requires_sense_vs_facet_review"
            })
    return {
        "records": records, "generic": generic, "non_generic": non_generic,
        "blank": blank, "missing_source_ids": sorted(missing_source_ids),
        "category_counts": categories, "reviewer_counts": reviewers,
        "review_date_counts": dates, "status_counts": statuses,
        "multi_category_entries": multi,
        "duplicate_category_pairs": duplicate_values(
            (row.get("entry_id"), row.get("category")) for row in rows
        )
    }


def audit_synonyms(groups, dictionary_terms):
    reviewer_counts = counts(row.get("reviewed_by", "(missing)") for row in groups)
    status_counts = counts(row.get("status", "(missing)") for row in groups)
    source_counts = counts((row.get("evidence") or {}).get("source_name", "(missing)")
                           for row in groups)
    total_variants = sum(len(row.get("variants") or []) for row in groups)
    set_groups = collections.defaultdict(list)
    term_groups = collections.defaultdict(list)
    claims = []
    term_occurrences = []
    formulaic_excerpt_count = 0
    within_group_duplicates = []
    for row in groups:
        terms = [row.get("canonical", "")] + list(row.get("variants") or [])
        normalized = [norm(term) for term in terms if norm(term)]
        key = tuple(sorted(normalized))
        set_groups[key].append(row)
        normalized_counts = collections.Counter(normalized)
        for duplicate_term, amount in sorted(normalized_counts.items()):
            if amount > 1:
                surfaces = [term for term in terms if norm(term) == duplicate_term]
                within_group_duplicates.append({
                    "synonym_group_id": row.get("id"),
                    "canonical": row.get("canonical"),
                    "normalized_term": duplicate_term,
                    "surface_forms": surfaces,
                    "occurrences": amount,
                    "review_status": "distinguish_orthographic_variant_from_sense_or_proper_name"
                })
        for term in set(normalized):
            term_groups[term].append(row.get("id"))
        evidence = row.get("evidence") or {}
        excerpt = str(evidence.get("excerpt", "")).strip()
        term_occurrences.extend(normalized)
        if excerpt.startswith("Sinónimos léxicos extraídos de WordNet"):
            formulaic_excerpt_count += 1
        claims.append({
            **copy.deepcopy(row),
            "audit": {
                "evidence_status": "source_attributed_not_independently_verified",
                "excerpt_status": ("formulaic_summary_not_primary_quote"
                                   if excerpt.startswith("Sinónimos léxicos extraídos de WordNet")
                                   else "unverified_excerpt"),
                "dictionary_term_coverage": {
                    "matched_terms": sorted(set(normalized) & dictionary_terms),
                    "unmatched_terms": sorted(set(normalized) - dictionary_terms)
                }
            }
        })
    duplicate_sets = []
    for key, records in sorted(set_groups.items()):
        if len(records) > 1:
            duplicate_sets.append({
                "normalized_term_set": list(key),
                "records": [{"id": row.get("id"),
                             "canonical": row.get("canonical"),
                             "locator": (row.get("evidence") or {}).get("locator")}
                            for row in records],
                "disposition": "preserve_as_distinct_synset_claims_pending_source_review"
            })
    shared_terms = [
        {"normalized_term": term, "synonym_group_ids": sorted(set(ids))}
        for term, ids in sorted(term_groups.items()) if len(set(ids)) > 1
    ]
    return {
        "group_count": len(groups), "variant_count": total_variants,
        "status_counts": status_counts, "reviewer_counts": reviewer_counts,
        "source_counts": source_counts,
        "missing_record_fields": missing_fields(
            groups, ("id", "canonical", "variants", "status", "reviewed_by", "reviewed_at")
        ),
        "missing_evidence_fields": evidence_missing(groups),
        "duplicate_ids": duplicate_values(row.get("id") for row in groups),
        "duplicate_normalized_term_sets": duplicate_sets,
        "duplicate_normalized_term_set_count": len(duplicate_sets),
        "within_group_normalized_duplicate_count": len(within_group_duplicates),
        "within_group_normalized_duplicates": within_group_duplicates,
        "shared_terms_across_groups": shared_terms,
        "shared_term_count": len(shared_terms),
        "formulaic_excerpt_count": formulaic_excerpt_count,
        "term_coverage": {
            "term_occurrences": len(term_occurrences),
            "term_occurrences_matching_dictionary": sum(term in dictionary_terms for term in term_occurrences),
            "term_occurrences_not_matching_dictionary": sum(term not in dictionary_terms for term in term_occurrences),
            "unique_normalized_terms": len(term_groups),
            "unique_terms_matching_dictionary": len(set(term_groups) & dictionary_terms),
            "unique_terms_not_matching_dictionary": len(set(term_groups) - dictionary_terms)
        },
        "independently_verified_group_count": 0,
        "claims": claims,
        "interpretation": (
            "Son grupos atribuidos a WordNet 3.0/OMW por registros revisados como "
            "WordNet-Auto. La presencia de synset locator no demuestra que el "
            "mapeo al español, el sentido ni su pertinencia al diccionario cultural "
            "hayan sido verificados de forma independiente."
        )
    }


def relation_type(locator):
    match = re.search(r"WordNet:\s*([A-Za-z]+)", str(locator or ""))
    return match.group(1) if match else "unknown"


def audit_relations(rows, dictionary_terms):
    predicate_counts = counts(row.get("predicate", "(missing)") for row in rows)
    locator_counts = counts(relation_type((row.get("evidence") or {}).get("locator"))
                            for row in rows)
    reviewer_counts = counts(row.get("reviewed_by", "(missing)") for row in rows)
    status_counts = counts(row.get("status", "(missing)") for row in rows)
    source_counts = counts((row.get("evidence") or {}).get("source_name", "(missing)")
                           for row in rows)
    triples = collections.defaultdict(list)
    surface_triples = collections.defaultdict(list)
    claims, conflicts = [], []
    endpoint_terms = []
    mapping_counts = collections.Counter()
    excerpt_summary_count = 0
    for row in rows:
        subject = str(row.get("subject_term", ""))
        object_ = str(row.get("object_term", ""))
        predicate = str(row.get("predicate", ""))
        evidence = row.get("evidence") or {}
        locator = str(evidence.get("locator", ""))
        kind = relation_type(locator)
        excerpt = str(evidence.get("excerpt", "")).strip()
        endpoint_terms.extend([norm(subject), norm(object_)])
        triples[(norm(subject), predicate, norm(object_))].append(row)
        surface_triples[(subject, predicate, object_)].append(row)
        if excerpt.startswith("Relación ") and "validada por Princeton" in excerpt:
            excerpt_summary_count += 1
        if predicate == "narrower_than" and kind == "Hypernym":
            mapping = "direction_consistent_hypernym"
            proposed = {"subject_term": subject, "predicate": "narrower_than",
                        "object_term": object_}
        elif predicate == "part_of" and kind.endswith("Holonym"):
            mapping = "direction_consistent_holonym"
            proposed = {"subject_term": subject, "predicate": "part_of",
                        "object_term": object_}
        elif predicate == "part_of" and kind.endswith("Meronym"):
            mapping = "direction_conflict_meronym_should_reverse_endpoints"
            proposed = {"subject_term": object_, "predicate": "part_of",
                        "object_term": subject}
        else:
            mapping = "unmapped_or_unexpected_predicate_source_pair"
            proposed = None
        mapping_counts[mapping] += 1
        audit = {
            "wordnet_relation_type": kind,
            "predicate_mapping_status": mapping,
            "suggested_direction_if_wordnet_locator_is_correct": proposed,
            "evidence_status": "source_attributed_not_independently_verified",
            "excerpt_status": ("formulaic_summary_not_primary_quote"
                               if excerpt.startswith("Relación ")
                               and "validada por Princeton" in excerpt
                               else "unverified_excerpt")
        }
        claims.append({**copy.deepcopy(row), "audit": audit})
        if mapping == "direction_conflict_meronym_should_reverse_endpoints":
            conflicts.append({
                "relation_id": row.get("id"), "subject_term": subject,
                "predicate_as_stored": predicate, "object_term": object_,
                "wordnet_relation_type": kind, "locator": locator,
                "excerpt": excerpt, "suggested_direction": proposed
            })
    duplicate_triples = []
    for triple, records in sorted(triples.items()):
        if len(records) > 1:
            duplicate_triples.append({
                "subject_term": triple[0], "predicate": triple[1],
                "object_term": triple[2],
                "records": [{"id": row.get("id"),
                             "locator": (row.get("evidence") or {}).get("locator"),
                             "excerpt": (row.get("evidence") or {}).get("excerpt")}
                            for row in records],
                "disposition": "preserve_source_claims_pending_synset_level_adjudication"
            })
    unique_endpoints = sorted(set(endpoint_terms) - {""})
    exact_surface_duplicates = [
        {"subject_term": key[0], "predicate": key[1], "object_term": key[2],
         "relation_ids": [row.get("id") for row in records]}
        for key, records in sorted(surface_triples.items()) if len(records) > 1
    ]
    normalization_only_collisions = []
    for key, records in sorted(triples.items()):
        surface_keys = {(row.get("subject_term"), row.get("predicate"), row.get("object_term"))
                        for row in records}
        if len(records) > 1 and len(surface_keys) > 1:
            normalization_only_collisions.append({
                "normalized_triple": {"subject_term": key[0], "predicate": key[1], "object_term": key[2]},
                "surface_variants": [{"subject_term": row.get("subject_term"),
                                      "predicate": row.get("predicate"),
                                      "object_term": row.get("object_term"),
                                      "relation_id": row.get("id")} for row in records]
            })
    return {
        "relation_count": len(rows), "predicate_counts": predicate_counts,
        "wordnet_locator_type_counts": locator_counts,
        "reviewer_counts": reviewer_counts, "status_counts": status_counts,
        "source_counts": source_counts,
        "missing_record_fields": missing_fields(
            rows, ("id", "subject_term", "object_term", "predicate", "status",
                   "reviewed_by", "reviewed_at")
        ),
        "missing_evidence_fields": evidence_missing(rows),
        "duplicate_ids": duplicate_values(row.get("id") for row in rows),
        "duplicate_triple_groups": duplicate_triples,
        "duplicate_triple_group_count": len(duplicate_triples),
        "exact_surface_duplicate_triple_groups": exact_surface_duplicates,
        "exact_surface_duplicate_triple_group_count": len(exact_surface_duplicates),
        "normalization_only_collision_groups": normalization_only_collisions,
        "normalization_only_collision_group_count": len(normalization_only_collisions),
        "predicate_mapping_counts": dict(sorted(mapping_counts.items())),
        "direction_conflict_count": len(conflicts),
        "direction_conflicts": conflicts,
        "formulaic_excerpt_count": excerpt_summary_count,
        "unique_endpoint_term_count": len(unique_endpoints),
        "endpoint_term_count": len(endpoint_terms),
        "endpoint_terms_matching_dictionary": sum(term in dictionary_terms
                                                   for term in endpoint_terms),
        "endpoint_terms_not_matching_dictionary": sum(term not in dictionary_terms
                                                       for term in endpoint_terms),
        "unique_endpoint_terms_matching_dictionary": len(set(unique_endpoints) & dictionary_terms),
        "unique_endpoint_terms_not_matching_dictionary_count": len(set(unique_endpoints) - dictionary_terms),
        "endpoint_terms_not_in_dictionary": sorted(set(unique_endpoints) - dictionary_terms),
        "independently_verified_relation_count": 0,
        "claims": claims,
        "interpretation": (
            "Las relaciones se atribuyen a WordNet 3.0, pero no han sido cotejadas "
            "individualmente contra la fuente primaria. La auditoría detecta una "
            "inversión sistemática de extremos en registros part_of derivados de "
            "relaciones WordNet Meronym: el merónimo (objeto) es parte del holónimo "
            "(sujeto). No se reescriben los registros originales; se conserva la "
            "dirección propuesta en el campo audit."
        )
    }


def build(v15_path, curation_path, out_dir, manifest_v15_path=None):
    raw_v15 = v15_path.read_bytes()
    raw_curation = curation_path.read_bytes()
    v15 = json.loads(raw_v15)
    curation = json.loads(raw_curation)
    if v15.get("archive_version") != "1.5.0":
        raise ValueError(f"Expected v1.5.0, got {v15.get('archive_version')}")
    v15_integrity = copy.deepcopy(v15.get("integrity") or {})
    v15_payload = copy.deepcopy(v15)
    v15_payload.pop("integrity", None)
    v15_integrity_ok = (
        canonical_sha256(v15_payload) ==
        v15_integrity.get("payload_sha256_excluding_integrity")
    )
    if not v15_integrity_ok:
        raise ValueError("v1.5 canonical payload SHA-256 does not match its integrity block")

    entries = v15["source_data_snapshot"]["dictionary_entries"]
    entries_by_id = {entry["id"]: entry for entry in entries}
    category_rows = curation.get("categories") or []
    synonym_rows = curation.get("synonym_groups") or []
    relation_rows = curation.get("relations") or []
    dictionary_terms = {norm(entry.get("term", "")) for entry in entries}
    dictionary_terms.discard("")

    if len(entries) != EXPECTED["dictionary_entries"]:
        raise ValueError(f"Dictionary count mismatch: {len(entries)}")
    if len(category_rows) != EXPECTED["category_records"]:
        raise ValueError(f"Category count mismatch: {len(category_rows)}")
    if len(synonym_rows) != EXPECTED["synonym_groups"]:
        raise ValueError(f"Synonym group count mismatch: {len(synonym_rows)}")
    synonym_variants = sum(len(row.get("variants") or []) for row in synonym_rows)
    if synonym_variants != EXPECTED["synonym_variants"]:
        raise ValueError(f"Synonym variant count mismatch: {synonym_variants}")
    if len(relation_rows) != EXPECTED["relations"]:
        raise ValueError(f"Relation count mismatch: {len(relation_rows)}")
    if len(entries_by_id) != len(entries):
        raise ValueError("Dictionary entry IDs are not unique")
    if not unique_ids(category_rows) or not unique_ids(synonym_rows) or not unique_ids(relation_rows):
        raise ValueError("Duplicate or missing IDs detected in curation collections")

    category_audit = audit_category_records(category_rows, entries_by_id)
    synonym_audit = audit_synonyms(synonym_rows, dictionary_terms)
    relation_audit = audit_relations(relation_rows, dictionary_terms)

    category_entry_ids = {row.get("entry_id") for row in category_rows}
    unknown_category_entry_ids = sorted(category_entry_ids - set(entries_by_id))
    missing_category_entry_ids = sorted(set(entries_by_id) - category_entry_ids)
    duplicate_category_pairs = category_audit["duplicate_category_pairs"]
    all_curated_entry_ids_match = not unknown_category_entry_ids
    categories = sorted(category_audit["category_counts"])
    repeated_terms = collections.defaultdict(list)
    multiword_entries = []
    for entry in entries:
        term = str(entry.get("term", "")).strip()
        repeated_terms[norm(term)].append(entry)
        if re.search(r"\s", term):
            multiword_entries.append({
                "entry_id": entry["id"], "number": entry["number"], "term": term,
                "contains_conjunction": bool(re.search(r"\b(y|e|o|u)\b", norm(term))),
                "review_status": "needs_phrase_boundary_and_compositionality_review"
            })
    repeated = [
        {"normalized_term": term,
         "entries": [{"entry_id": entry["id"], "number": entry["number"],
                      "term": entry["term"]} for entry in group],
         "disposition": "preserve_distinct_source_entries_pending_context_review"}
        for term, group in sorted(repeated_terms.items()) if term and len(group) > 1
    ]

    historical = v15.get("dataset_audit", {}).get("historical", {})
    historical_rows = v15.get("source_data_snapshot", {}).get(
        "historical_occurrences_in_original_order", [])
    latest_historical_record = historical_rows[-1] if historical_rows else None
    v15_manifest = None
    if manifest_v15_path and manifest_v15_path.exists():
        v15_manifest = json.loads(manifest_v15_path.read_text(encoding="utf-8"))
        if v15_manifest.get("output_sha256") != sha256(raw_v15):
            raise ValueError("Downloaded v1.5 JSON does not match its artifact manifest")
        if v15_manifest.get("curation_sha256") != sha256(raw_curation):
            raise ValueError("Current curation.json differs from the curation input used for v1.5")
        if not v15_manifest.get("validation_passed"):
            raise ValueError("v1.5 manifest does not report successful validation")

    v6 = copy.deepcopy(v15)
    v6["archive_version"] = "1.6.0"
    v6["updated_date"] = v15.get("updated_date", v15.get("created_date"))
    v6["phase_14_semantic_documentary_validation"] = {
        "status": "completed_expanded_audit_with_validation_gaps_open",
        "purpose": (
            "Auditar las tres colecciones de curation.json (categorías, grupos de "
            "sinónimos y relaciones WordNet), preservando la diferencia entre "
            "asignaciones documentales, afirmaciones atribuidas a una ontología "
            "externa y relaciones verificadas independientemente."
        ),
        "input_provenance": {
            "v1_5_archive_version": v15.get("archive_version"),
            "v1_5_file_sha256": sha256(raw_v15),
            "v1_5_payload_sha256": v15_integrity.get("payload_sha256_excluding_integrity"),
            "v1_5_integrity_verified": v15_integrity_ok,
            "curation_schema_version": curation.get("schema_version"),
            "curation_file_sha256": sha256(raw_curation),
            "v1_5_manifest_verified": bool(v15_manifest)
        },
        "category_annotation_audit": {
            "record_count": len(category_rows),
            "category_count": len(categories),
            "category_names": categories,
            "category_counts": category_audit["category_counts"],
            "generic_placeholder_evidence_count": len(category_audit["generic"]),
            "non_generic_excerpt_unverified_count": len(category_audit["non_generic"]),
            "blank_or_missing_excerpt_count": len(category_audit["blank"]),
            "missing_source_metadata_record_ids": category_audit["missing_source_ids"],
            "reviewer_counts": category_audit["reviewer_counts"],
            "review_date_counts": category_audit["review_date_counts"],
            "status_counts": category_audit["status_counts"],
            "multi_category_entry_count": len(category_audit["multi_category_entries"]),
            "extra_distinct_category_assignments": sum(
                row["distinct_category_count"] - 1
                for row in category_audit["multi_category_entries"]),
            "multi_category_entries": category_audit["multi_category_entries"],
            "duplicate_category_pairs": duplicate_category_pairs,
            "unknown_entry_ids": unknown_category_entry_ids,
            "dictionary_entries_without_category_record": missing_category_entry_ids,
            "records": category_audit["records"],
            "interpretation": (
                "Los excerpt genéricos no constituyen evidencia semántica. Los "
                "excerpt no genéricos tampoco se consideran verificados hasta "
                "comprobar la fuente primaria, el contexto y su suficiencia."
            )
        },
        "category_taxonomy_audit": {
            "category_count": len(categories),
            "categories": [{"category": category,
                            "annotation_count": category_audit["category_counts"][category],
                            "definition": None, "inclusion_criteria": None,
                            "exclusion_criteria": None, "positive_examples": [],
                            "negative_examples": [],
                            "catalog_status": "operational_definition_not_present"}
                           for category in categories],
            "finding": (
                "Hay 14 etiquetas de categoría, pero curation.json no aporta "
                "definiciones operativas ni criterios de inclusión/exclusión "
                "contrastivos."
            )
        },
        "synonym_group_audit": synonym_audit,
        "wordnet_relation_audit": relation_audit,
        "relation_evidence_register": {
            "documentary_category_assignments": len(category_rows),
            "wordnet_attributed_synonym_groups": len(synonym_rows),
            "wordnet_attributed_relation_claims": len(relation_rows),
            "independently_verified_synonym_groups": 0,
            "independently_verified_relation_claims": 0,
            "dictionary_specific_semantic_relations_demonstrated": 0,
            "rule": (
                "No tratar etiquetas, coincidencia de términos, sinónimos WordNet "
                "ni relaciones WordNet importadas como relaciones culturales "
                "demostradas para las entradas del diccionario sin validar el "
                "sentido y el mapeo de cada término a su synset."
            )
        },
        "repeated_lexical_form_audit": {
            "group_count": len(repeated), "groups": repeated,
            "interpretation": (
                "La identidad ortográfica normalizada no basta para declarar "
                "duplicados semánticos ni errores de fuente."
            )
        },
        "multiword_expression_audit": {
            "entry_count": len(multiword_entries), "entries": multiword_entries,
            "conjunction_entry_count": sum(row["contains_conjunction"]
                                           for row in multiword_entries),
            "interpretation": (
                "La tokenización por espacios no prueba que cada componente "
                "tenga significado independiente en la entrada compuesta."
            )
        },
        "source_and_reviewer_audit": {
            "category_reviewers": category_audit["reviewer_counts"],
            "synonym_reviewers": synonym_audit["reviewer_counts"],
            "relation_reviewers": relation_audit["reviewer_counts"],
            "independent_human_second_review_documented": False,
            "inter_annotator_agreement": None,
            "status": "not_measurable_without_independent_blind_review",
            "note": (
                "WordNet-Auto es un identificador de revisión automatizada, no "
                "un segundo anotador humano independiente. Los estados approved "
                "son estados de los registros fuente, no prueba de validación."
            )
        },
        "historical_data_scope": {
            "number_appearances": historical.get("number_appearances"),
            "term_exposures": historical.get("term_exposures"),
            "latest_record_in_source_order": latest_historical_record,
            "source_completeness_warnings": v15.get("source_completeness_warnings", []),
            "word_exposure_warning": (
                "Las exposiciones de palabras se derivan al cruzar registros "
                "numéricos con entradas del diccionario; no son apariciones de "
                "palabras observadas en textos ni evidencia semántica independiente."
            )
        },
        "decision": {
            "further_research_required": True,
            "priority": [
                "Verificar las 503 evidencias genéricas de categoría contra fuentes primarias.",
                "Comprobar las 31 evidencias no genéricas de categoría: fuente, fecha, contexto y suficiencia.",
                "Definir operativamente las 14 categorías con criterios positivos y negativos.",
                "Revisar los 176 grupos de sinónimos contra los synsets y lemas OMW/WordNet originales.",
                "Resolver los 6 grupos con variantes duplicadas tras normalización de mayúsculas y diacríticos, preservando posibles diferencias de sentido o nombre propio.",
                "Resolver las 322 relaciones part_of con orientación invertida respecto de los tipos WordNet Meronym.",
                "Adjudicar los 6 grupos de triples de relación repetidos sin borrar la procedencia de synsets.",
                "Verificar la pertinencia de los 983 términos WordNet normalizados que no forman parte de las 413 formas del diccionario.",
                "Realizar doble anotación humana independiente y adjudicación antes de calcular acuerdo."
            ],
            "not_claimed": [
                "validación semántica independiente",
                "sinonimia demostrada para el diccionario cultural",
                "relaciones WordNet cotejadas individualmente contra la fuente primaria",
                "acuerdo entre anotadores",
                "causalidad",
                "predicción"
            ]
        },
        "technical_validation": {
            "dictionary_entries": len(entries),
            "unique_dictionary_entry_ids": len(entries_by_id),
            "category_records": len(category_rows),
            "unique_categories": len(categories),
            "all_category_entry_ids_match_dictionary": all_curated_entry_ids_match,
            "dictionary_entries_without_category_record_count": len(missing_category_entry_ids),
            "duplicate_category_pairs_count": len(duplicate_category_pairs),
            "category_ids_unique": unique_ids(category_rows),
            "synonym_groups": len(synonym_rows),
            "synonym_variants": synonym_variants,
            "synonym_ids_unique": unique_ids(synonym_rows),
            "relation_records": len(relation_rows),
            "relation_ids_unique": unique_ids(relation_rows),
            "v1_5_integrity_verified": v15_integrity_ok,
            "v1_5_manifest_verified": bool(v15_manifest),
            "structural_checks_passed": (
                len(entries) == EXPECTED["dictionary_entries"]
                and len(entries_by_id) == len(entries)
                and len(category_rows) == EXPECTED["category_records"]
                and len(categories) == 14
                and all_curated_entry_ids_match
                and not missing_category_entry_ids
                and not duplicate_category_pairs
                and unique_ids(category_rows)
                and len(synonym_rows) == EXPECTED["synonym_groups"]
                and synonym_variants == EXPECTED["synonym_variants"]
                and unique_ids(synonym_rows)
                and len(relation_rows) == EXPECTED["relations"]
                and unique_ids(relation_rows)
                and v15_integrity_ok
                and (not manifest_v15_path or bool(v15_manifest))
            ),
            "semantic_validation_complete": False,
            "known_semantic_mapping_conflicts": len(relation_audit["direction_conflicts"]),
            "known_synonym_within_group_normalized_duplicates": synonym_audit["within_group_normalized_duplicate_count"],
            "known_duplicate_relation_triple_groups": relation_audit["duplicate_triple_group_count"],
            "exact_surface_duplicate_relation_triples": relation_audit["exact_surface_duplicate_triple_group_count"],
            "normalization_only_relation_collisions": relation_audit["normalization_only_collision_group_count"]
        }
    }

    v6.pop("integrity", None)
    payload_sha = canonical_sha256(v6)
    v6["integrity"] = {
        "algorithm": "SHA-256",
        "payload_sha256_excluding_integrity": payload_sha,
        "payload_hash_definition": (
            "SHA-256 del objeto JSON superior sin la clave integrity, serializado "
            "UTF-8 con ensure_ascii=False, sort_keys=True y separators=(',',':')."
        )
    }
    final_bytes = (json.dumps(v6, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    file_sha = sha256(final_bytes)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "v1_6.json").write_bytes(final_bytes)

    manifest = {
        "artifact": "v1_6.json",
        "version": "1.6.0",
        "algorithm": "SHA-256",
        "file_size_bytes": len(final_bytes),
        "file_sha256": file_sha,
        "payload_sha256_excluding_integrity": payload_sha,
        "inputs": {
            "v1_5.json_sha256": sha256(raw_v15),
            "v1_5_payload_sha256": v15_integrity.get("payload_sha256_excluding_integrity"),
            "curation.json_sha256": sha256(raw_curation)
        },
        "structural_validation_passed": v6["phase_14_semantic_documentary_validation"]
            ["technical_validation"]["structural_checks_passed"],
        "semantic_validation_complete": False,
        "phase_14_counts": {
            "dictionary_entries": len(entries),
            "category_records": len(category_rows),
            "generic_category_evidence": len(category_audit["generic"]),
            "non_generic_category_excerpts_unverified": len(category_audit["non_generic"]),
            "synonym_groups": len(synonym_rows),
            "synonym_variants": synonym_variants,
            "wordnet_relation_claims": len(relation_rows),
            "meronym_direction_conflicts": len(relation_audit["direction_conflicts"]),
            "duplicate_relation_triple_groups": relation_audit["duplicate_triple_group_count"],
            "exact_surface_duplicate_relation_triples": relation_audit["exact_surface_duplicate_triple_group_count"],
            "normalization_only_relation_collisions": relation_audit["normalization_only_collision_group_count"],
            "unique_wordnet_endpoint_terms_not_in_dictionary": relation_audit["unique_endpoint_terms_not_matching_dictionary_count"],
            "unique_synonym_terms_not_in_dictionary": synonym_audit["term_coverage"]["unique_terms_not_matching_dictionary"],
            "synonym_within_group_normalized_duplicates": synonym_audit["within_group_normalized_duplicate_count"],
            "multi_category_entries": len(category_audit["multi_category_entries"]),
            "repeated_normalized_term_groups": len(repeated),
            "multiword_entries": len(multiword_entries)
        }
    }
    manifest_bytes = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    (out_dir / "manifest-v1_6.json").write_bytes(manifest_bytes)

    check = json.loads((out_dir / "v1_6.json").read_text(encoding="utf-8"))
    stored = check.pop("integrity")
    if canonical_sha256(check) != stored["payload_sha256_excluding_integrity"]:
        raise RuntimeError("Canonical payload SHA-256 verification failed")
    if sha256((out_dir / "v1_6.json").read_bytes()) != file_sha:
        raise RuntimeError("Full file SHA-256 verification failed")
    if not manifest["structural_validation_passed"]:
        raise RuntimeError("Structural validation failed; artifact will not be published")
    print(json.dumps({"manifest": manifest,
                      "technical_validation": v6["phase_14_semantic_documentary_validation"]
                          ["technical_validation"],
                      "relation_mapping_counts": relation_audit["predicate_mapping_counts"],
                      "relation_predicate_counts": relation_audit["predicate_counts"],
                      "synonym_duplicate_set_count": synonym_audit["duplicate_normalized_term_set_count"],
                      "shared_synonym_term_count": synonym_audit["shared_term_count"]},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--v15", type=Path, required=True)
    parser.add_argument("--curation", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--manifest-v15", type=Path)
    args = parser.parse_args()
    build(args.v15, args.curation, args.out, args.manifest_v15)
