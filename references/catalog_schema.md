# Shortcut Catalog Schema

`shortcut_catalog.csv` is a UTF-8, comma-separated reference table. Keep one record per platform-specific action and context. Do not merge platform variants into one row.

| Field | Meaning |
|---|---|
| `id` | Stable unique identifier, formatted `XL` plus digits. Do not reuse retired IDs. |
| `platform` | Supported target platform, such as `Windows`, `macOS`, `Web`, `iOS`, or `Android`. |
| `category` | Task grouping, such as Workbook, Navigation, Selection, Formula, Data, or Formatting. |
| `action` | Short, user-facing name of the command. |
| `shortcut` | Canonical key notation. Use `+` for simultaneous keys and `,` for sequential presses. |
| `sequence_type` | `chord` for simultaneous keys; `sequence` for ordered key presses. |
| `context` | Required focus, selection, or application state. |
| `notes` | Caveat, scope, consequence, version limitation, or selection behavior. |
| `source_url` | Direct authoritative source. Prefer current Microsoft Support documentation. |
| `verified_on` | ISO date (`YYYY-MM-DD`) when the record was last checked against the source. |

## Data maintenance rules

- Keep all prose, values, filenames, and comments in this skill package in English.
- Before adding a record, check that its exact keys, action, context, and platform match the source. A visually similar chord is not sufficient evidence.
- Prefer official Microsoft sources. For a platform mapping, confirm the platform-specific section; never infer a Mac mapping by replacing `Ctrl` with `Command`.
- Add unverified user-submitted claims to a separate audit result, not as `verified` catalog records. If a provisional record is needed, mark it explicitly `Needs verification` in its notes and do not state it as fact.
- Preserve meaningful contexts. For example, `F4` while editing a formula cycles reference styles; elsewhere it may repeat an action.
- Keep action names and shortcut notation consistent. Avoid aliases unless an authoritative source lists both; when it does, create a separate row and explain the alias.
- Validate CSV quoting and unique IDs after edits. Update `verified_on` only after checking the source again.

## Current source

The Windows and web records were checked against Microsoft's Excel keyboard shortcuts reference on 2026-12-06: <https://support.microsoft.com/en-us/accessibility/excel/keyboard-shortcuts-in-excel>. Selected Mac-wide records were checked against Microsoft's Office for Mac reference: <https://support.microsoft.com/en-us/accessibility/office-accessibility/common-office-for-mac-keyboard-shortcuts>. The catalog is curated, not exhaustive. Check the platform-specific section of the current Microsoft source before extending coverage.
