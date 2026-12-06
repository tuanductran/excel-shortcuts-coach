# Sales and CRM Starter Template

**Audience:** Sales representatives, account managers, sales operations, and CRM analysts.

**Example workbook:** A lead or opportunity tracker containing owner, stage, follow-up date, value, and next action.

**Platform baseline:** Candidate records below are Windows desktop catalog records. Confirm the user's Excel platform, version, keyboard layout, and context before using them. Load each ID from `references/shortcut_catalog.csv`; an ID in this template is a pointer, not a replacement for its source and caveats.

## Suggested workflow blocks

1. **Standardize contact details:** consider `XL022` (Flash Fill) when adjacent example data is available; review every generated value before using it.
2. **Maintain follow-up records:** consider `XL023` for entering the current date and `XL028` for moving through populated data.
3. **Review a pipeline:** consider `XL076` for AutoFilter, `XL077` for opening a filter dropdown, and `XL078` for creating a table from a prepared range.

## Practice exercise

Start with a fictional opportunity tracker. Clean a name or identifier column from examples, add a follow-up date, convert the complete range to a table, then filter to one owner and one sales stage. Use synthetic contact records only.

## Handout output template

**Title:** [Sales workflow] — Excel [platform/version]

**Goal:** [For example, prepare a filtered follow-up list]

| Task | Shortcut | Result | Preconditions or caveat | Source and verification date |
|---|---|---|---|---|
| [Clean a field] | [Load from selected catalog ID] | [Expected outcome] | [Check Flash Fill suggestions] | [Catalog source + date] |
| [Add or navigate to follow-up date] | [Load from selected catalog ID] | [Expected outcome] | [Confirm active cell] | [Catalog source + date] |
| [Filter pipeline rows] | [Load from selected catalog ID] | [Expected outcome] | [Confirm headers and filter context] | [Catalog source + date] |

**Safety note:** Use fictional examples in demonstrations. Do not treat a spreadsheet as the authoritative CRM record unless the organization's process says so.
