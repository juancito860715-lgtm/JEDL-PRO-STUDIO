import json
import tempfile
import unittest
from pathlib import Path

from semantic_engine import SemanticEngine, SkillRuntime


def row(number, identifier, term, category=""):
    return {"number": number, "id": identifier, "term": term, "category": category}


class SkillRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.engine = SemanticEngine([
            row("04", "04-1", "gato"), row("04", "04-2", "boca"),
            row("04", "04-3", "soldado"), row("04", "04-4", "llave"),
            row("04", "04-5", "vela"), row("04", "04-6", "militar"),
            row("51", "51-1", "soldado"), row("02", "02-1", "automóvil"),
            row("03", "03-1", "coche"),
        ], synonyms={"automóvil": ["coche"]})
        self.runtime = SkillRuntime(self.engine)

    def test_all_skills_are_registered_and_executable(self):
        skills = self.runtime.list_skills()
        self.assertEqual(len(skills), 16)
        self.assertEqual(len({item["id"] for item in skills}), 16)
        for item in skills:
            self.assertTrue(item["name"] and item["description"])
            self.assertIn("required_inputs", item)

    def test_lookup_and_source_preservation(self):
        self.assertEqual(len(self.runtime.execute("SK01", {"number": "4"})), 6)
        self.assertEqual(len(self.runtime.execute("SK02")), 9)

    def test_normalization_and_synonym(self):
        self.assertEqual(self.runtime.execute("SK03", {"text": " SÓLDADO "}), "soldado")
        self.assertEqual(self.runtime.execute("SK04", {"term": "coche"}), "automovil")

    def test_polysemy_taxonomy_and_relations(self):
        self.assertIn("soldado", self.runtime.execute("SK05"))
        self.assertEqual(self.runtime.execute("SK06"), {})
        self.assertTrue(self.runtime.execute("SK07"))

    def test_graph_neighbors_and_component(self):
        self.assertEqual(self.runtime.execute("SK08", {"number": "04"})["neighbors"], ["51"])
        self.assertEqual(self.runtime.execute("SK08", {"number": "04", "mode": "component"})["component"], ["04", "51"])

    def test_context_and_narrative(self):
        hits = self.runtime.execute("SK09", {"text": "El SOLDADO usa una llave"})
        self.assertEqual({hit["number"] for hit in hits}, {"04", "51"})
        self.assertIn("gato", self.runtime.execute("SK11", {"number": "04"}))

    def test_temporal_add_and_list(self):
        saved = self.runtime.execute("SK10", {"action": "add", "date": "2026-12-04", "number": "04", "note": "registro"})
        self.assertTrue(saved["saved"])
        listed = self.runtime.execute("SK10", {"action": "list", "start": "2026-12-01", "end": "2026-12-31"})
        self.assertEqual(len(listed), 1)

    def test_audit_and_search(self):
        self.assertEqual(self.runtime.execute("SK12")["entry_count"], 9)
        self.assertEqual(self.runtime.execute("SK13", {"query": "sold"})[0]["term"], "soldado")
        self.assertEqual(self.runtime.execute("SK13", {"query": "soldado", "mode": "exact"})[0]["number"], "04")

    def test_compare_and_explain_relation(self):
        compared = self.runtime.execute("SK14", {"left": "04", "right": "51"})
        self.assertTrue(compared["relation_found"])
        self.assertEqual(compared["shared_meanings"][0]["type"], "exact_match")
        explained = self.runtime.execute("SK15", {"left": "04", "right": "51"})
        self.assertTrue(explained["connected"])
        self.assertEqual(explained["evidence"][0]["evidence"], "soldado")

    def test_batch_lookup(self):
        result = self.runtime.execute("SK16", {"numbers": ["04", 51]})
        self.assertEqual([item["number"] for item in result], ["04", "51"])

    def test_validation(self):
        with self.assertRaises(ValueError):
            self.runtime.execute("SK01", {})
        with self.assertRaises(TypeError):
            self.runtime.execute("SK01", [])
        with self.assertRaises(TypeError):
            self.runtime.execute("SK01", "")
        with self.assertRaises(ValueError):
            self.runtime.execute("SK01", {"number": "004"})
        with self.assertRaises(KeyError):
            self.runtime.execute("SK99")
        with self.assertRaises(ValueError):
            self.runtime.execute("SK13", {"query": "!!!"})

    def test_observations_persist_across_engine_instances(self):
        with tempfile.TemporaryDirectory() as directory:
            store = Path(directory) / "state" / "observations.json"
            first = SemanticEngine([row("04", "04-1", "gato")], observations_path=store)
            first.add_observation("2026-12-04", "4", "nota de prueba")
            second = SemanticEngine([row("04", "04-1", "gato")], observations_path=store)
            self.assertEqual(second.observations_between("2026-12-04", "2026-12-04"), [
                {"date": "2026-12-04", "number": "04", "note": "nota de prueba"}
            ])
            saved = json.loads(store.read_text(encoding="utf-8"))
            self.assertEqual(saved["schema_version"], 1)
            self.assertEqual(len(saved["observations"]), 1)

    def test_observation_store_rejects_invalid_contract(self):
        with tempfile.TemporaryDirectory() as directory:
            store = Path(directory) / "observations.json"
            store.write_text('{"schema_version": 9, "observations": []}', encoding="utf-8")
            with self.assertRaises(ValueError):
                SemanticEngine([row("04", "04-1", "gato")], observations_path=store)

    def test_observation_validation_is_strict(self):
        with self.assertRaises(ValueError):
            self.engine.add_observation("20261204", "04", "fecha no canónica")
        with self.assertRaises(ValueError):
            self.engine.add_observation("2026-12-04", "100", "fuera de rango")


if __name__ == "__main__":
    unittest.main()
