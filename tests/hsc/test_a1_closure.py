import unittest
from pathlib import Path
from a1_closure_audit import audit_a1
ROOT=Path(__file__).resolve().parents[2]
class A1ClosureAuditTests(unittest.TestCase):
    def test_all_443_source_entries_are_closed_and_reconciled(self):
        result=audit_a1(ROOT)
        self.assertEqual(result["source_entries"],443)
        self.assertEqual(result["register_rows"],443)
        self.assertEqual(result["closed_rows"],443)
        self.assertEqual(result["open_rows"],0)
        self.assertEqual(result["missing_ids"],0)
        self.assertEqual(result["extra_ids"],0)
        self.assertEqual(result["blocks_present"],10)
if __name__=="__main__": unittest.main()
