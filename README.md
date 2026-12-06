# Excel Shortcuts Coach

An Agent Skill for looking up, verifying, teaching, and organizing Microsoft Excel keyboard shortcuts across Windows, macOS, and Excel for the web. It combines a source-tracked catalog with platform- and context-aware guidance; it does not claim to be an exhaustive list of every Excel shortcut.

## What is included

- `SKILL.md` — skill metadata, workflow, and accuracy rules.
- `references/shortcut_catalog.csv` — curated shortcut records with platform, context, source URL, and verification date.
- `references/catalog_schema.md` — catalog field definitions and maintenance rules.
- `scripts/search_shortcuts.py` — standard-library CSV validation and local keyword/platform/category search.
- `scripts/benchmark_search.py` — repeatable synthetic-catalog performance benchmark.
- `tests/` — functional, regression, CLI, and benchmark-harness tests.

## Requirements

Python 3.10 or newer. The search tool and tests use only the Python standard library; no package installation is required.

## Use the skill

Place the complete `excel-shortcuts-coach` directory in the skills location supported by your agent. The directory must retain `SKILL.md`, `references/`, `scripts/`, and the catalog. See the [Agent Skills specification](https://agentskills.io/specification) for the portable skill-directory format.

Run a local catalog search from the repository root:

```bash
python3 scripts/search_shortcuts.py "copy"
python3 scripts/search_shortcuts.py "formula" --platform Windows --category Formula
```

The command reads the bundled catalog by default. It returns a non-zero exit status for no matches or an invalid catalog; use `--help` to see the available options.

## Tests and performance benchmark

Run the full functional and benchmark-harness test suite:

```bash
python3 -m unittest discover -s tests -v
```

Run the optional synthetic performance benchmark:

```bash
python3 scripts/benchmark_search.py --sizes 10000,50000,100000 --repeats 7
```

The benchmark creates temporary catalogs and removes them when finished. It reports catalog load/validation time and search latency for full-scan keyword misses, a match at the final record, and combined platform/category filters. Timing varies by machine; the script deliberately has no machine-dependent pass/fail threshold.

## Updating the shortcut catalog

Read `references/catalog_schema.md` before changing the CSV. Keep one row per platform-specific action and context. Verify shortcuts against an authoritative source, prefer current Microsoft Support documentation, use a stable unique `XL`-plus-digits ID, and update `verified_on` only after checking the source. Do not infer a Mac mapping by replacing `Ctrl` with `Command`. Run the tests after any catalog or search-code change.

## Contributions and security

See [CONTRIBUTING.md](CONTRIBUTING.md) for the change and test process. See [SECURITY.md](SECURITY.md) for responsible vulnerability reporting.

## License

This project is licensed under the [MIT License](LICENSE). The license text follows the standard template published by [Choose a License](https://choosealicense.com/licenses/mit/).
