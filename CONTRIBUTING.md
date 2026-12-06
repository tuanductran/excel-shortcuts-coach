# Contributing

Thank you for helping improve Excel Shortcuts Coach. Keep all files in the skill package in English, including catalog prose, script comments, tests, and documentation.

## Before changing shortcut records

Read `references/catalog_schema.md`. Verify the exact platform-specific shortcut, action, context, and caveats against an authoritative source. Prefer current Microsoft Support documentation. Do not infer a macOS shortcut from a Windows shortcut. Add the direct source URL and an ISO `verified_on` date for each verified record. Preserve stable IDs and do not reuse retired IDs.

Keep `references/shortcut_catalog.csv` as curated source data. Do not add generated benchmark rows to the bundled catalog; the benchmark creates disposable files under a temporary directory.

## Code and tests

The scripts target Python 3.10 or newer and use the standard library only. Keep changes narrowly scoped and provide regression tests for behavior changes, malformed catalog data, or edge cases.

From the repository root, run:

```bash
python3 -m unittest discover -s tests -v
python3 -m py_compile scripts/search_shortcuts.py scripts/benchmark_search.py
```

For performance work, run the benchmark separately and report the tested row counts, repetition count, and measured statistics. Do not add brittle machine-specific timing assertions to the unit test suite.

## Pull requests

Explain the user-visible or maintenance impact, list the checks you ran, and link sources for factual shortcut changes. Avoid bundling unrelated catalog, code, and documentation changes in one pull request.
