# Data Analysis and Business Intelligence Starter Template

**Audience:** Data analysts, reporting specialists, business-intelligence teams, and researchers.

**Example workbook:** A cleaned source table, a summary worksheet, and a chart-ready result set.

**Platform baseline:** Candidate records below are Windows desktop catalog records. Confirm the user's Excel platform, version, keyboard layout, and context before using them. Load each ID from `references/shortcut_catalog.csv`; an ID in this template is a pointer, not a replacement for its source and caveats.

## Suggested workflow blocks

1. **Prepare a source range:** consider `XL078` to create a table and `XL076` to filter records. Confirm that headers are unique and the selected range is complete.
2. **Refresh or transform data:** consider `XL081` for refreshing all workbook data and `XL082` for opening Power Query Editor. These require a relevant external data connection or Excel desktop context.
3. **Recalculate and present results:** consider `XL068` to calculate the active worksheet and `XL074` to create an embedded chart from a selected data region. Verify formulas and chart source data.

## Practice exercise

With a synthetic dataset, create a structured source table, filter to a defined segment, refresh a mock external source if present, recalculate the summary worksheet, and create a chart from the summary range. Record the filter assumptions beside the result.

## Handout output template

**Title:** [Analysis workflow] — Excel [platform/version]

**Goal:** [Question the report should answer]

| Task | Shortcut | Result | Preconditions or caveat | Source and verification date |
|---|---|---|---|---|
| [Prepare/filter source] | [Load from selected catalog ID] | [Expected outcome] | [Check headers and range] | [Catalog source + date] |
| [Refresh/transform] | [Load from selected catalog ID] | [Expected outcome] | [Connection and Excel context] | [Catalog source + date] |
| [Recalculate/visualize] | [Load from selected catalog ID] | [Expected outcome] | [Check formulas and chart range] | [Catalog source + date] |

**Safety note:** Keep source data, transformation steps, and assumptions traceable. A refresh or chart shortcut does not validate the analysis.
