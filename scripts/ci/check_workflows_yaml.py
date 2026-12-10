#!/usr/bin/env python3
"""Verify every workflow under .github/workflows/ parses with yaml.safe_load."""
from __future__ import annotations

import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("PyYAML required: pip install pyyaml", file=sys.stderr)
    sys.exit(1)


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def workflow_files(workflows_dir: Path) -> list[Path]:
    paths: list[Path] = []
    for pattern in ("*.yml", "*.yaml"):
        paths.extend(workflows_dir.glob(pattern))
    return sorted(set(paths))


def main() -> int:
    workflows_dir = repo_root() / ".github" / "workflows"
    if not workflows_dir.is_dir():
        print(f"missing directory: {workflows_dir}", file=sys.stderr)
        return 1

    errors: list[str] = []
    files = workflow_files(workflows_dir)
    for path in files:
        try:
            with open(path, encoding="utf-8") as f:
                yaml.safe_load(f)
        except yaml.YAMLError as exc:
            errors.append(f"{path}: {exc}")
        except OSError as exc:
            errors.append(f"{path}: {exc}")

    if errors:
        for msg in errors:
            print(msg, file=sys.stderr)
        return 1

    print(f"OK: {len(files)} workflow file(s) parse with yaml.safe_load")
    return 0


if __name__ == "__main__":
    sys.exit(main())