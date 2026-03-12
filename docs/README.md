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
