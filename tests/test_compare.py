import io
import unittest
from pathlib import Path

from compare import compare


class ComparisonTests(unittest.TestCase):
    def setUp(self):
        self.sample = Path(__file__).resolve().parents[1].joinpath("examples/cases.csv").read_text()

    def test_paired_counts(self):
        report = compare(io.StringIO(self.sample))
        self.assertEqual(report["overall"], dict(both_correct=1, fixed=1, regressed=1, both_wrong=1))
        self.assertEqual(report["slices"]["chat"], dict(regressed=1, both_wrong=1))
        self.assertEqual([r["case"] for r in report["changed"]], ["2", "3"])

    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            compare(io.StringIO(self.sample + "1,other,a,a,b\n"))

    def test_empty(self):
        with self.assertRaisesRegex(ValueError, "no evaluation"):
            compare(io.StringIO(self.sample.splitlines()[0]))

    def test_missing_label(self):
        with self.assertRaisesRegex(ValueError, "five nonempty"):
            compare(io.StringIO(self.sample + "5,chat,a,,b\n"))

    def test_wrong_header(self):
        with self.assertRaisesRegex(ValueError, "header"):
            compare(io.StringIO("case,truth\n"))
