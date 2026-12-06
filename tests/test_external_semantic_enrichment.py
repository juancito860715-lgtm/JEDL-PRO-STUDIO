from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from urllib.error import HTTPError
from unittest.mock import patch

from scripts.enrich_external_semantics import (
    build_document,
    conceptnet_records,
    fetch_conceptnet_edges,
    normalize,
    validate_document,
)


class ExternalSemanticEnrichmentTests(unittest.TestCase):
    def test_normalize_preserves_accents_and_collapses_whitespace(self):
        self.assertEqual(normalize("  GATO   TIGRE "), "gato tigre")
        self.assertEqual(normalize("árbol"), "árbol")

    def test_conceptnet_records_require_spanish_and_known_relations(self):
        edges = [
            {
                "rel": {"@id": "/r/AtLocation"},
                "start": {"label": "barco", "language": "es"},
                "end": {"label": "mar", "language": "es"},
            },
            {
                "rel": {"@id": "/r/IsA"},
                "start": {"label": "barco", "language": "es"},
                "end": {"label": "vehicle", "language": "en"},
            },
            {
                "rel": {"@id": "/r/RelatedTo"},
                "start": {"label": "barco", "language": "es"},
                "end": {"label": "puerto", "language": "es"},
            },
            {
                "rel": {"@id": "/r/Synonym"},
                "start": {"label": "barco", "language": "es"},
                "end": {"label": "buque", "language": "es"},
            },
        ]
        relations, synonyms, neighbors = conceptnet_records("barco", edges)
        self.assertEqual(relations, [{
            "source_term": "barco",
            "relation": "AtLocation",
            "target_term": "mar",
            "source": "ConceptNet: /r/AtLocation",
        }])
        self.assertEqual(synonyms, {"buque"})
        self.assertEqual(neighbors, {"mar"})

    @patch("scripts.enrich_external_semantics.wordnet_records")
    def test_build_document_uses_only_documented_edges_and_empty_narratives(self, wordnet_mock):
        wordnet_mock.return_value = (
            [{
                "source_term": "barco",
                "relation": "IsA",
                "target_term": "vehículo acuático",
                "source": "WordNet: Hypernym (barco.n.01)",
            }],
            {"navío"},
            {"vehículo acuático"},
            {"barco.n.01"},
        )
        entries = [
            {"id": f"{i:02d}", "number": f"{i % 100:02d}", "term": "barco" if i < 442 else "mar"}
            for i in range(443)
        ]
        source = {"entry_count": 443, "entries": entries}
        edges = [{
            "rel": {"@id": "/r/AtLocation"},
            "start": {"label": "barco", "language": "es"},
            "end": {"label": "mar", "language": "es"},
        }]
        document = build_document(source, edge_fetcher=lambda term: edges if term == "barco" else [])
        validate_document(document, expected_terms=2)
        self.assertEqual(document["metadata"]["total_terms_processed"], 443)
        self.assertFalse(document["metadata"]["inference_used"])
        self.assertEqual(document["sk17_18_19_narrative_chains"], [])
        self.assertIn("ConceptNet: /r/AtLocation", {r["source"] for r in document["sk07_relations"]})
        self.assertIn("WordNet: Hypernym (barco.n.01)", {r["source"] for r in document["sk07_relations"]})
        self.assertEqual(document["sk21_semantic_density"][0]["degree_centrality"], 1.0)


    def test_conceptnet_uses_ten_second_timeout_and_skips_http_429(self):
        seen = {}

        def opener(request, timeout):
            seen["timeout"] = timeout
            raise HTTPError(request.full_url, 429, "Too Many Requests", None, None)

        self.assertEqual(fetch_conceptnet_edges("gato", timeout=10, opener=opener), [])
        self.assertEqual(seen["timeout"], 10)

    @patch("scripts.enrich_external_semantics.wordnet_records")
    def test_checkpoint_is_written_after_processing_443_entries(self, wordnet_mock):
        wordnet_mock.return_value = ([], set(), set(), set())
        entries = [{"id": str(i), "term": "gato"} for i in range(443)]
        with tempfile.TemporaryDirectory() as directory:
            checkpoint = Path(directory) / "checkpoint.json"
            build_document({"entries": entries}, edge_fetcher=lambda term: [],
                           checkpoint_path=checkpoint)
            saved = json.loads(checkpoint.read_text(encoding="utf-8"))
            self.assertEqual(saved["processed_entries"], 443)
            self.assertIn("gato", saved["term_data"])

    def test_validator_rejects_missing_provenance(self):
        document = {
            "schema_version": "2.0.0",
            "source": "ConceptNet_MIT_WordNet_Princeton",
            "sk04_synonyms": [],
            "sk07_relations": [{
                "source_term": "barco", "relation": "AtLocation",
                "target_term": "mar", "source": "",
            }],
            "sk17_18_19_narrative_chains": [],
            "sk21_semantic_density": [],
            "metadata": {
                "total_terms_processed": 443,
                "database_sources": ["ConceptNet 5.8", "WordNet 3.0"],
                "inference_used": False,
            },
        }
        with self.assertRaises(ValueError):
            validate_document(document)


if __name__ == "__main__":
    unittest.main()
