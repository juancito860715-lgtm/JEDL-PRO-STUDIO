import json
import tempfile
import unittest
from pathlib import Path

from semantic_engine import SemanticEngine, SkillRuntime
from semantic_engine.curation import audit_curation


def source_fixture():
    return {
        "entry_count": 2,
        "entries": [
            {"id": "04-01", "number": "04", "term": "gato"},
            {"id": "04-02", "number": "04", "term": "boca"},
        ],
    }


def evidence():
    return {
        "source_type": "reference",
        "source_name": "Diccionario de referencia",
        "locator": "entrada gato, sección 1",
        "excerpt": "Texto documental que respalda esta anotación.",
    }


def reviewed(**extra):
    return {
        "status": "approved",
        "reviewed_by": "revisor-prueba",
        "reviewed_at": "2026-12-04",
        "evidence": evidence(),
        **extra,
    }


class SemanticCurationTests(unittest.TestCase):
    def test_empty_manifest_is_valid_and_reports_unclassified_entries(self):
        report = audit_curation(source_fixture(), {
            "schema_version": "1.0.0",
            "categories": [],
            "synonym_groups": [],
            "relations": [],
        })
        self.assertEqual(report["source_entry_count"], 2)
        self.assertEqual(report["entries_without_categories"], 2)
        self.assertEqual(report["approved_synonym_groups"], 0)
        self.assertFalse(report["source_dictionary_modified"])
        self.assertFalse(report["inference_used"])

    def test_approved_records_require_and_count_provenance(self):
        manifest = {
            "schema_version": "1.0.0",
            "categories": [{
                "id": "cat-001", "entry_id": "04-01",
                "category": "animal", **reviewed(),
            }],
            "synonym_groups": [{
                "id": "syn-001", "canonical": "gato doméstico",
                "variants": ["felino doméstico"], **reviewed(),
            }],
            "relations": [{
                "id": "rel-001", "subject_entry_id": "04-01",
                "predicate": "associated_with", "object_entry_id": "04-02",
                **reviewed(),
            }],
        }
        report = audit_curation(source_fixture(), manifest)
        self.assertEqual(report["approved_category_assignments"], 1)
        self.assertEqual(report["entries_with_categories"], 1)
        self.assertEqual(report["approved_synonym_groups"], 1)
        self.assertEqual(report["approved_relations"], 1)
        self.assertEqual(report["curation_records_total"], 3)

    def test_unreviewed_or_missing_evidence_is_rejected(self):
        record = {
            "id": "cat-001", "entry_id": "04-01", "category": "animal",
            "status": "draft", "reviewed_by": "reviewer",
            "reviewed_at": "2026-12-04", "evidence": evidence(),
        }
        with self.assertRaisesRegex(ValueError, "status='approved'"):
            audit_curation(source_fixture(), {
                "schema_version": "1.0.0", "categories": [record],
                "synonym_groups": [], "relations": [],
            })

    def test_unknown_source_ids_and_duplicate_categories_are_rejected(self):
        base = reviewed()
        unknown = {
            "schema_version": "1.0.0",
            "categories": [{
                "id": "cat-001", "entry_id": "99-99",
                "category": "animal", **base,
            }],
            "synonym_groups": [], "relations": [],
        }
        with self.assertRaisesRegex(ValueError, "unknown source entry"):
            audit_curation(source_fixture(), unknown)

        duplicate = {
            "schema_version": "1.0.0",
            "categories": [
                {"id": "cat-001", "entry_id": "04-01", "category": "animal", **reviewed()},
                {"id": "cat-002", "entry_id": "04-01", "category": "animal", **reviewed()},
            ],
            "synonym_groups": [], "relations": [],
        }
        with self.assertRaisesRegex(ValueError, "duplicate category"):
            audit_curation(source_fixture(), duplicate)

    def test_ambiguous_synonym_membership_and_invalid_relations_are_rejected(self):
        shared = reviewed()
        manifest = {
            "schema_version": "1.0.0",
            "categories": [],
            "synonym_groups": [
                {"id": "syn-001", "canonical": "gato", "variants": ["felino"], **shared},
                {"id": "syn-002", "canonical": "felino", "variants": ["minino"], **reviewed()},
            ],
            "relations": [],
        }
        with self.assertRaisesRegex(ValueError, "multiple groups"):
            audit_curation(source_fixture(), manifest)

        bad_relation = {
            "schema_version": "1.0.0", "categories": [], "synonym_groups": [],
            "relations": [{
                "id": "rel-001", "subject_entry_id": "04-01",
                "predicate": "predicts", "object_entry_id": "04-02", **shared,
            }],
        }
        with self.assertRaisesRegex(ValueError, "not an allowed relation"):
            audit_curation(source_fixture(), bad_relation)


    def test_wordnet_auto_records_remain_candidates_not_active_evidence(self):
        source = source_fixture()
        automatic = {
            **reviewed(reviewed_by="WordNet-Auto"),
            "evidence": {
                "source_type": "reference",
                "source_name": "WordNet 3.0",
                "locator": "candidate synset reference",
                "excerpt": "Automatic candidate record; not author-adjudicated.",
            },
        }
        manifest = {
            "schema_version": "1.0.0",
            "categories": [],
            "synonym_groups": [{
                "id": "syn-auto-001", "canonical": "gato",
                "variants": ["minino"], **automatic,
            }],
            "relations": [{
                "id": "rel-auto-001", "subject_term": "gato",
                "predicate": "associated_with", "object_term": "boca",
                **automatic,
            }],
        }
        report = audit_curation(source, manifest)
        self.assertEqual(report["approved_synonym_groups"], 0)
        self.assertEqual(report["automatic_synonym_candidates"], 1)
        self.assertEqual(report["approved_relations"], 0)
        self.assertEqual(report["automatic_relation_candidates"], 1)

        with tempfile.TemporaryDirectory() as directory:
            source_path = Path(directory) / "source.json"
            curation_path = Path(directory) / "curation.json"
            source_path.write_text(json.dumps(source), encoding="utf-8")
            curation_path.write_text(json.dumps(manifest), encoding="utf-8")
            engine = SemanticEngine.from_json(source_path, curation_path=curation_path)
            runtime = SkillRuntime(engine)
            self.assertIsNone(runtime.execute("SK04", {"term": "minino"}))
            self.assertEqual(engine.curated_relations, [])
            self.assertFalse(any(item.get("source") == "curated" for item in runtime.execute("SK07")))
            self.assertEqual(engine.audit()["curated_synonym_terms"], 0)
            self.assertEqual(engine.audit()["curated_relations"], 0)

    def test_source_integrity_is_checked_before_curation(self):
        source = source_fixture()
        source["entry_count"] = 7
        with self.assertRaisesRegex(ValueError, "entry_count"):
            audit_curation(source, {
                "schema_version": "1.0.0", "categories": [],
                "synonym_groups": [], "relations": [],
            })


    def test_reviewed_curation_is_loaded_by_engine_and_runtime(self):
        source = {
            "schema_version": "1.0.0",
            "entry_count": 2,
            "entries": [
                {"id": "04-01", "number": "04", "term": "gato", "category": ""},
                {"id": "51-01", "number": "51", "term": "minino", "category": ""},
            ],
        }
        manifest = {
            "schema_version": "1.0.0",
            "categories": [{
                "id": "cat-001", "entry_id": "04-01",
                "category": "animal", **reviewed(),
            }],
            "synonym_groups": [{
                "id": "syn-001", "canonical": "gato",
                "variants": ["minino"], **reviewed(),
            }],
            "relations": [{
                "id": "rel-001", "subject_entry_id": "04-01",
                "predicate": "associated_with", "object_entry_id": "51-01",
                **reviewed(),
            }],
        }
        with tempfile.TemporaryDirectory() as directory:
            source_path = Path(directory) / "source.json"
            curation_path = Path(directory) / "curation.json"
            source_path.write_text(json.dumps(source), encoding="utf-8")
            curation_path.write_text(json.dumps(manifest), encoding="utf-8")
            engine = SemanticEngine.from_json(source_path, curation_path=curation_path)
            runtime = SkillRuntime(engine)

            self.assertEqual(runtime.execute("SK04", {"term": "minino"}), "gato")
            self.assertEqual(runtime.execute("SK06"), {"animal": ["04"]})
            relation = next(item for item in runtime.execute("SK07") if item["type"] == "associated_with")
            self.assertEqual(relation["entry_ids"], ["04-01", "51-01"])
            self.assertEqual(relation["provenance"]["source_name"], "Diccionario de referencia")
            self.assertTrue(relation["directed"])
            self.assertEqual(runtime.execute("SK08", {"number": "04"})["neighbors"], ["51"])
            self.assertTrue(runtime.execute("SK15", {"left": "04", "right": "51"})["connected"])
            audit = engine.audit()
            self.assertEqual(audit["empty_categories"], 1)
            self.assertEqual(audit["curated_category_assignments"], 1)
            self.assertEqual(audit["curated_synonym_terms"], 2)
            self.assertEqual(audit["curated_relations"], 1)


    def test_audit_counts_only_synonym_terms_from_curation(self):
        source = source_fixture()
        manifest = {
            "schema_version": "1.0.0",
            "categories": [],
            "synonym_groups": [],
            "relations": [],
        }
        with tempfile.TemporaryDirectory() as directory:
            source_path = Path(directory) / "source.json"
            curation_path = Path(directory) / "curation.json"
            source_path.write_text(json.dumps(source), encoding="utf-8")
            curation_path.write_text(json.dumps(manifest), encoding="utf-8")

            configured_only = SemanticEngine.from_json(
                source_path,
                synonyms={"gato": ["minino"]},
                curation_path=curation_path,
            )
            self.assertEqual(len(configured_only.synonyms), 2)
            self.assertEqual(configured_only.audit()["curated_synonym_terms"], 0)

            manifest["synonym_groups"] = [{
                "id": "syn-001",
                "canonical": "gato",
                "variants": ["felino"],
                **reviewed(),
            }]
            curation_path.write_text(json.dumps(manifest), encoding="utf-8")
            curated = SemanticEngine.from_json(
                source_path,
                synonyms={"gato": ["minino"]},
                curation_path=curation_path,
            )
            self.assertEqual(curated.audit()["curated_synonym_terms"], 2)


if __name__ == "__main__":
    unittest.main()
