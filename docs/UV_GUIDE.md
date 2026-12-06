# uv Development Guide

This repository uses [uv](https://docs.astral.sh/uv/) to create a reproducible Python development environment and run the development tools. The Excel shortcut search scripts themselves use only the Python standard library, so uv is not required for ordinary skill use.

## Requirements

- Python 3.10 or newer. `.python-version` selects Python 3.12 as the local default; CI also checks Python 3.10 and 3.14.
- uv installed on your system. Follow Astral's [uv installation instructions](https://docs.astral.sh/uv/getting-started/installation/).

Check that uv is available:

```bash
uv --version
```

Run project commands from the repository root.

## Create or refresh the development environment

```bash
uv sync --locked
```

This creates or updates the local `.venv` from `pyproject.toml` and `uv.lock`, including the `dev` dependency group used for Ruff. The `--locked` flag requires the lockfile to match the project metadata and stops rather than silently changing it. The project is script-oriented and is not installed or built as a Python package.

To check the environment:

```bash
uv run --locked python --version
uv run --locked ruff --version
```

## Run common project commands

Search the bundled shortcut catalog:

```bash
uv run --locked python scripts/search_shortcuts.py "filter"
uv run --locked python scripts/search_shortcuts.py "formula" --platform Windows --category Formula
```

Run the complete unit test suite and lint checks:

```bash
uv run --locked python -m unittest discover -s tests -v
uv run --locked ruff check scripts tests
```

Run the optional synthetic-catalog performance benchmark separately:

```bash
uv run --locked python scripts/benchmark_search.py --sizes 10000,50000,100000 --repeats 7
```

## Select another supported Python version

The default local version comes from `.python-version`. To check a different supported version without changing that file, pass the version explicitly:

```bash
uv sync --locked --python 3.10
uv run --locked --python 3.10 python -m unittest discover -s tests -v
uv run --locked --python 3.14 python -m unittest discover -s tests -v
```

uv can install a Python version when needed. For example:

```bash
uv python install 3.10
```

CI passes its matrix version explicitly to uv, so each job actually runs under its requested interpreter.

## Change dependencies and update the lockfile

The current development dependency group contains Ruff. Add or remove development tools with uv:

Replace `PACKAGE_NAME` with the real package distribution name before running a command:

```bash
uv add --dev PACKAGE_NAME
uv remove --dev PACKAGE_NAME
```

If a runtime dependency is ever needed, add it as a project dependency rather than to the development group:

```bash
uv add PACKAGE_NAME
uv remove PACKAGE_NAME
```

These commands update project metadata and the lockfile. Review both `pyproject.toml` and `uv.lock`, then verify and synchronize the result:

```bash
uv lock --check
uv sync --locked
uv run --locked python -m unittest discover -s tests -v
uv run --locked ruff check scripts tests
```

Commit `pyproject.toml` and `uv.lock` together whenever dependency metadata changes. Do not hand-edit resolved package versions in `uv.lock`. Keep runtime dependencies empty unless the code actually needs them.

## Troubleshooting

If `uv sync --locked` reports that the lockfile is out of date after an intentional dependency change, run `uv lock`, inspect the changes to both project files, and retry `uv sync --locked`. Do not remove `--locked` from normal test commands or CI to conceal an inconsistent lockfile.

If a command uses the wrong Python interpreter, pass `--python <version>` to `uv sync` and `uv run`. Do not change `.python-version` solely to test another interpreter.

## Further reading

- [uv projects](https://docs.astral.sh/uv/guides/projects/)
- [Project dependencies](https://docs.astral.sh/uv/concepts/projects/dependencies/)
- [Project lock and sync behavior](https://docs.astral.sh/uv/concepts/projects/sync/)
