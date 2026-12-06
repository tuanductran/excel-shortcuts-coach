"""Regression tests for shortcut catalog validation, filtering, and CLI behavior."""

import csv
import contextlib
import io
import os
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))
import search_shortcuts  # noqa: E402


class CatalogTestCase(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tempdir.cleanup)
        self.directory = Path(self.tempdir.name)

    def make_row(self, **updates):
        row = {
            "id": "XL9001",
            "platform": "Windows",
            "category": "Edit",
            "action": "Copy selection",
            "shortcut": "Ctrl+C",
            "sequence_type": "chord",
            "context": "A cell is selected",
            "notes": "Copies the selection",
            "source_url": "https://support.microsoft.com/example",
            "verified_on": "2026-12-06",
        }
        row.update(updates)
        return row

    def write_rows(self, rows, *, bom=False, fieldnames=None):
        path = self.directory / "fixture.csv"
        encoding = "utf-8-sig" if bom else "utf-8"
        with path.open("w", encoding=encoding, newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames or search_shortcuts.FIELDS)
            writer.writeheader()
            writer.writerows(rows)
        return path


class CatalogIntegrityTests(CatalogTestCase):
    def test_bundled_catalog_has_unique_ids_and_expected_platforms(self):
        rows = search_shortcuts.load_rows(search_shortcuts.DEFAULT_CATALOG)
        ids = [row["id"].casefold() for row in rows]
        platforms = {row["platform"] for row in rows}
        self.assertGreaterEqual(len(rows), 130)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue({"Windows", "macOS", "Web"}.issubset(platforms))

    def test_bundled_catalog_records_have_source_and_valid_dates(self):
        rows = search_shortcuts.load_rows(search_shortcuts.DEFAULT_CATALOG)
        for row in rows:
            with self.subTest(record=row["id"]):
                self.assertTrue(row["source_url"].startswith("https://"))
                self.assertRegex(row["verified_on"], r"^\d{4}-\d{2}-\d{2}$")
                self.assertIn(row["sequence_type"], {"chord", "sequence"})

    def test_utf8_bom_is_accepted(self):
        path = self.write_rows([self.make_row()], bom=True)
        self.assertEqual(search_shortcuts.load_rows(path)[0]["id"], "XL9001")

    def test_duplicate_ids_are_rejected_case_insensitively(self):
        path = self.write_rows([self.make_row(), self.make_row(id="xl9001")])
        with self.assertRaisesRegex(ValueError, "duplicate ID"):
            search_shortcuts.load_rows(path)

    def test_blank_id_is_rejected(self):
        path = self.write_rows([self.make_row(id="")])
        with self.assertRaisesRegex(ValueError, "Missing or duplicate ID"):
            search_shortcuts.load_rows(path)

    def test_id_outside_schema_pattern_is_rejected(self):
        path = self.write_rows([self.make_row(id="shortcut-9001")])
        with self.assertRaisesRegex(ValueError, "Invalid ID"):
            search_shortcuts.load_rows(path)

    def test_wrong_or_reordered_header_is_rejected(self):
        fields = list(search_shortcuts.FIELDS)
        fields[0], fields[1] = fields[1], fields[0]
        path = self.write_rows([self.make_row()], fieldnames=fields)
        with self.assertRaisesRegex(ValueError, "Unexpected CSV columns"):
            search_shortcuts.load_rows(path)

    def test_extra_csv_field_is_rejected(self):
        path = self.directory / "extra.csv"
        path.write_text(
            ",".join(search_shortcuts.FIELDS)
            + "\nXL9001,Windows,Edit,Copy,Ctrl+C,chord,context,notes,https://support.microsoft.com/x,2026-12-06,unexpected\n",
            encoding="utf-8",
        )
        with self.assertRaisesRegex(ValueError, "Too many CSV fields"):
            search_shortcuts.load_rows(path)

    def test_missing_csv_field_is_rejected(self):
        path = self.directory / "short.csv"
        path.write_text(
            ",".join(search_shortcuts.FIELDS)
            + "\nXL9001,Windows,Edit,Copy,Ctrl+C,chord,context,notes,https://support.microsoft.com/x\n",
            encoding="utf-8",
        )
        with self.assertRaisesRegex(ValueError, "Blank required field"):
            search_shortcuts.load_rows(path)

    def test_blank_required_field_is_rejected(self):
        path = self.write_rows([self.make_row(shortcut="")])
        with self.assertRaisesRegex(ValueError, "Blank required field"):
            search_shortcuts.load_rows(path)

    def test_invalid_sequence_type_is_rejected(self):
        path = self.write_rows([self.make_row(sequence_type="maybe")])
        with self.assertRaisesRegex(ValueError, "Invalid sequence_type"):
            search_shortcuts.load_rows(path)

    def test_invalid_calendar_date_is_rejected(self):
        path = self.write_rows([self.make_row(verified_on="2026-02-30")])
        with self.assertRaisesRegex(ValueError, "Invalid verified_on date"):
            search_shortcuts.load_rows(path)

    def test_noncanonical_date_format_is_rejected(self):
        path = self.write_rows([self.make_row(verified_on="20261206")])
        with self.assertRaisesRegex(ValueError, "Invalid verified_on date"):
            search_shortcuts.load_rows(path)

    def test_non_https_or_malformed_source_url_is_rejected(self):
        for url in ("http://support.microsoft.com/x", "https:///missing-host"):
            with self.subTest(url=url):
                path = self.write_rows([self.make_row(source_url=url)])
                with self.assertRaisesRegex(ValueError, "Invalid HTTPS source_url"):
                    search_shortcuts.load_rows(path)

    def test_header_only_catalog_is_rejected(self):
        path = self.directory / "empty-data.csv"
        path.write_text(",".join(search_shortcuts.FIELDS) + "\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "no records"):
            search_shortcuts.load_rows(path)

    def test_empty_file_is_rejected_as_invalid_header(self):
        path = self.directory / "empty.csv"
        path.write_text("", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Unexpected CSV columns"):
            search_shortcuts.load_rows(path)

    def test_unclosed_csv_quote_is_rejected(self):
        path = self.directory / "bad-quote.csv"
        path.write_text(
            ",".join(search_shortcuts.FIELDS)
            + '\nXL9001,Windows,Edit,Copy,Ctrl+C,chord,context,"unterminated,https://support.microsoft.com/x,2026-12-06\n',
            encoding="utf-8",
        )
        with self.assertRaises(csv.Error):
            search_shortcuts.load_rows(path)

    def test_missing_catalog_path_raises_os_error(self):
        with self.assertRaises(FileNotFoundError):
            search_shortcuts.load_rows(self.directory / "not-there.csv")


class FilteringTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = search_shortcuts.load_rows(search_shortcuts.DEFAULT_CATALOG)

    def test_keyword_search_is_case_insensitive_and_trims_query(self):
        matches = search_shortcuts.filter_rows(self.rows, "  AUTOSUM  ", " windows ", " formula ")
        self.assertEqual([row["id"] for row in matches], ["XL063"])

    def test_platform_and_category_filters_are_case_insensitive(self):
        matches = search_shortcuts.filter_rows(self.rows, "Save workbook", "MACOS", "workbook")
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["shortcut"], "Command+S")

    def test_multiple_filters_intersect(self):
        matches = search_shortcuts.filter_rows(self.rows, "filter", "Web", "Data")
        self.assertTrue(matches)
        self.assertTrue(
            all(row["platform"] == "Web" and row["category"] == "Data" for row in matches)
        )

    def test_query_matches_shortcut_context_notes_and_category(self):
        checks = {
            "Alt+=": "XL063",
            "adjacent to values": "XL063",
            "outline border": "XL060",
            "Formatting": "XL048",
        }
        for query, expected_id in checks.items():
            with self.subTest(query=query):
                self.assertIn(
                    expected_id,
                    {row["id"] for row in search_shortcuts.filter_rows(self.rows, query)},
                )

    def test_blank_query_and_filters_return_all_records(self):
        self.assertEqual(search_shortcuts.filter_rows(self.rows, "  "), self.rows)

    def test_unknown_platform_or_keyword_returns_no_matches(self):
        self.assertEqual(search_shortcuts.filter_rows(self.rows, "AutoSum", "iOS"), [])
        self.assertEqual(search_shortcuts.filter_rows(self.rows, "made-up shortcut"), [])


class CliTests(CatalogTestCase):
    def run_cli(self, *args):
        command = [sys.executable, str(SCRIPT_DIR / "search_shortcuts.py"), *map(str, args)]
        env = os.environ.copy()
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        return subprocess.run(command, text=True, capture_output=True, env=env, check=False)

    def test_success_prints_source_and_respects_limit(self):
        result = self.run_cli("filter", "--platform", "Web", "--limit", "1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("3 match(es); showing up to 1", result.stdout)
        self.assertIn("Source:", result.stdout)
        self.assertEqual(result.stdout.count("[XL"), 1)

    def test_no_match_returns_status_one_and_helpful_message(self):
        result = self.run_cli("not a shortcut")
        self.assertEqual(result.returncode, 1)
        self.assertIn("No matching shortcuts", result.stdout)

    def test_nonpositive_limit_uses_argparse_error(self):
        result = self.run_cli("AutoSum", "--limit", "0")
        self.assertEqual(result.returncode, 2)
        self.assertIn("--limit must be at least 1", result.stderr)

    def test_catalog_read_error_returns_status_two(self):
        missing = self.directory / "missing.csv"
        result = self.run_cli("AutoSum", "--catalog", missing)
        self.assertEqual(result.returncode, 2)
        self.assertIn("Catalog error", result.stderr)

    def test_help_exits_successfully(self):
        result = self.run_cli("--help")
        self.assertEqual(result.returncode, 0)
        self.assertIn("Search the bundled Excel keyboard shortcut catalog", result.stdout)


class MainFunctionTests(CatalogTestCase):
    def call_main(self, *args):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with patch.object(sys, "argv", ["search_shortcuts.py", *map(str, args)]):
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                try:
                    status = search_shortcuts.main()
                except SystemExit as exc:
                    status = exc.code
        return status, stdout.getvalue(), stderr.getvalue()

    def test_main_success_prints_result_and_source(self):
        status, stdout, stderr = self.call_main(
            "AutoSum", "--platform", "Windows", "--category", "Formula"
        )
        self.assertEqual(status, 0)
        self.assertIn("[XL063]", stdout)
        self.assertIn("Source:   https://support.microsoft.com/", stdout)
        self.assertEqual(stderr, "")

    def test_main_no_match_returns_one(self):
        status, stdout, _ = self.call_main("impossible query")
        self.assertEqual(status, 1)
        self.assertIn("No matching shortcuts", stdout)

    def test_main_catalog_error_returns_two(self):
        missing = self.directory / "missing.csv"
        status, stdout, stderr = self.call_main("AutoSum", "--catalog", missing)
        self.assertEqual(status, 2)
        self.assertEqual(stdout, "")
        self.assertIn("Catalog error", stderr)

    def test_main_nonpositive_limit_uses_argparse_error(self):
        status, _, stderr = self.call_main("AutoSum", "--limit", "0")
        self.assertEqual(status, 2)
        self.assertIn("--limit must be at least 1", stderr)

    def test_main_help_exits_zero(self):
        status, stdout, _ = self.call_main("--help")
        self.assertEqual(status, 0)
        self.assertIn("Search the bundled Excel keyboard shortcut catalog", stdout)

    def test_script_entrypoint_invokes_cli(self):
        output = io.StringIO()
        with patch.object(sys, "argv", [str(SCRIPT_DIR / "search_shortcuts.py"), "--help"]):
            with contextlib.redirect_stdout(output), self.assertRaises(SystemExit) as exit_context:
                runpy.run_path(str(SCRIPT_DIR / "search_shortcuts.py"), run_name="__main__")
        self.assertEqual(exit_context.exception.code, 0)
        self.assertIn("Search the bundled Excel keyboard shortcut catalog", output.getvalue())


if __name__ == "__main__":
    unittest.main()
