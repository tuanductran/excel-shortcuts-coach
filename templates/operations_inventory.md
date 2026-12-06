# Operations and Inventory Starter Template

**Audience:** Operations analysts, inventory coordinators, procurement teams, and warehouse planners.

**Example workbook:** A stock ledger with item ID, location, quantity, reorder point, supplier, and last-updated date.

**Platform baseline:** Candidate records below are Windows desktop catalog records. Confirm the user's Excel platform, version, keyboard layout, and context before using them. Load each ID from `references/shortcut_catalog.csv`; an ID in this template is a pointer, not a replacement for its source and caveats.

## Suggested workflow blocks

1. **Structure stock records:** consider `XL078` for creating a table and `XL076` for filtering records by location, supplier, or status.
2. **Update repeated values and totals:** consider `XL020` for filling down a selected value and `XL063` for AutoSum. Verify the range and formula result.
3. **Refresh connected sources:** consider `XL080` or `XL081` only when the workbook contains external data. Check refresh completion and reconcile key totals with the source system.

## Practice exercise

Use a synthetic inventory list. Turn the prepared range into a table, filter to one location and low-stock status, then refresh a mock external connection if one exists. Compare the resulting count with a known sample total.

## Handout output template

**Title:** [Operations task] — Excel [platform/version]

**Goal:** [One measurable inventory or replenishment outcome]

| Task | Shortcut | Result | Preconditions or caveat | Source and verification date |
|---|---|---|---|---|
| [Structure/filter the stock list] | [Load from selected catalog ID] | [Expected outcome] | [Confirm range and headers] | [Catalog source + date] |
| [Fill or total values] | [Load from selected catalog ID] | [Expected outcome] | [Verify the selected range] | [Catalog source + date] |
| [Refresh connected data] | [Load from selected catalog ID] | [Expected outcome] | [External data must exist] | [Catalog source + date] |

**Safety note:** A keyboard refresh does not validate inventory accuracy. Reconcile quantities and timestamps with the designated source of truth.
