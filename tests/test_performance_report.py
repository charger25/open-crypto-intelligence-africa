import tempfile
import unittest
from pathlib import Path
from tools.performance_report import summarize

class PerformanceReportTests(unittest.TestCase):
    def write_csv(self, content):
        temp = tempfile.NamedTemporaryFile(mode="w", suffix=".csv", encoding="utf-8", delete=False)
        temp.write(content)
        temp.close()
        path = Path(temp.name)
        self.addCleanup(path.unlink, missing_ok=True)
        return path

    def test_open_and_invalid_are_excluded(self):
        path = self.write_csv("outcome\nwin\nloss\nopen\ninvalid\n")
        result = summarize(path)
        self.assertEqual(result["closed"], 2)
        self.assertEqual(result["win_rate_pct"], 50.0)
        self.assertEqual(result["open"], 1)
        self.assertEqual(result["invalid"], 1)

    def test_unknown_labels_are_skipped(self):
        result = summarize(self.write_csv("outcome\nwin\nunknown\n\n"))
        self.assertEqual(result["wins"], 1)
        self.assertEqual(result["skipped"], 2)

    def test_empty_closed_sample_has_zero_rate(self):
        result = summarize(self.write_csv("outcome\nopen\ninvalid\n"))
        self.assertEqual(result["closed"], 0)
        self.assertEqual(result["win_rate_pct"], 0.0)

    def test_missing_outcome_column_fails(self):
        with self.assertRaises(ValueError):
            summarize(self.write_csv("trade_id\n1\n"))

if __name__ == "__main__":
    unittest.main()
