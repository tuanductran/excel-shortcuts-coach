# Excel Shortcuts Coach

An Agent Skill for looking up, verifying, teaching, and organizing Microsoft Excel keyboard shortcuts across Windows, macOS, and Excel for the web. It combines a source-tracked catalog with platform- and context-aware guidance; it is not an exhaustive list of every Excel shortcut.

## Contents

- `SKILL.md` — skill metadata, workflow, and accuracy rules.
- `references/shortcut_catalog.csv` and `references/catalog_schema.md` — curated shortcut records and maintenance rules.
- `scripts/search_shortcuts.py` — standard-library catalog validation and local keyword/platform/category search.
- `scripts/benchmark_search.py` — repeatable synthetic-catalog performance benchmark.
- `templates/` — industry-specific starter outlines for finance/accounting, sales/CRM, HR/recruiting, project management, operations/inventory, data analysis/BI, education administration, and healthcare administration.
- `tests/` — functional, regression, CLI, benchmark, and template-integrity tests.

## Requirements and setup

The scripts support Python 3.10 and newer and have no runtime third-party dependencies. The project uses [uv](https://docs.astral.sh/uv/) to create a local development environment and lock its development tools, Ruff and pre-commit. Install uv using Astral's official instructions, then run:

```bash
uv sync --locked
uv run --locked pre-commit install
```

The second command installs the repository's Git hook locally. It runs the uv-locked Ruff checks when you commit Python changes. For installation, Python-version selection, dependency updates, lockfile maintenance, and troubleshooting, see the [uv Development Guide](docs/UV_GUIDE.md). The project is script-oriented and is not built or installed as a Python distribution.

## Search the catalog

Run from the repository root:

```bash
uv run --locked python scripts/search_shortcuts.py "copy"
uv run --locked python scripts/search_shortcuts.py "formula" --platform Windows --category Formula
```

The command reads the bundled catalog by default. It returns a non-zero exit status for no matches or an invalid catalog. Use `--help` for the available options. You can also run it directly with `python3` without uv because the runtime tool uses only the standard library.

## Tests, lint, and benchmark

Run the functional suite and all pre-commit checks with the locked development environment:

```bash
uv run --locked python -m unittest discover -s tests -v
uv run --locked pre-commit run --all-files
```

Run the optional performance benchmark separately:

```bash
uv run --locked python scripts/benchmark_search.py --sizes 10000,50000,100000 --repeats 7
```

The benchmark creates temporary catalogs and removes them afterward. It reports load/validation time and search latency for keyword misses, a match at the final record, and combined platform/category filters. Timing varies by machine; there is no machine-dependent pass/fail threshold.

## Industry templates

Choose a starter file from `templates/` when preparing a role-specific cheat sheet or training exercise. Each template points to candidate record IDs in the bundled catalog. Load those rows and verify platform, version, context, source, and verification date before presenting a shortcut. Do not infer macOS or web mappings from Windows records. Healthcare and education examples use synthetic-data/privacy reminders and are not legal, clinical, or regulatory advice.

## Catalog maintenance

Read `references/catalog_schema.md` before changing the CSV. Keep one row per platform-specific action and context. Verify shortcuts against an authoritative source, prefer current Microsoft Support documentation, use a stable unique `XL`-plus-digits ID, and update `verified_on` only after checking the source. Update tests or industry templates when their referenced records change, then run the test and lint commands above.

## Contributions, security, and license

See [CONTRIBUTING.md](CONTRIBUTING.md) for the change process and [SECURITY.md](SECURITY.md) for vulnerability reporting. This project is licensed under the [MIT License](LICENSE).
