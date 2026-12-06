"""Integrity tests for role-specific starter templates."""

import re
import sys
import unittest
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))
import search_shortcuts  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = ROOT / "templates"
EXPECTED_TEMPLATES = {
    "finance_accounting.md",
    "sales_crm.md",
    "hr_recruiting.md",
    "project_management.md",
    "operations_inventory.md",
    "data_analysis_bi.md",
    "education_administration.md",
    "healthcare_administration.md",
}


class IndustryTemplateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog_ids = {
            row["id"] for row in search_shortcuts.load_rows(search_shortcuts.DEFAULT_CATALOG)
        }
        cls.templates = sorted(TEMPLATE_DIR.glob("*.md"))

    def test_complete_industry_template_set_is_present(self):
        self.assertEqual({path.name for path in self.templates}, EXPECTED_TEMPLATES)

    def test_template_catalog_ids_and_sections_are_valid(self):
        required_sections = (
            "## Suggested workflow blocks",
            "## Practice exercise",
            "## Handout output template",
        )
        for path in self.templates:
            with self.subTest(template=path.name):
                text = path.read_text(encoding="utf-8")
                ids = set(re.findall(r"`(XL\d+)`", text))
                self.assertGreaterEqual(len(ids), 3)
                self.assertTrue(
                    ids.issubset(self.catalog_ids),
                    f"Unknown catalog IDs: {ids - self.catalog_ids}",
                )
                for section in required_sections:
                    self.assertIn(section, text)
                self.assertIn("Windows desktop catalog records", text)
                self.assertTrue("**Safety note:**" in text or "**Privacy note:**" in text)

    def test_sensitive_industry_templates_warn_against_real_personal_data(self):
        for filename in ("education_administration.md", "healthcare_administration.md"):
            with self.subTest(template=filename):
                text = (TEMPLATE_DIR / filename).read_text(encoding="utf-8").casefold()
                self.assertIn("synthetic", text)
                self.assertIn("privacy", text)


if __name__ == "__main__":
    unittest.main()
