import unittest
from semantic_engine import SemanticEngine
def row(n,i,t,c=""): return {"number":n,"id":i,"term":t,"category":c}
class EngineTests(unittest.TestCase):
    def setUp(self):
        self.e=SemanticEngine([row("04","04-1","gato"),row("04","04-2","boca"),row("04","04-3","soldado"),row("04","04-4","llave"),row("04","04-5","vela"),row("04","04-6","militar"),row("51","51-1","soldado"),row("01","01-1","sol")])
    def test_lookup_and_narrative(self):
        self.assertEqual(len(self.e.meanings("04")),6); self.assertIn("gato",self.e.narrative("04"))
    def test_normalization_and_polysemy(self):
        self.assertEqual(self.e.normalize_term(" SÓLDADO "), "soldado"); self.assertEqual(self.e.polysemy()["soldado"],["04","51"])
    def test_relations_and_graph(self):
        self.assertEqual(self.e.neighbors("04"),["51"]); self.assertEqual(self.e.connected_component("04"),["04","51"])
    def test_context(self):
        hits=self.e.analyze_context("El SOLDADO usa una llave")
        self.assertEqual({x["number"] for x in hits},{"04","51"})
    def test_synonyms_are_curated(self):
        e=SemanticEngine([row("02","2-1","automóvil"),row("03","3-1","coche")],{"automóvil":["coche"]})
        self.assertEqual(e.relations[0]["type"],"curated_synonym")
    def test_temporal(self):
        self.e.add_observation("2026-12-04","04","registro")
        self.assertEqual(len(self.e.observations_between("2026-12-01","2026-12-31")),1)
        with self.assertRaises(ValueError): self.e.add_observation("04/12/26","04","mal")
    def test_validation(self):
        self.assertEqual(self.e.audit()["number_count"],3)
if __name__=="__main__": unittest.main()
