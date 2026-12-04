import json, unittest
from pathlib import Path
from semantic_engine import SemanticEngine

class SourceSnapshotIntegrationTests(unittest.TestCase):
    def test_original_workbook_snapshot(self):
        path=Path("data/semantic-dictionary/source.json")
        data=json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(data["source_file"],"Diccionario_Semantico_Numerico_00-99.xlsx")
        self.assertEqual(data["entry_count"],443)
        engine=SemanticEngine.from_json(path)
        audit=engine.audit()
        self.assertEqual(audit["number_count"],100)
        self.assertEqual(audit["entry_count"],443)
        self.assertEqual(audit["missing_numbers"],[])
        self.assertEqual([x["term"] for x in engine.meanings("04")],["gato","boca","soldado","llave","vela","militar"])
        self.assertEqual(engine.neighbors("04"),["51"])
        self.assertEqual(engine.neighbors("01"),["25"])
        self.assertEqual(audit["empty_categories"],443)

if __name__=="__main__": unittest.main()
