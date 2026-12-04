import os,unittest
from semantic_engine import SemanticEngine
class WorkbookTests(unittest.TestCase):
    @unittest.skipUnless(os.getenv("SEMANTIC_WORKBOOK"),"real workbook not supplied to this workflow run")
    def test_original_workbook_baseline(self):
        e=SemanticEngine.from_excel(os.environ["SEMANTIC_WORKBOOK"])
        a=e.audit()
        self.assertEqual(a["number_count"],100)
        self.assertEqual(a["entry_count"],443)
        self.assertEqual(a["missing_numbers"],[])
        self.assertEqual(len(e.meanings("04")),6)
if __name__=="__main__":unittest.main()
