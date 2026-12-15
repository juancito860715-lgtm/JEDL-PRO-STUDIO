import json
import unittest
from pathlib import Path
from build_relation_views import ALLOWED_RELATION_TYPES, build_views, reconstruct_from_view, validate_registry

ROOT = Path(__file__).resolve().parents[2]
PILOT = ROOT / "data/semantic-dictionary/relation_instances_v0.1.3.json"

class RelationViewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = json.loads(PILOT.read_text(encoding="utf-8"))
        cls.view = build_views(cls.registry)
        cls.expected = cls.registry["relation_instances"]

    def test_pilot_has_24_unique_canonical_relations(self):
        ids = [r["id"] for r in self.expected]
        self.assertEqual(len(ids), 24)
        self.assertEqual(len(ids), len(set(ids)))

    def test_registry_relation_types_match_schema_vocabulary(self):
        schema = json.loads((ROOT / "schemas/hsc_relation_instance_registry.schema.json").read_text(encoding="utf-8"))
        allowed = set(schema["properties"]["relation_instances"]["items"]["properties"]["relation_type"]["enum"])
        self.assertEqual(ALLOWED_RELATION_TYPES, allowed)
        self.assertEqual(schema["properties"]["schema_version"]["const"], self.registry["schema_version"])
        self.assertTrue({r["relation_type"] for r in self.expected} <= allowed)

    def test_desafio_popular_category_is_canonical(self):
        relation = next(r for r in self.expected if r["id"] == "HSC-R-0024")
        self.assertEqual(relation["relation_type"], "contextual_association")
        self.assertEqual(relation["participants"][0]["entity_id"], "entry:96-01")
        self.assertEqual(relation["participants"][1]["entity_id"], "concept:tragedia")
        self.assertEqual(relation["epistemic_status"], "documented_by_investigator")

    def test_registry_integrity(self):
        validate_registry(self.registry)

    def test_hypergraph_exact_reconstruction(self):
        self.assertEqual(reconstruct_from_view(self.view, "hypergraph"), self.expected)

    def test_graph_exact_reconstruction_for_binary_pilot(self):
        binary_expected = [r for r in self.expected if r["arity"] == 2]
        self.assertEqual(reconstruct_from_view(self.view, "graph"), binary_expected)
        self.assertEqual(len(self.view["graph"]["nonprojected_nary_relation_ids"]), 0)

    def test_tensor_exact_reconstruction(self):
        self.assertEqual(reconstruct_from_view(self.view, "tensor"), self.expected)

    def test_context_and_provenance_survive_all_views(self):
        for kind in ("graph", "hypergraph", "tensor"):
            rebuilt = reconstruct_from_view(self.view, kind)
            self.assertEqual(
                {r["id"]: (r["context_ids"], r["provenance"]) for r in rebuilt},
                {r["id"]: (r["context_ids"], r["provenance"]) for r in self.expected},
            )

    def test_no_double_count_across_projection_families(self):
        accounting = self.view["evidence_accounting"]
        self.assertEqual(accounting["canonical_relation_count"], 24)
        self.assertEqual(accounting["nary_relation_count"], 0)
        self.assertEqual(accounting["graph_edge_count"], 24)
        self.assertEqual(accounting["hyperedge_count"], 24)
        self.assertEqual(len({r["evidence_unit_id"] for r in self.view["graph"]["edges"]}), 24)
        self.assertEqual(len({r["evidence_unit_id"] for r in self.view["hypergraph"]["hyperedges"]}), 24)
        self.assertEqual(len(self.view["tensor"]["entries"]), 25)
        self.assertEqual(len({r["evidence_unit_id"] for r in self.view["tensor"]["entries"]}), 24)

    def test_parallel_relations_are_not_collapsed(self):
        mar_relations = [r for r in self.expected if r["participants"][0]["entity_id"] == "entry:05-02"]
        self.assertEqual(len(mar_relations), 2)
        projected = [r for r in self.view["hypergraph"]["hyperedges"] if r["participants"][0]["entity_id"] == "entry:05-02"]
        self.assertEqual({r["id"] for r in projected}, {r["id"] for r in mar_relations})

    def test_distinct_contexts_are_not_merged(self):
        taza = [r for r in reconstruct_from_view(self.view, "tensor") if r["id"] in {"HSC-R-0013", "HSC-R-0014"}]
        self.assertEqual({tuple(r["context_ids"]) for r in taza}, {("context:taza_mierda",), ("context:taza_bebida",)})

    def test_nary_relations_are_not_clique_expanded(self):
        synthetic = json.loads(json.dumps(self.registry))
        base = synthetic["relation_instances"][0]
        nary = json.loads(json.dumps(base))
        nary["id"] = "HSC-R-SYN-NARY"
        nary["arity"] = 3
        nary["participants"].append({"entity_id": "entry:02-04", "role": "third"})
        synthetic["relation_instances"] = [nary]
        view = build_views(synthetic)
        self.assertEqual(len(view["graph"]["edges"]), 0)
        self.assertEqual(len(view["hypergraph"]["hyperedges"]), 1)
        self.assertEqual(len(view["hypergraph"]["hyperedges"][0]["members"]), 3)
        self.assertIsNone(view["tensor"]["entries"][0]["coordinate"])
        self.assertEqual(len(view["hypergraph"]["incidence"]), 3)

if __name__ == "__main__":
    unittest.main()
