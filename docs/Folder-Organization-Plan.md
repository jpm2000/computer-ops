# Folder Organization Plan

## Recommended structure

```text
Documents/
  00_Inbox/
  01_Projects/
  02_Areas/
  03_Resources/
  04_Archive/
```

## High-value fixes

### 1. Keep Desktop temporary

Recommended rule:

- screenshots and loose files should not remain on `Desktop` for long

### 2. Treat Downloads as an inbox

Optional staging folders:

```text
Downloads/_ToSort
Downloads/_Installers
Downloads/_Exports
Downloads/_Media
Downloads/_TempArchive
```

### 3. Separate active and inactive material

Use:

- `01_Projects` for active time-bound work
- `02_Areas` for ongoing responsibilities
- `03_Resources` for references and learning
- `04_Archive` for completed or inactive material

### 4. Use a naming rule

Suggested format:

```text
YYYY-MM-DD - Topic - Version.ext
```

Examples:

- `2026-03-12 - Proposal - v2.pdf`
- `2026-03-12 - Agreement - signed.pdf`

## Maintenance routine

Weekly:

1. Empty `Desktop` into the right location.
2. Process `Downloads` until only short-term items remain.
3. Move completed project material into `04_Archive`.

Monthly:

1. Review duplicate files with suffixes like `(1)` and `(2)`.
2. Archive old installers and exports.
3. Revisit folder names that no longer match their purpose.

## CLI automation mapping

The current CLI automation maps common top-level file types to these destinations:

- installers: `Downloads/_Installers`
- exports and spreadsheets: `Downloads/_Exports`
- media and screenshots: `Downloads/_Media`
- archives: `Downloads/_TempArchive`
- uncategorized `Desktop` items: `Documents/00_Inbox/Desktop`
- uncategorized `Downloads` items: `Documents/00_Inbox/Downloads`

This is intentionally conservative. It stages files into inboxes instead of guessing long-term project or area folders.

If you want more specific routing, add local rules in `.local/rules.json` for stable patterns such as:

- receipts or invoices to `Documents/02_Areas/Finance`
- course PDFs to `Documents/03_Resources`
- immigration or tax files to a dedicated area folder

Keep those rules local if the keywords themselves would reveal sensitive context.
