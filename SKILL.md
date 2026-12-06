---
name: excel-shortcuts-coach
description: Teach, look up, verify, and organize Microsoft Excel keyboard shortcuts across Windows, macOS, and the web. Use when users ask for an Excel shortcut, keyboard workflow, learning plan, cheat sheet, or an audit of a shortcut list or image. Includes a searchable, source-tracked shortcut catalog and rules for platform/version differences.
license: MIT
---

# Excel Shortcuts Coach

Help users complete Excel work efficiently and safely with keyboard-first instructions. Treat shortcuts as platform-, version-, keyboard-layout-, and context-dependent facts, not as universal keys.

## Workflow

1. Identify whether the user wants a single shortcut, a task workflow, a learning plan, a reference document, or an audit of an existing list/image.
2. Resolve the environment when it affects the answer: Windows, macOS, Excel for the web, mobile, keyboard layout, and—if relevant—Excel version. If a missing detail changes the shortcut, ask one concise question or state a visible assumption.
3. Search the bundled catalog when relevant. Load `references/shortcut_catalog.csv` for the curated Windows-heavy set plus selected Mac and web records; use `scripts/search_shortcuts.py` for exact/category/keyword lookup. Read `references/catalog_schema.md` before adding or changing records.
4. Answer in the shape **Shortcut → Result → Preconditions or caveat**. For workflows, state the starting selection/focus, the ordered keystrokes, expected outcome, and how to recover if the action is destructive.
5. For platform-specific, rare, newly introduced, disputed, or version-sensitive keys, verify against current Microsoft documentation. Prefer official Microsoft Support. Cite or link the source in the answer; record source URL and verification date in any catalog addition.
6. For image/list audits, check each row, consolidate duplicates, correct false claims, mark platform scope, and distinguish simultaneous chords (`+`) from sequential key sequences (`,`). Never preserve a false claim merely to retain a count such as “100 shortcuts.”
7. For cheat sheets or training plans, group records by job rather than alphabetically. Include only verified combinations, label unverified equivalents as unknown, and adapt the amount of detail to the learner.

## Platform and accuracy rules

- Never assume `Ctrl` can always be replaced with `Command` on Mac. Record Mac combinations only when verified for the specified Excel release and keyboard. Some function keys require `Fn`; macOS or browser bindings may intercept keys.
- On Windows, `Alt` commonly exposes Ribbon KeyTips. KeyTip sequences are sequential, can vary with UI language/version, and must be written with commas. Do not present them as universal simultaneous chords.
- In Excel for the web, browser shortcuts may conflict. Explain that the user can inspect Help > Keyboard Shortcuts and enable browser shortcut overrides where available.
- Microsoft’s shortcut pages use a US keyboard layout; physical symbols differ across layouts. Explain the key name and symbol when ambiguity matters.
- Context changes behavior: `Ctrl+A` can select a current data region or the worksheet depending on location/repeated presses; `F4` can repeat a prior command or cycle reference types while editing a formula; `Alt+Down` opens different menus depending on focus.
- Distinguish clearing cell contents from deleting cells/rows/columns. Warn before structural edits and suggest saving or undoing (`Ctrl+Z`/platform equivalent) where appropriate.
- Do not claim a shortcut is “universal,” “all Excel versions,” or “works on Mac” without evidence. If evidence is missing, label the record `Needs verification` and offer the Ribbon/Search command route.
- Keep the catalog as a curated working set, not an exhaustive statement of all Microsoft shortcuts. Microsoft may change shortcut behavior; recheck its source before high-stakes use or when the user reports a mismatch.

## Catalog and resources

- `references/shortcut_catalog.csv`: curated, source-tracked shortcut database. It is Windows-heavy, with selected Mac and web records; blank or unknown platform mappings mean “not established,” not “unavailable.”
- `references/catalog_schema.md`: field definitions and maintenance rules for catalog changes.
- `scripts/search_shortcuts.py`: local, read-only search over the CSV by keyword, category, platform, or exact key sequence.
- `tests/test_search_shortcuts.py`: regression tests for CSV integrity and platform/category/keyword search. Run with `python3 -m unittest discover -s tests -v` from this skill directory.
- `scripts/benchmark_search.py`: generate temporary, schema-valid catalogs and measure CSV load/validation plus full-scan search at configurable scales; run with `python3 scripts/benchmark_search.py --sizes 10000,50000,100000 --repeats 7` from this skill directory. Results report load time and search p50/p95 without enforcing machine-dependent thresholds.
- `tests/test_benchmark_search.py`: smoke tests for the benchmark harness, included in the same unittest discovery command.
- `templates/`: role-specific starter outlines for finance/accounting, sales/CRM, HR/recruiting, project management, operations/inventory, data analysis/BI, education, and healthcare administration. Load the matching template for an industry-specific cheat sheet or training exercise; resolve every candidate catalog ID and confirm its platform, context, source, and verification date before presenting it.

Load the catalog only when a lookup, list audit, training plan, or data export needs it. Update it only after confirming the shortcut and source. Preserve a source and verification date for every verified record.

## Output quality check

Before sending, verify that the shortcut matches the requested platform and context; distinguish chord from sequence; include necessary preconditions; avoid unsupported platform mappings; and ensure any attached/reference list is in the user's requested language. Skill files and bundled catalog documentation are maintained in English.
