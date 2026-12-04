import json
import tempfile
import unittest
from pathlib import Path

from scripts.audit_semantic_skill_runtime import EXPECTED_SKILLS, build_audit_report


class SemanticSkillAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / "source.json"
        self.curation = self.root / "curation.json"
        self.source.write_text(json.dumps({
            "entry_count": 4,
            "entries": [
                {"id": "01-01", "number": "01", "term": "gato", "category": ""},
                {"id": "01-02", "number": "01", "term": "boca", "category": ""},
                {"id": "02-01", "number": "02", "term": "gato", "category": ""},
                {"id": "03-01", "number": "03", "term": "llave", "category": ""},
            ],
        }, ensure_ascii=False), encoding="utf-8")
        self.curation.write_text(json.dumps({
            "schema_version": "1.0.0",
            "categories": [],
            "synonym_groups": [],
            "relations": [],
        }), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_executes_all_sixteen_skills_and_preserves_inputs(self):
        source_before = self.source.read_bytes()
        curation_before = self.curation.read_bytes()
        report = build_audit_report(self.source, self.curation)

        self.assertEqual(report["runtime"]["registered_skill_count"], 16)
        self.assertEqual(report["runtime"]["executed_skill_count"], 16)
        self.assertEqual(report["runtime"]["passed_skill_count"], 16)
        self.assertEqual(report["runtime"]["failed_skill_count"], 0)
        self.assertEqual(
            [item["id"] for item in report["runtime"]["skill_catalog"]],
            EXPECTED_SKILLS,
        )
        self.assertTrue(report["source_snapshot"]["unchanged"])
        self.assertTrue(report["curation_manifest"]["unchanged"])
        self.assertEqual(self.source.read_bytes(), source_before)
        self.assertEqual(self.curation.read_bytes(), curation_before)
        self.assertFalse(report["predictive_evaluation"])
        self.assertFalse(report["historical_draw_data_loaded"])

    def test_report_is_deterministic(self):
        first = build_audit_report(self.source, self.curation)
        second = build_audit_report(self.source, self.curation)
        self.assertEqual(first, second)

    def test_empty_dictionary_is_rejected(self):
        self.source.write_text(json.dumps({"entry_count": 0, "entries": []}), encoding="utf-8")
        with self.assertRaises(ValueError):
            build_audit_report(self.source, self.curation)


if __name__ == "__main__":
    unittest.main()
