# Instructions for AI Coding Agents

This file provides repository-specific guidance for AI coding tools that support `AGENTS.md`. Tool discovery and precedence differ; do not assume every AI tool reads this file automatically. This root file is intended to guide work throughout the repository. If a tool discovers more-specific instruction files, read and follow them together with these instructions, giving precedence to the user's current request and applicable, more-specific project guidance.

## Project overview

Excel Shortcuts Coach is an MIT-licensed Agent Skill for looking up, verifying, teaching, and organizing Microsoft Excel keyboard shortcuts. It is a script-oriented Python project with no runtime third-party dependencies; it is not built or installed as a Python distribution.

- `SKILL.md` defines the user-facing skill workflow and accuracy rules.
- `references/shortcut_catalog.csv` is the curated, source-tracked shortcut catalog. Read `references/catalog_schema.md` before editing it.
- `scripts/search_shortcuts.py` validates and searches the catalog using the Python standard library.
- `scripts/benchmark_search.py` generates temporary synthetic catalogs for performance measurements.
- `templates/` contains eight industry-specific starter outlines; tests enforce their expected set and required structure.
- `tests/` contains functional, CLI, catalog-integrity, template, and benchmark-harness tests.
- `CONTRIBUTING.md` is the source of truth for the human contribution and pull-request process. `docs/UV_GUIDE.md` explains environment and dependency management.

## Working practices

1. Inspect `git status` and the relevant files before editing. Preserve unrelated user changes, keep the diff focused, and do not discard or overwrite work that is not part of the request.
2. Keep all repository content in English, including documentation, scripts, tests, catalog values, and templates.
3. Follow existing project conventions and use the smallest complete change. Add or update tests and documentation when behavior, catalog records, or templates change.
4. Do not invent shortcut behavior, platform mappings, citations, test results, or performance results. Verify factual shortcut changes against authoritative sources, preferably current Microsoft Support documentation.
5. Do not commit, push, open a pull request, or change repository settings unless the user or task explicitly authorizes that action. Before any authorized GitHub operation, verify the repository and target branch.

## Shortcut catalog and templates

- Keep one catalog record per platform-specific action and context. Do not infer a macOS or web shortcut by translating a Windows shortcut.
- Preserve stable unique IDs in the `XL`-plus-digits format; never reuse retired IDs. Keep `source_url` and an ISO `verified_on` date (`YYYY-MM-DD`) for verified records. Update the date only after rechecking the source.
- Preserve the schema, CSV field order, quoting, and validation rules described in `references/catalog_schema.md`. Update affected tests and template references when catalog IDs change.
- Keep the existing eight template files unless a requested change also updates `tests/test_industry_templates.py`. Templates must use valid catalog IDs and retain required sections. Education and healthcare examples must use synthetic data and preserve privacy cautions; they are not legal, clinical, or regulatory advice.
- Do not add generated benchmark rows to the curated catalog. The benchmark writes temporary data and has no machine-dependent timing threshold.

## Python, uv, and dependencies

- Support Python 3.10 or newer. Keep runtime dependencies empty unless the implementation genuinely requires one.
- Use uv for the locked development environment. Do not hand-edit resolved versions in `uv.lock`; use uv to change dependencies and commit `pyproject.toml` and `uv.lock` together.
- Run project commands from the repository root and retain `--locked` for normal checks so metadata/lockfile drift is reported rather than concealed.
- Ruff is run through local pre-commit hooks backed by `uv run --locked`. The lint hook uses `ruff check --fix` before the formatter; review any resulting edits, stage intended changes, and rerun checks.

## Validation

After code, catalog, template, or configuration changes, run the relevant checks. For a full validation from the repository root, use:

```bash
uv lock --check
uv sync --locked
uv run --locked pre-commit run --all-files
uv run --locked python -m unittest discover -s tests -v
```

The CI workflow runs pre-commit and unittest discovery on Python 3.10 and 3.14. It is triggered by pushes and pull requests without branch filters. If changing supported Python versions or test commands, update the workflow and documentation together.

Run the optional performance benchmark separately when relevant:

```bash
uv run --locked python scripts/benchmark_search.py --sizes 10000,50000,100000 --repeats 7
```

Report the tested sizes and repetitions when discussing benchmark results. Do not turn machine-specific timing into a brittle unit-test threshold. If a check cannot be run, say so clearly rather than implying it passed.

## Further guidance

- [README.md](README.md) describes the project and common commands.
- [CONTRIBUTING.md](CONTRIBUTING.md) defines the contribution workflow and validation checklist.
- [docs/UV_GUIDE.md](docs/UV_GUIDE.md) covers uv setup, hooks, and lockfile changes.
- The [AGENTS.md format overview](https://agents.md/) explains the general purpose of repository agent instructions; consult the relevant tool's documentation for its exact discovery behavior.
