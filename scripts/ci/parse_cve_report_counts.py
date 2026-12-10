#!/usr/bin/env python3
"""Print critical/high/total CVE counts from a Grype JSON report (stdout)."""
import argparse
import json
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="Parse Grype CVE JSON report counts.")
    parser.add_argument(
        "report",
        nargs="?",
        default="cve-report.json",
        help="Path to Grype JSON report (default: cve-report.json)",
    )
    args = parser.parse_args()
    with open(args.report, encoding="utf-8") as f:
        data = json.load(f)
    matches = data.get("matches", [])
    critical = sum(
        1 for m in matches if m.get("vulnerability", {}).get("severity") == "CRITICAL"
    )
    high = sum(
        1 for m in matches if m.get("vulnerability", {}).get("severity") == "HIGH"
    )
    total = len(matches)
    print(f"critical={critical}")
    print(f"high={high}")
    print(f"total={total}")
    return 0


if __name__ == "__main__":
    sys.exit(main())