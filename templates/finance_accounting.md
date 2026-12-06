# Finance and Accounting Starter Template

**Audience:** Accounting staff, bookkeepers, financial analysts, and controllers.

**Example workbook:** A monthly close workbook with a general ledger, reconciliation tabs, expense detail, and summary calculations.

**Platform baseline:** Candidate records below are Windows desktop catalog records. Confirm the user's Excel platform, version, keyboard layout, and context before using them. Load each ID from `references/shortcut_catalog.csv`; an ID in this template is a pointer, not a replacement for its source and caveats.

## Suggested workflow blocks

1. **Move through a ledger:** use catalog candidates `XL028`, `XL029`, and `XL030` for navigating a populated worksheet and locating used boundaries.
2. **Build or inspect totals:** use `XL063` for AutoSum and `XL065` when explaining relative versus absolute formula references. Verify cell selection and formula-editing context.
3. **Make amounts and dates readable:** consider `XL054` for currency and `XL057` for date formatting. Explain that number formatting changes display, not the underlying value.
4. **Review transaction detail:** consider `XL076` and `XL078` to filter and structure a range as a table. Confirm the data range and header row first.

## Practice exercise

Prepare a reconciliation review: navigate the transaction list, total a selected numeric range, format amount and date columns, then filter the table to the relevant review status. Have the learner verify the selected cells before applying formatting or totals.

## Handout output template

**Title:** [Finance task] — Excel [platform/version]

**Goal:** [One measurable task]

| Task | Shortcut | Result | Preconditions or caveat | Source and verification date |
|---|---|---|---|---|
| [Ledger navigation] | [Load from selected catalog ID] | [Expected outcome] | [Selection/context] | [Catalog source + date] |
| [Total a range] | [Load from selected catalog ID] | [Expected outcome] | [Check numeric range] | [Catalog source + date] |
| [Format or filter] | [Load from selected catalog ID] | [Expected outcome] | [Check selected range] | [Catalog source + date] |

**Safety note:** Reconcile formulas and source values after edits. Do not imply that a displayed currency or date format validates the underlying accounting data.
