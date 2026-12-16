#!/usr/bin/env python3
"""Parse Grype JSON reports and print GitHub Actions style count lines."""

from __future__ import annotations

import json
import sys
from pathlib import Path


def count_severities(matches: list[dict]) -> tuple[int, int, int, int]:
    critical = 0
    high = 0
    medium = 0
    for match in matches:
        severity = (match.get("vulnerability") or {}).get("severity") or ""
        level = severity.casefold()
        if level == "critical":
            critical += 1
        elif level == "high":
            high += 1
        elif level == "medium":
            medium += 1
    total = len(matches)
    return critical, high, medium, total


def parse_report(path: Path) -> tuple[int, int, int, int]:
    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ValueError(f"cannot read report: {exc}") from exc
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError("report root must be a JSON object")
    matches = data.get("matches")
    if matches is None:
        matches = []
    if not isinstance(matches, list):
        raise ValueError("matches must be a list")
    return count_severities(matches)


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: parse_cve_report_counts.py <cve-report.json>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"error: report file not found: {path}", file=sys.stderr)
        return 1
    try:
        critical, high, medium, total = parse_report(path)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"critical={critical}")
    print(f"high={high}")
    print(f"medium={medium}")
    print(f"total={total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())