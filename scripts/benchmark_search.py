#!/usr/bin/env python3
"""Benchmark catalog loading and search latency with generated CSV records."""

from __future__ import annotations

import argparse
import csv
import statistics
import sys
import tempfile
import time
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import search_shortcuts  # noqa: E402


BENCH_FIELDS = search_shortcuts.FIELDS
TARGET_TOKEN = "RareNeedleAtEnd"


def write_synthetic_catalog(path: Path, count: int) -> None:
    """Write deterministic, schema-valid records without touching the real catalog."""
    if count < 1:
        raise ValueError("count must be at least 1")
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=BENCH_FIELDS)
        writer.writeheader()
        for index in range(count):
            last = index == count - 1
            writer.writerow(
                {
                    "id": f"XL{index + 1}",
                    "platform": ("Windows", "macOS", "Web")[index % 3],
                    "category": ("Navigation", "Formula", "Data", "Formatting")[index % 4],
                    "action": f"Synthetic action {index + 1}",
                    "shortcut": f"Ctrl+Alt+{index + 1}",
                    "sequence_type": "chord",
                    "context": f"Synthetic context for record {index + 1}",
                    "notes": f"Generated performance record {index + 1}"
                    + (f" {TARGET_TOKEN}" if last else ""),
                    "source_url": "https://support.microsoft.com/example",
                    "verified_on": "2026-12-06",
                }
            )


def percentile(values: list[float], pct: float) -> float:
    """Return nearest-rank percentile for a non-empty sample."""
    if not values:
        raise ValueError("values must not be empty")
    if not 0 < pct <= 100:
        raise ValueError("pct must be in (0, 100]")
    ordered = sorted(values)
    rank = max(1, int((pct * len(ordered) + 99.999999) // 100))
    return ordered[rank - 1]


def time_search(
    rows: list[dict[str, str]],
    query: str,
    repeats: int,
    platform: str | None = None,
    category: str | None = None,
) -> tuple[float, float, int]:
    samples = []
    result_count = None
    for _ in range(repeats):
        start = time.perf_counter()
        results = search_shortcuts.filter_rows(rows, query, platform, category)
        samples.append((time.perf_counter() - start) * 1000)
        if result_count is None:
            result_count = len(results)
        elif len(results) != result_count:
            raise RuntimeError("Search returned inconsistent result counts")
    return statistics.median(samples), percentile(samples, 95), result_count or 0


def run_benchmark(sizes: list[int], repeats: int) -> list[dict[str, float | int]]:
    results: list[dict[str, float | int]] = []
    with tempfile.TemporaryDirectory(prefix="excel-shortcuts-benchmark-") as tmp:
        for size in sizes:
            path = Path(tmp) / f"catalog-{size}.csv"
            write_synthetic_catalog(path, size)

            start = time.perf_counter()
            rows = search_shortcuts.load_rows(path)
            load_ms = (time.perf_counter() - start) * 1000
            if len(rows) != size:
                raise RuntimeError(f"Expected {size} records after load; got {len(rows)}")

            # A miss and a unique hit at the final record both exercise a complete scan.
            workloads = (
                ("no_hit", "NotInCatalog", None, None, 0),
                ("last_record_hit", TARGET_TOKEN, None, None, 1),
                (
                    "platform_category",
                    "",
                    "Windows",
                    "Formula",
                    sum(
                        1
                        for row in rows
                        if row["platform"] == "Windows" and row["category"] == "Formula"
                    ),
                ),
            )
            for name, query, platform, category, expected in workloads:
                p50_ms, p95_ms, count = time_search(rows, query, repeats, platform, category)
                if count != expected:
                    raise RuntimeError(f"{name} expected {expected} results; got {count}")
                results.append(
                    {
                        "rows": size,
                        "load_ms": round(load_ms, 3),
                        "workload": name,
                        "matches": count,
                        "search_p50_ms": round(p50_ms, 3),
                        "search_p95_ms": round(p95_ms, 3),
                    }
                )
            del rows
    return results


def parse_sizes(value: str) -> list[int]:
    try:
        sizes = [int(part.strip()) for part in value.split(",")]
    except ValueError as exc:
        raise argparse.ArgumentTypeError("sizes must be comma-separated positive integers") from exc
    if not sizes or any(size < 1 for size in sizes) or len(set(sizes)) != len(sizes):
        raise argparse.ArgumentTypeError("sizes must be unique positive integers")
    return sizes


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--sizes",
        type=parse_sizes,
        default=[10_000, 50_000, 100_000],
        help="Comma-separated row counts (default: 10000,50000,100000)",
    )
    parser.add_argument(
        "--repeats", type=int, default=7, help="Search repetitions per workload (default: 7)"
    )
    args = parser.parse_args(argv)
    if args.repeats < 1:
        parser.error("--repeats must be at least 1")

    results = run_benchmark(args.sizes, args.repeats)
    print(
        f"Benchmark: {args.repeats} repetitions per full-scan query; load is a single measured pass."
    )
    print("Search p50/p95 are milliseconds; load_ms includes CSV parsing and row validation.")
    print("Rows | Load ms | Workload       | Matches | Search p50 ms | Search p95 ms")
    print("-----|---------|----------------|---------|---------------|--------------")
    for row in results:
        print(
            f"{row['rows']:>4} | {row['load_ms']:>7.3f} | {row['workload']:<14} | {row['matches']:>7} | {row['search_p50_ms']:>13.3f} | {row['search_p95_ms']:>12.3f}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
