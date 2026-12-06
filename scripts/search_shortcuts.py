#!/usr/bin/env python3
"""Search the bundled Excel keyboard shortcut catalog."""

from __future__ import annotations

import argparse
import csv
from datetime import date
from pathlib import Path
import re
import sys
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CATALOG = ROOT / "references" / "shortcut_catalog.csv"
FIELDS = [
    "id",
    "platform",
    "category",
    "action",
    "shortcut",
    "sequence_type",
    "context",
    "notes",
    "source_url",
    "verified_on",
]


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle, strict=True)
        if reader.fieldnames != FIELDS:
            raise ValueError(f"Unexpected CSV columns: {reader.fieldnames!r}")
        rows = list(reader)
    if not rows:
        raise ValueError("Catalog contains no records")
    seen: set[str] = set()
    for line, row in enumerate(rows, start=2):
        if None in row:
            raise ValueError(f"Too many CSV fields at line {line}")
        record_id = (row.get("id") or "").strip()
        if not record_id or record_id.casefold() in seen:
            raise ValueError(f"Missing or duplicate ID at CSV line {line}: {row.get('id')!r}")
        seen.add(record_id.casefold())
        if not all(row.get(field) for field in FIELDS):
            raise ValueError(f"Blank required field at CSV line {line}: {row.get('id')}")
        if not re.fullmatch(r"XL\d+", record_id, flags=re.IGNORECASE):
            raise ValueError(f"Invalid ID at CSV line {line}: {record_id!r}")
        if row["sequence_type"] not in {"chord", "sequence"}:
            raise ValueError(f"Invalid sequence_type at CSV line {line}: {row['sequence_type']!r}")
        try:
            parsed_date = date.fromisoformat(row["verified_on"])
        except ValueError as exc:
            raise ValueError(
                f"Invalid verified_on date at CSV line {line}: {row['verified_on']!r}"
            ) from exc
        if parsed_date.isoformat() != row["verified_on"]:
            raise ValueError(f"Invalid verified_on date at CSV line {line}: {row['verified_on']!r}")
        parsed_url = urlparse(row["source_url"])
        if parsed_url.scheme != "https" or not parsed_url.netloc:
            raise ValueError(f"Invalid HTTPS source_url at CSV line {line}: {row['source_url']!r}")
    return rows


def filter_rows(
    rows: list[dict[str, str]],
    query: str = "",
    platform: str | None = None,
    category: str | None = None,
) -> list[dict[str, str]]:
    needle = query.casefold().strip()
    platform_filter = platform.strip().casefold() if platform else ""
    category_filter = category.strip().casefold() if category else ""
    return [
        row
        for row in rows
        if (not platform_filter or row["platform"].casefold() == platform_filter)
        and (not category_filter or row["category"].casefold() == category_filter)
        and (
            not needle
            or any(
                needle in row[key].casefold()
                for key in ("action", "shortcut", "context", "notes", "category")
            )
        )
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "query", nargs="?", default="", help="Search action, key, context, or notes"
    )
    parser.add_argument("--platform", help="Exact platform filter, e.g. Windows")
    parser.add_argument("--category", help="Exact category filter, e.g. Formula")
    parser.add_argument("--limit", type=int, default=30, help="Maximum rows to print (default: 30)")
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be at least 1")
    try:
        rows = load_rows(args.catalog)
    except (OSError, csv.Error, ValueError) as exc:
        print(f"Catalog error: {exc}", file=sys.stderr)
        return 2

    matches = filter_rows(rows, args.query, args.platform, args.category)
    if not matches:
        print("No matching shortcuts. Try a broader keyword or another category/platform.")
        return 1

    print(f"{len(matches)} match(es); showing up to {args.limit}:\n")
    for row in matches[: args.limit]:
        print(f"[{row['id']}] {row['platform']} / {row['category']} — {row['action']}")
        print(f"  Shortcut: {row['shortcut']} ({row['sequence_type']})")
        print(f"  Context:  {row['context']}")
        print(f"  Notes:    {row['notes']}")
        print(f"  Source:   {row['source_url']} (verified {row['verified_on']})\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
