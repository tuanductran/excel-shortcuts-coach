"""Tests for the reproducible search performance benchmark harness."""

import argparse
import tempfile
import unittest
from pathlib import Path

import sys

SCRIPT_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))
import benchmark_search  # noqa: E402


class BenchmarkHarnessTests(unittest.TestCase):
    def test_synthetic_catalog_is_loadable_and_target_is_last(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "catalog.csv"
            benchmark_search.write_synthetic_catalog(path, 25)
            rows = benchmark_search.search_shortcuts.load_rows(path)
        self.assertEqual(len(rows), 25)
        self.assertIn(benchmark_search.TARGET_TOKEN, rows[-1]["notes"])
        self.assertNotIn(benchmark_search.TARGET_TOKEN, " ".join(row["notes"] for row in rows[:-1]))

    def test_generator_rejects_zero_or_negative_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "catalog.csv"
            for count in (0, -1):
                with (
                    self.subTest(count=count),
                    self.assertRaisesRegex(ValueError, "count must be at least 1"),
                ):
                    benchmark_search.write_synthetic_catalog(path, count)

    def test_nearest_rank_percentile(self):
        self.assertEqual(benchmark_search.percentile([5, 1, 4, 2, 3], 50), 3)
        self.assertEqual(benchmark_search.percentile([5, 1, 4, 2, 3], 95), 5)
        with self.assertRaisesRegex(ValueError, "must not be empty"):
            benchmark_search.percentile([], 95)
        for pct in (0, 101):
            with self.subTest(pct=pct), self.assertRaisesRegex(ValueError, "pct must be"):
                benchmark_search.percentile([1], pct)

    def test_sizes_parser_rejects_invalid_and_duplicate_values(self):
        for value in ("x,10", "0", "10,-1", "10,10", ""):
            with self.subTest(value=value), self.assertRaises(argparse.ArgumentTypeError):
                benchmark_search.parse_sizes(value)
        self.assertEqual(benchmark_search.parse_sizes("10, 20"), [10, 20])

    def test_small_benchmark_checks_search_and_platform_category_workloads(self):
        results = benchmark_search.run_benchmark([30], repeats=2)
        self.assertEqual(
            [row["workload"] for row in results], ["no_hit", "last_record_hit", "platform_category"]
        )
        self.assertEqual([row["matches"] for row in results], [0, 1, 2])
        for row in results:
            self.assertEqual(row["rows"], 30)
            self.assertGreaterEqual(row["load_ms"], 0)
            self.assertGreaterEqual(row["search_p50_ms"], 0)
            self.assertGreaterEqual(row["search_p95_ms"], row["search_p50_ms"])


if __name__ == "__main__":
    unittest.main()
