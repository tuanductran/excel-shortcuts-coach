# Healthcare Administration Starter Template

**Audience:** Clinic coordinators, healthcare operations staff, scheduling teams, and supply administrators.

**Example workbook:** A synthetic appointment-availability or supply-usage tracker. Do not use identifiable patient data in training examples.

**Platform baseline:** Candidate records below are Windows desktop catalog records. Confirm the user's Excel platform, version, keyboard layout, and context before using them. Load each ID from `references/shortcut_catalog.csv`; an ID in this template is a pointer, not a replacement for its source and caveats.

## Suggested workflow blocks

1. **Prepare date-based schedules:** consider `XL023` for entering the current date and `XL057` for date number formatting.
2. **Organize a synthetic tracker:** consider `XL078` for creating a table, `XL076` for filtering, and `XL028` for navigating populated rows.
3. **Refresh administrative data:** consider `XL081` only when relevant external workbook data is connected; check completion and validate the output with the approved source.

## Practice exercise

Use fictional appointments and supply quantities to prepare a daily capacity review. Format dates, filter by service area, navigate the filtered list, and reconcile a known sample total. Do not place real patient or staff identifiers in the workbook used for training.

## Handout output template

**Title:** [Healthcare operations task] — Excel [platform/version]

**Goal:** [For example, review synthetic appointment capacity by service]

| Task | Shortcut | Result | Preconditions or caveat | Source and verification date |
|---|---|---|---|---|
| [Prepare date fields] | [Load from selected catalog ID] | [Expected outcome] | [Confirm intended date cell] | [Catalog source + date] |
| [Structure/filter tracker] | [Load from selected catalog ID] | [Expected outcome] | [Check data scope and headers] | [Catalog source + date] |
| [Refresh approved data] | [Load from selected catalog ID] | [Expected outcome] | [External data must exist] | [Catalog source + date] |

**Privacy note:** Use synthetic or de-identified data only and follow the organization's security, privacy, and records-handling policies. This template does not provide clinical or regulatory advice.
