#!/usr/bin/env python3
"""Report npm package counts per template package-lock.json in a Syft JSON SBOM."""

from __future__ import annotations

import json
import os
import sys
from collections import defaultdict
from pathlib import Path

TEMPLATE_LOCKS = (
    "editors/vscode-extension/package-lock.json",
    "scripts/vscode-extension/package-lock.json",
    "sandbox/package-lock.json",
)


def _norm_path(path: str) -> str:
    return path.replace("\\", "/")


def _lock_for_location(path: str) -> str | None:
    norm = _norm_path(path)
    for lock in TEMPLATE_LOCKS:
        if lock in norm or norm.endswith(lock):
            return lock
    return None


def count_packages_by_lock(sbom: dict) -> dict[str, int]:
    counts: dict[str, int] = {lock: 0 for lock in TEMPLATE_LOCKS}
    seen: dict[str, set[str]] = defaultdict(set)

    artifacts = sbom.get("artifacts") or sbom.get("packages") or []
    if not isinstance(artifacts, list):
        raise ValueError("SBOM artifacts/packages must be a list")

    for item in artifacts:
        if not isinstance(item, dict):
            continue
        name = str(item.get("name") or item.get("id") or "")
        version = str(item.get("version") or "")
        pkg_key = f"{name}@{version}" if version else name
        locations = item.get("locations") or []
        if not locations and isinstance(item.get("metadata"), dict):
            meta_path = item["metadata"].get("path")
            if meta_path:
                locations = [{"path": meta_path}]
        for loc in locations:
            if not isinstance(loc, dict):
                continue
            path = loc.get("path") or loc.get("realPath") or ""
            lock = _lock_for_location(str(path))
            if lock and pkg_key not in seen[lock]:
                seen[lock].add(pkg_key)
                counts[lock] += 1

    return counts


def load_counts(sbom_path: Path) -> dict[str, int]:
    sidecar = sbom_path.parent / "sbom-lock-counts.json"
    if sidecar.is_file():
        raw = json.loads(sidecar.read_text(encoding="utf-8"))
        if isinstance(raw, dict):
            return {lock: int(raw.get(lock, 0)) for lock in TEMPLATE_LOCKS}
    sbom = json.loads(sbom_path.read_text(encoding="utf-8"))
    return count_packages_by_lock(sbom)


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: sbom_lockfile_package_counts.py <sbom-template.json>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"error: SBOM not found: {path}", file=sys.stderr)
        return 1
    try:
        counts = load_counts(path)
    except (json.JSONDecodeError, ValueError, TypeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    for lock in TEMPLATE_LOCKS:
        print(f"lock_packages path={lock} count={counts[lock]}")

    step_summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if step_summary:
        with open(step_summary, "a", encoding="utf-8") as handle:
            handle.write("## Template npm lock files in SBOM\n\n")
            handle.write("| Lock file | Packages in SBOM |\n")
            handle.write("| --- | ---: |\n")
            for lock in TEMPLATE_LOCKS:
                handle.write(f"| `{lock}` | {counts[lock]} |\n")
            handle.write("\n")

    if any(counts[lock] <= 0 for lock in TEMPLATE_LOCKS):
        print(
            "error: one or more template lock files have zero packages in SBOM",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())