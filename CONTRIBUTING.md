# Contributing

Thank you for helping improve Excel Shortcuts Coach. Keep all files in the skill package in English, including catalog prose, scripts, tests, templates, and documentation.

## Before changing shortcut records

Read `references/catalog_schema.md`. Verify the exact platform-specific shortcut, action, context, and caveats against an authoritative source. Prefer current Microsoft Support documentation. Do not infer a macOS shortcut from a Windows shortcut. Add the direct source URL and an ISO `verified_on` date for each verified record. Preserve stable IDs and do not reuse retired IDs.

Keep `references/shortcut_catalog.csv` as curated source data. Do not add generated benchmark rows to it. If an industry template references a record, keep the ID valid and ensure the template does not claim broader platform support than the catalog.

## Python environment and checks

The scripts target Python 3.10 or newer. Runtime code uses the standard library. Install the locked development environment with uv:

```bash
uv sync --locked
uv run --locked python -m unittest discover -s tests -v
uv run --locked ruff check scripts tests
```

Update `uv.lock` when changing `pyproject.toml` dependencies. Keep the project non-packaged unless a distributable Python package is intentionally introduced. Add regression tests for behavior changes, malformed catalog data, and template references.

For performance work, run the benchmark separately and report tested row counts, repetition count, and measured statistics. Do not add brittle machine-specific timing assertions to unit tests.

## Pull requests

Explain the user-visible or maintenance impact, list the checks you ran, and link sources for factual shortcut changes. Avoid bundling unrelated catalog, code, and documentation changes in one pull request.
