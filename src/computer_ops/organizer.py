from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


PLAN_VERSION = 1
DEFAULT_SOURCES = ("Desktop", "Downloads")
LOCAL_DIRNAME = ".local"
PLANS_DIRNAME = "plans"

DESKTOP_INBOX = Path("Documents/00_Inbox/Desktop")
DOWNLOADS_INBOX = Path("Documents/00_Inbox/Downloads")

MEDIA_EXTENSIONS = {
    ".gif",
    ".heic",
    ".jpeg",
    ".jpg",
    ".m4a",
    ".mov",
    ".mp3",
    ".mp4",
    ".png",
    ".wav",
    ".webm",
}
INSTALLER_EXTENSIONS = {
    ".app",
    ".deb",
    ".dmg",
    ".msi",
    ".pkg",
}
EXPORT_EXTENSIONS = {
    ".csv",
    ".json",
    ".numbers",
    ".tsv",
    ".xlsx",
    ".xml",
}
ARCHIVE_EXTENSIONS = {
    ".7z",
    ".bz2",
    ".gz",
    ".rar",
    ".tar",
    ".tgz",
    ".zip",
}
DOCUMENT_EXTENSIONS = {
    ".doc",
    ".docx",
    ".key",
    ".md",
    ".odt",
    ".pages",
    ".pdf",
    ".ppt",
    ".pptx",
    ".rtf",
    ".txt",
}

DEFAULT_RULES = [
    {
        "name": "desktop_screenshots",
        "sources": ["Desktop"],
        "name_startswith": ["screenshot"],
        "destination": "Downloads/_Media",
        "reason": "desktop screenshot -> media staging",
    },
    {
        "name": "installers",
        "extensions": sorted(INSTALLER_EXTENSIONS),
        "destination": "Downloads/_Installers",
        "reason": "installer/package file",
    },
    {
        "name": "exports",
        "extensions": sorted(EXPORT_EXTENSIONS),
        "destination": "Downloads/_Exports",
        "reason": "export/spreadsheet/data file",
    },
    {
        "name": "media",
        "extensions": sorted(MEDIA_EXTENSIONS),
        "destination": "Downloads/_Media",
        "reason": "media file",
    },
    {
        "name": "archives",
        "extensions": sorted(ARCHIVE_EXTENSIONS),
        "destination": "Downloads/_TempArchive",
        "reason": "archive/bundle file",
    },
    {
        "name": "desktop_default",
        "sources": ["Desktop"],
        "destination": str(DESKTOP_INBOX),
        "reason": "desktop item -> inbox",
    },
    {
        "name": "downloads_documents",
        "sources": ["Downloads"],
        "extensions": sorted(DOCUMENT_EXTENSIONS | {""}),
        "destination": str(DOWNLOADS_INBOX),
        "reason": "downloaded document -> inbox",
    },
    {
        "name": "downloads_default",
        "sources": ["Downloads"],
        "destination": str(DOWNLOADS_INBOX),
        "reason": "unclassified download -> inbox",
    },
]


@dataclass(slots=True)
class PlannedMove:
    action_id: str
    source: str
    destination: str
    reason: str
    size_bytes: int


def _hash_path(path: Path) -> str:
    digest = hashlib.sha256(str(path).encode("utf-8")).hexdigest()
    return digest[:10]


def _is_hidden(path: Path) -> bool:
    return any(part.startswith(".") for part in path.parts)


def _matches_rule(path: Path, rule: dict[str, Any]) -> bool:
    source_name = path.parent.name
    suffix = path.suffix.lower()
    name = path.name.lower()

    sources = rule.get("sources")
    if sources and source_name not in sources:
        return False

    extensions = rule.get("extensions")
    if extensions is not None and suffix not in {ext.lower() for ext in extensions}:
        return False

    startswith = rule.get("name_startswith")
    if startswith and not any(name.startswith(prefix.lower()) for prefix in startswith):
        return False

    contains = rule.get("name_contains")
    if contains and not any(fragment.lower() in name for fragment in contains):
        return False

    return True


def _categorize(path: Path, rules: list[dict[str, Any]]) -> tuple[Path, str]:
    for rule in rules:
        if _matches_rule(path, rule):
            destination = rule["destination"]
            reason = rule["reason"]
            return (Path(destination), reason)
    raise ValueError(f"No matching rule found for {path}")


def _iter_candidates(home: Path) -> list[Path]:
    candidates: list[Path] = []
    for source_name in DEFAULT_SOURCES:
        source = home / source_name
        if not source.exists():
            continue
        for entry in sorted(source.iterdir()):
            if _is_hidden(entry) or entry.is_symlink() or entry.is_dir():
                continue
            candidates.append(entry)
    return candidates


def _repo_root_from_module() -> Path:
    return Path(__file__).resolve().parents[2]


def _default_rules_path() -> Path:
    return _repo_root_from_module() / "config" / "default_rules.json"


def _local_rules_path() -> Path:
    return _repo_root_from_module() / LOCAL_DIRNAME / "rules.json"


def _load_rules_from_file(path: Path) -> list[dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    rules = data.get("rules")
    if not isinstance(rules, list):
        raise ValueError(f"Invalid rules file: {path}")
    return rules


def load_rules(rules_path: Path | None = None) -> list[dict[str, Any]]:
    default_rules_file = _default_rules_path()
    if default_rules_file.exists():
        defaults = _load_rules_from_file(default_rules_file)
    else:
        defaults = DEFAULT_RULES

    if rules_path is not None:
        return _load_rules_from_file(rules_path) + defaults

    local_rules_file = _local_rules_path()
    if local_rules_file.exists():
        return _load_rules_from_file(local_rules_file) + defaults

    return defaults


def build_plan(home: Path, *, rules_path: Path | None = None) -> dict[str, Any]:
    rules = load_rules(rules_path)
    actions: list[PlannedMove] = []

    for entry in _iter_candidates(home):
        target_rel, reason = _categorize(entry, rules)
        destination = home / target_rel / entry.name
        actions.append(
            PlannedMove(
                action_id=_hash_path(entry),
                source=str(entry),
                destination=str(destination),
                reason=reason,
                size_bytes=entry.stat().st_size,
            )
        )

    now = datetime.now(UTC).replace(microsecond=0)
    return {
        "plan_version": PLAN_VERSION,
        "created_at": now.isoformat().replace("+00:00", "Z"),
        "home": str(home),
        "rules_path": str(rules_path) if rules_path else None,
        "actions": [asdict(action) for action in actions],
    }


def _local_plan_dir(repo_root: Path) -> Path:
    return repo_root / LOCAL_DIRNAME / PLANS_DIRNAME


def write_plan(plan: dict[str, Any]) -> Path:
    repo_root = _repo_root_from_module()
    plan_dir = _local_plan_dir(repo_root)
    plan_dir.mkdir(parents=True, exist_ok=True)
    timestamp = plan["created_at"].replace(":", "").replace("-", "")
    filename = f"plan-{timestamp}.json"
    path = plan_dir / filename
    path.write_text(json.dumps(plan, indent=2), encoding="utf-8")
    return path


def _format_path(path: str, show_paths: bool) -> str:
    if show_paths:
        return path
    return f"<redacted:{_hash_path(Path(path))}>"


def print_plan_summary(
    home: Path,
    *,
    write: bool,
    show_paths: bool,
    rules_path: Path | None = None,
) -> None:
    plan = build_plan(home, rules_path=rules_path)
    actions = plan["actions"]

    print(f"Plan created at {plan['created_at']}")
    print(f"Candidate files: {len(actions)}")
    print("Paths are redacted by default. Use --show-paths to reveal local names.")
    if rules_path:
        print(f"Rules override: {rules_path}")
    elif _local_rules_path().exists():
        print(f"Using local rules file: {_local_rules_path()}")
    print("")

    for action in actions[:20]:
        print(
            f"{action['action_id']}  "
            f"{_format_path(action['source'], show_paths)} -> "
            f"{_format_path(action['destination'], show_paths)}"
        )
        print(f"  reason={action['reason']} size={action['size_bytes']}")

    remaining = len(actions) - min(len(actions), 20)
    if remaining > 0:
        print("")
        print(f"... {remaining} more actions omitted from terminal output")

    if write:
        path = write_plan(plan)
        print("")
        print(f"Local plan file written to {path}")


def _load_plan(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("plan_version") != PLAN_VERSION:
        raise ValueError("Unsupported plan version.")
    if not isinstance(data.get("actions"), list):
        raise ValueError("Invalid plan format.")
    return data


def _resolve_destination(path: Path) -> Path:
    if not path.exists():
        return path

    stem = path.stem
    suffix = path.suffix
    counter = 2
    while True:
        candidate = path.with_name(f"{stem} ({counter}){suffix}")
        if not candidate.exists():
            return candidate
        counter += 1


def apply_plan(plan_path: Path, *, dry_run: bool, show_paths: bool) -> None:
    plan = _load_plan(plan_path)
    actions = plan["actions"]
    moved = 0

    print(f"Applying plan: {plan_path}")
    if dry_run:
        print("Dry run only. No files will be moved.")
    print("")

    for action in actions:
        source = Path(action["source"])
        destination = _resolve_destination(Path(action["destination"]))

        if not source.exists():
            print(f"skip {action['action_id']} missing source")
            continue

        print(
            f"{action['action_id']}  "
            f"{_format_path(str(source), show_paths)} -> "
            f"{_format_path(str(destination), show_paths)}"
        )

        if dry_run:
            continue

        destination.parent.mkdir(parents=True, exist_ok=True)
        source.rename(destination)
        moved += 1

    print("")
    print(f"Completed actions: {moved}")


def init_rules(*, force: bool) -> None:
    path = _local_rules_path()
    if path.exists() and not force:
        print(f"Local rules already exist at {path}")
        print("Use --force to overwrite.")
        return

    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "rules": [
            {
                "name": "receipts_to_finance",
                "sources": ["Downloads"],
                "name_contains": ["invoice", "receipt", "statement"],
                "extensions": [".pdf"],
                "destination": "Documents/02_Areas/Finance",
                "reason": "finance document by filename keyword",
            }
        ]
    }
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Local rules template written to {path}")
