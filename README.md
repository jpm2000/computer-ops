# computer-ops

Lightweight local tooling for folder inventory and computer-organization workflows.

## Purpose

This repo is intended to stay safe for public sharing:

- generic Python utilities for local folder inventory
- generic documentation for organization workflows
- no private machine data committed to Git

## Current commands

Run from the repo root:

```bash
python3 scripts/inventory.py
```

Or, if installed as a package:

```bash
python3 -m pip install -e .
python3 -m computer_ops inventory
```

For ad-hoc runs without installation:

```bash
PYTHONPATH=src python3 -m computer_ops inventory
```

This summarizes the top-level contents of:

- `~/Desktop`
- `~/Downloads`
- `~/Documents`

To create a local-only organization plan:

```bash
PYTHONPATH=src python3 -m computer_ops plan --write
```

This scans top-level files in `~/Desktop` and `~/Downloads`, proposes moves into staging folders, and writes a local plan file under `.local/plans/`.

To review sensitive paths in the terminal:

```bash
PYTHONPATH=src python3 -m computer_ops plan --show-paths
```

To initialize a local editable rules file:

```bash
PYTHONPATH=src python3 -m computer_ops init-rules
```

This writes `.local/rules.json`, which is ignored by Git. Local rules are evaluated before the public defaults in `config/default_rules.json`.

To test a separate rules file explicitly:

```bash
PYTHONPATH=src python3 -m computer_ops plan --rules /path/to/rules.json --show-paths
```

To preview an apply step:

```bash
PYTHONPATH=src python3 -m computer_ops apply .local/plans/plan-YYYYMMDDTHHMMSSZ.json --dry-run
```

To execute the plan:

```bash
PYTHONPATH=src python3 -m computer_ops apply .local/plans/plan-YYYYMMDDTHHMMSSZ.json
```

## Privacy model

The code can inspect local folders, but local results should not be committed.

- keep generated reports out of Git
- keep machine-specific notes out of Git
- keep project- or client-specific filenames out of public docs
- keep generated plans under `.local/`, which is Git-ignored
- keep terminal output redacted unless `--show-paths` is intentionally used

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
