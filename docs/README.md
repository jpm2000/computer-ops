# Organization Guide

This repo contains generic guidance for organizing a personal computer without storing private local details in Git.

## Top-level folder rules

Use each top-level folder for one purpose:

- `Desktop`: temporary visual inbox only
- `Downloads`: temporary intake only
- `Documents`: long-term working material
- `Documents/Repositories`: source code only
- notes vaults: knowledge management only

## Suggested structure inside Documents

```text
Documents/
  00_Inbox/
  01_Projects/
  02_Areas/
  03_Resources/
  04_Archive/
  Repositories/
```

Meaning:

- `00_Inbox`: items not yet classified
- `01_Projects`: time-bound work with an outcome
- `02_Areas`: ongoing responsibilities
- `03_Resources`: reference material and learning
- `04_Archive`: inactive material

## Safe cleanup principles

1. Treat `Downloads` as an inbox, not storage.
2. Keep `Desktop` nearly empty.
3. Archive before deleting.
4. Avoid committing local inventories or machine-specific notes to Git.

## CLI workflow

Recommended sequence:

1. Run `PYTHONPATH=src python3 -m computer_ops init-rules` if you want local filename-based rules.
2. Run `PYTHONPATH=src python3 -m computer_ops plan --write` to generate a local move plan.
3. Review the redacted terminal summary or rerun with `--show-paths` if needed.
4. Run `PYTHONPATH=src python3 -m computer_ops apply <plan-file> --dry-run` before any move.
5. Run `PYTHONPATH=src python3 -m computer_ops apply <plan-file>` only after review.

Default staging destinations:

- `Documents/00_Inbox/Desktop`
- `Documents/00_Inbox/Downloads`
- `Downloads/_Installers`
- `Downloads/_Exports`
- `Downloads/_Media`
- `Downloads/_TempArchive`

The CLI only plans top-level files in `Desktop` and `Downloads`. Hidden files, symlinks, and directories are skipped.

Rule files:

- public defaults live in `config/default_rules.json`
- local overrides live in `.local/rules.json`
- an explicit `--rules /path/to/file.json` override is also supported
