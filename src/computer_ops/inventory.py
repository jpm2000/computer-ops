from __future__ import annotations

from collections import Counter
from pathlib import Path


TARGET_FOLDERS = ("Desktop", "Downloads", "Documents")


def summarize(folder: Path) -> list[str]:
    counts: Counter[str] = Counter()
    total = 0

    for entry in folder.iterdir():
        if entry.name.startswith("."):
            continue
        total += 1
        kind = "<dir>" if entry.is_dir() else (entry.suffix.lower() or "<noext>")
        counts[kind] += 1

    lines = [f"[{folder.name}] total={total}"]
    for kind, count in counts.most_common(12):
        lines.append(f"  {kind:>8}  {count}")
    lines.append("")
    return lines


def print_inventory(home: Path) -> None:
    for name in TARGET_FOLDERS:
        folder = home / name
        if not folder.exists():
            continue
        for line in summarize(folder):
            print(line)
