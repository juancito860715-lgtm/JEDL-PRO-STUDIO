import unittest
from pathlib import Path

from validate_historical_source import (
    DEFAULT_SOURCE,
    EXPECTED_OCCURRENCES,
    EXPECTED_SHA256,
    EXPECTED_MONTH_GROUPS,
    parse_history,
    validate_source,
)

ROOT = Path(__file__).resolve().parents[2]


class HistoricalSourceTests(unittest.TestCase):
    def test_canonical_source_hash_and_counts(self):
        result = validate_source(ROOT / DEFAULT_SOURCE)
        self.assertEqual(result["sha256"], EXPECTED_SHA256)
        self.assertEqual(result["occurrences"], EXPECTED_OCCURRENCES)
        self.assertEqual(result["year_month_groups"], EXPECTED_MONTH_GROUPS)

    def test_temporal_coverage_is_exact(self):
        result = validate_source(ROOT / DEFAULT_SOURCE)
        self.assertEqual(result["first_year_month"], "2012-01")
        self.assertEqual(result["last_year_month"], "2026-04")
        self.assertFalse(result["daily_dates_inferred"])

    def test_leading_zeroes_and_original_order_are_preserved(self):
        text = (ROOT / DEFAULT_SOURCE).read_text(encoding="utf-8")
        records = parse_history(text)
        self.assertEqual(records[0]["values"][:5], ["45", "17", "43", "75", "83"])
        self.assertIn("07", records[0]["values"])
        self.assertTrue(all(len(value) == 2 for record in records for value in record["values"]))

    def test_parser_rejects_malformed_numeric_tokens(self):
        with self.assertRaises(ValueError):
            parse_history("2012:\nEnero: 01 2 03\n")

    def test_parser_rejects_out_of_order_months(self):
        with self.assertRaises(ValueError):
            parse_history("2012:\nFebrero: 01\nEnero: 02\n")


if __name__ == "__main__":
    unittest.main()
