import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).resolve().parents[1] / "src" / "analyze_evaluations.py"
SPEC = importlib.util.spec_from_file_location("analyze_evaluations", MODULE_PATH)
analysis = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(analysis)


class EvaluationAnalysisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = analysis.load_records()

    def test_portfolio_dataset_is_valid(self):
        self.assertEqual([], analysis.validate_records(self.records))

    def test_dataset_includes_both_languages(self):
        languages = [record["language"] for record in self.records]
        self.assertEqual(9, languages.count("en"))
        self.assertEqual(10, languages.count("pt"))

    def test_critical_error_always_fails(self):
        record = json.loads(json.dumps(self.records[0]))
        record["critical_error"] = True
        self.assertEqual("fail", analysis.expected_verdict(record))

    def test_low_accuracy_always_fails(self):
        record = json.loads(json.dumps(self.records[0]))
        record["scores"]["accuracy"] = 2
        self.assertEqual("fail", analysis.expected_verdict(record))

    def test_borderline_dimension_requires_review(self):
        record = json.loads(json.dumps(self.records[0]))
        record["scores"]["tone"] = 3
        self.assertEqual("needs_review", analysis.expected_verdict(record))

    def test_duplicate_id_is_rejected(self):
        records = json.loads(json.dumps(self.records[:2]))
        records[1]["id"] = records[0]["id"]
        errors = analysis.validate_records(records)
        self.assertTrue(any("duplicate ID" in error for error in errors))

    def test_report_contains_reconciled_counts(self):
        report = analysis.build_report(self.records)
        self.assertIn("**10 pass**", report)
        self.assertIn("**2 need review**", report)
        self.assertIn("**7 fail**", report)

    def test_load_rejects_non_array_json(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.json"
            path.write_text('{"id": "not-an-array"}', encoding="utf-8")
            with self.assertRaises(ValueError):
                analysis.load_records(path)


if __name__ == "__main__":
    unittest.main()
