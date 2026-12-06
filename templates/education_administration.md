# Education Administration Starter Template

**Audience:** Teachers, school administrators, registrars, and training coordinators.

**Example workbook:** A class or course roster with learner ID, attendance date, completion status, and assessment columns.

**Platform baseline:** Candidate records below are Windows desktop catalog records. Confirm the user's Excel platform, version, keyboard layout, and context before using them. Load each ID from `references/shortcut_catalog.csv`; an ID in this template is a pointer, not a replacement for its source and caveats.

## Suggested workflow blocks

1. **Maintain date fields:** consider `XL023` for entering the current date and `XL057` for date number formatting.
2. **Clean and organize roster data:** consider `XL022` when adjacent examples support Flash Fill, `XL078` to create a table, and `XL076` to filter by class or completion status.
3. **Summarize numeric values:** consider `XL063` for AutoSum after selecting and checking the intended numeric range.

## Practice exercise

Use a synthetic course roster to prepare an attendance review: enter a session date, structure the roster as a table, filter to one class, and calculate a clearly defined total. Verify the result against a known sample count.

## Handout output template

**Title:** [Education workflow] — Excel [platform/version]

**Goal:** [For example, prepare a class attendance summary]

| Task | Shortcut | Result | Preconditions or caveat | Source and verification date |
|---|---|---|---|---|
| [Enter/display a date] | [Load from selected catalog ID] | [Expected outcome] | [Confirm date cell and display] | [Catalog source + date] |
| [Organize/filter roster] | [Load from selected catalog ID] | [Expected outcome] | [Check complete roster range] | [Catalog source + date] |
| [Summarize values] | [Load from selected catalog ID] | [Expected outcome] | [Verify numeric selection] | [Catalog source + date] |

**Privacy note:** Use fictional learner records in examples and follow the institution's applicable privacy and records-handling policies.
