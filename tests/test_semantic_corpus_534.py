import unittest
from pathlib import Path

from scripts.audit_semantic_corpus_534 import build_audit_report


ROOT = Path(__file__).resolve().parents[1]


class FullSemanticCorpusRuntimeTests(unittest.TestCase):
    def test_534_curation_records_and_all_16_skills_over_full_corpus(self):
        report = build_audit_report(
            ROOT / "data/semantic-dictionary/source.json",
            ROOT / "data/semantic-dictionary/curation.json",
        )
        self.assertEqual(report["source"]["entry_count"], 443)
        self.assertEqual(report["curation"]["category_assignments"], 534)
        self.assertEqual(report["curation"]["unique_entries_classified"], 443)
        self.assertEqual(report["curation"]["unclassified_entries"], 0)
        self.assertEqual(report["curation"]["category_count"], 14)
        self.assertEqual(report["curation"]["synonym_groups"], 0)
        self.assertEqual(report["curation"]["automatic_synonym_candidates"], 176)
        self.assertEqual(report["curation"]["automatic_synonym_overlap_terms"], 61)
        self.assertEqual(report["curation"]["automatic_synonym_groups_with_internal_duplicates"], 6)
        self.assertEqual(report["curation"]["relations"], 0)
        self.assertEqual(report["curation"]["automatic_relation_candidates"], 1439)
        self.assertEqual(report["curation"]["automatic_relation_duplicate_term_triples"], 8)
        self.assertFalse(report["curation"]["automatic_reference_candidates_loaded"])
        self.assertEqual(report["runtime"]["registered_skills"], 16)
        self.assertEqual(report["runtime"]["executed_skills"], 16)
        self.assertEqual(report["runtime"]["passed_skills"], 16)
        self.assertEqual(report["runtime"]["failed_skills"], 0)
        self.assertEqual(report["runtime"]["pairwise_number_comparisons"], 4950)
        self.assertTrue(report["source"]["unchanged"])
        self.assertTrue(report["curation"]["unchanged"])


if __name__ == "__main__":
    unittest.main()
