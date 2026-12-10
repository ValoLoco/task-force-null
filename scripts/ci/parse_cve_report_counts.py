#!/usr/bin/env python3
"""Parse Grype JSON reports and emit GitHub Actions output lines for CVE counts."""

from __future__ import annotations

import json
import sys
from pathlib import Path

HIGH_SEVERITIES = frozenset({"high", "critical"})


def count_severities(matches: list[dict]) -> tuple[int, int, int]:
    critical = 0
    high = 0
    for match in matches:
        severity = (match.get("vulnerability") or {}).get("severity") or ""
        level = severity.casefold()
        if level == "critical":
            critical += 1
        elif level == "high":
            high += 1
    total = len(matches)
    return critical, high, total


def parse_report(path: Path) -> tuple[int, int, int]:
    data = json.loads(path.read_text(encoding="utf-8"))
    matches = data.get("matches") or []
    if not isinstance(matches, list):
        raise ValueError("matches must be a list")
    return count_severities(matches)


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: parse_cve_report_counts.py <cve-report.json>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    critical, high, total = parse_report(path)
    print(f"critical={critical}")
    print(f"high={high}")
    print(f"total={total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())