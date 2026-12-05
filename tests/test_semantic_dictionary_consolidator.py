from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from scripts.consolidar_semantic_dictionary import (
    ConsolidationError,
    consolidate,
    extract_batches,
    load_source,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/semantic-dictionary/source.json"
CURATION = ROOT / "data/semantic-dictionary/curation.json"


class SemanticDictionaryConsolidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.batches = self.root / "lotes"
        self.batches.mkdir()
        self.source_data = json.loads(SOURCE.read_text(encoding="utf-8"))
        self._write_batches()

    def tearDown(self):
        self.temp.cleanup()

    def _assignment(self, row, index):
        return {
            "source_id": row["id"],
            "source_index": index,
            "number": row["number"],
            "term": row["term"],
            "categories": ["animales"],
            "status": "clasificado",
        }

    def _write_batches(self):
        source_rows = self.source_data["entries"]
        indexed = [
            self._assignment(row, index)
            for index, row in enumerate(source_rows)
            if row["id"] != "10-06"
        ]
        for batch_number in range(1, 10):
            assignments = indexed[batch_number - 1::9]
            path = self.batches / f"lote{batch_number}.json"
            path.write_text(
                json.dumps({"category_assignments": assignments}, ensure_ascii=False),
                encoding="utf-8",
            )

    def _read_batch(self, number):
        path = self.batches / f"lote{number}.json"
        return json.loads(path.read_text(encoding="utf-8"))

    def _write_batch(self, number, data):
        path = self.batches / f"lote{number}.json"
        path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    def test_full_443_entry_consolidation_and_source_identity(self):
        source_before = SOURCE.read_bytes()
        curation_before = CURATION.read_bytes()
        candidate_path = self.root / "curation-candidates.json"
        audit_path = self.root / "consolidado_completo.json"

        candidate, audit = consolidate(SOURCE, self.batches, candidate_path, audit_path)

        assignments = candidate["category_assignments"]
        self.assertEqual(len(assignments), 443)
        self.assertEqual([item["source_index"] for item in assignments], list(range(443)))
        self.assertEqual(len({item["source_id"] for item in assignments}), 443)

        recovered = next(item for item in assignments if item["source_id"] == "10-06")
        self.assertEqual(recovered["source_index"], 50)
        self.assertEqual(recovered["number"], "10")
        self.assertEqual(recovered["term"], "lancha")
        self.assertTrue(recovered["corrected"])
        self.assertFalse(recovered["engine_approved"])

        self.assertEqual(audit["corrections"]["declared"], 30)
        self.assertEqual(audit["corrections"]["processed"], 30)
        self.assertEqual(audit["summary"]["total"], 443)
        self.assertEqual(
            audit["summary"]["clasificados"]
            + audit["summary"]["revision_con_categoria"]
            + audit["summary"]["revision_sin_categoria"],
            443,
        )
        self.assertFalse(audit["motor_compatibility"]["directly_loadable_as_curation_json"])
        self.assertTrue(audit["motor_compatibility"]["existing_curation_json_overwritten"] is False)
        self.assertEqual(SOURCE.read_bytes(), source_before)
        self.assertEqual(CURATION.read_bytes(), curation_before)
        self.assertTrue(candidate_path.exists())
        self.assertTrue(audit_path.exists())

    def test_duplicate_source_id_is_rejected_before_overwrite(self):
        first = self._read_batch(1)["category_assignments"][0]
        second_batch = self._read_batch(2)
        second_batch["category_assignments"].append(dict(first))
        self._write_batch(2, second_batch)
        source, _ = load_source(SOURCE)

        with self.assertRaisesRegex(ConsolidationError, "duplicado detectado"):
            extract_batches(self.batches, source)

    def test_term_mismatch_against_source_is_rejected(self):
        batch = self._read_batch(1)
        batch["category_assignments"][0]["term"] = "término alterado"
        self._write_batch(1, batch)
        source, _ = load_source(SOURCE)

        with self.assertRaisesRegex(ConsolidationError, "term no coincide"):
            extract_batches(self.batches, source)

    def test_invalid_category_is_rejected_and_outputs_are_not_written(self):
        batch = self._read_batch(1)
        target = next(
            item for item in batch["category_assignments"]
            if item["source_id"] == "01-01"
        )
        target["categories"] = ["categoria_inventada"]
        self._write_batch(1, batch)

        candidate_path = self.root / "candidate.json"
        audit_path = self.root / "audit.json"
        candidate_path.write_text("candidate sentinel", encoding="utf-8")
        audit_path.write_text("audit sentinel", encoding="utf-8")

        with self.assertRaisesRegex(ConsolidationError, "categorías no válidas"):
            consolidate(SOURCE, self.batches, candidate_path, audit_path)

        self.assertEqual(candidate_path.read_text(encoding="utf-8"), "candidate sentinel")
        self.assertEqual(audit_path.read_text(encoding="utf-8"), "audit sentinel")

    def test_invalid_status_is_rejected(self):
        batch = self._read_batch(1)
        target = next(
            item for item in batch["category_assignments"]
            if item["source_id"] == "01-01"
        )
        target["status"] = "estado_inventado"
        self._write_batch(1, batch)

        with self.assertRaisesRegex(ConsolidationError, "estado inválido"):
            consolidate(
                SOURCE,
                self.batches,
                self.root / "candidate.json",
                self.root / "audit.json",
            )

    def test_source_index_mismatch_is_rejected(self):
        batch = self._read_batch(1)
        batch["category_assignments"][0]["source_index"] += 1
        self._write_batch(1, batch)
        source, _ = load_source(SOURCE)

        with self.assertRaisesRegex(ConsolidationError, "source_index no coincide"):
            extract_batches(self.batches, source)

    def test_missing_mandatory_correction_target_is_rejected(self):
        for batch_number in range(1, 10):
            batch = self._read_batch(batch_number)
            batch["category_assignments"] = [
                item for item in batch["category_assignments"]
                if item["source_id"] != "07-03"
            ]
            self._write_batch(batch_number, batch)

        with self.assertRaisesRegex(ConsolidationError, "corrección obligatoria 07-03"):
            consolidate(
                SOURCE,
                self.batches,
                self.root / "candidate.json",
                self.root / "audit.json",
            )


if __name__ == "__main__":
    unittest.main()
