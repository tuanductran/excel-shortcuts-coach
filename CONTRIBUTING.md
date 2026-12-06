# Contributing

Thank you for helping improve Excel Shortcuts Coach. Keep files in the skill package in English, including catalog prose, scripts, tests, templates, and documentation.

## Contribution workflow

1. Start from an up-to-date `main` branch and create a focused topic branch for the change. Keep unrelated fixes in separate changes.
2. Install uv using the [uv Development Guide](docs/UV_GUIDE.md), then prepare the locked environment and install the local Git hooks from the repository root:

   ```bash
   uv sync --locked
   uv run --locked pre-commit install
   ```

3. Make the smallest complete change. Update relevant tests and documentation when behavior, catalog records, or templates change.
4. Run the checks listed under [Validation](#validation) and review the final diff for accidental files or unrelated edits.
5. Open a pull request with the purpose of the change, the checks performed, and source links for factual shortcut updates. Respond to review feedback and keep the pull request focused.

## Shortcut catalog changes

Read `references/catalog_schema.md` before editing the CSV. Verify the exact platform-specific shortcut, action, context, and caveats against an authoritative source; prefer current Microsoft Support documentation. Do not infer a macOS or web mapping from a Windows shortcut. Include a direct source URL and ISO `verified_on` date for each verified record. Preserve stable IDs and do not reuse retired IDs.

Keep `references/shortcut_catalog.csv` as curated source data. Do not add generated benchmark rows. For each industry template that references a shortcut, retain valid catalog IDs and ensure the claims match the record's platform and context. Keep education and healthcare examples synthetic and preserve their privacy cautions.

## Dependencies and lockfile

The scripts target Python 3.10 or newer and use the standard library at runtime. Keep runtime dependencies empty unless the code requires one. Use uv to add or remove dependencies; commit `pyproject.toml` and `uv.lock` together. See [docs/UV_GUIDE.md](docs/UV_GUIDE.md) for commands and lockfile troubleshooting. Do not hand-edit resolved versions in `uv.lock`.

## Validation

Run these commands from the repository root:

```bash
uv lock --check
uv sync --locked
uv run --locked pre-commit run --all-files
uv run --locked python -m unittest discover -s tests -v
```

If Manus's skill-creator validator is available in your environment, run its `quick_validate.py` against the repository as an additional check. That validator is an optional external tool, not a repository dependency.

The CI workflow runs the pre-commit hooks and unit tests on Python 3.10 and 3.14. If you change the supported Python range or test configuration, update the CI matrix and documentation together.

For performance work, run the benchmark separately and report tested row counts, repetitions, and measured statistics. Do not add brittle machine-specific timing assertions to the unit tests.

## Pull request checklist

- Summarize what changed and why.
- List the checks you ran and note any that you could not run.
- Link authoritative sources for factual shortcut changes.
- Confirm that referenced template IDs exist in the catalog and that the working diff contains only intended files.
