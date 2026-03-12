# computer-ops

Lightweight local tooling for folder inventory and computer-organization workflows.

## Purpose

This repo is intended to stay safe for public sharing:

- generic Python utilities for local folder inventory
- generic documentation for organization workflows
- no private machine data committed to Git

## Current command

Run from the repo root:

```bash
python3 scripts/inventory.py
```

Or, if installed as a package:

```bash
python3 -m computer_ops inventory
```

This summarizes the top-level contents of:

- `~/Desktop`
- `~/Downloads`
- `~/Documents`

## Privacy model

The code can inspect local folders, but local results should not be committed.

- keep generated reports out of Git
- keep machine-specific notes out of Git
- keep project- or client-specific filenames out of public docs

## Repo structure

```text
computer-ops/
  docs/
  scripts/
  src/computer_ops/
  pyproject.toml
```

## Planned additions

- duplicate filename detection
- screenshot mover with dry-run mode
- age-based cleanup reports
- customizable folder classification rules
