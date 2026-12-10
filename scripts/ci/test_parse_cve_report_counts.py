#!/usr/bin/env python3
"""Tests for parse_cve_report_counts.py."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from parse_cve_report_counts import count_severities, parse_report

FIXTURE = Path(__file__).resolve().parent / "fixtures" / "grype-report-minimal.json"


class ParseCveReportCountsTests(unittest.TestCase):
    def test_fixture_counts_title_and_lower_case(self) -> None:
        critical, high, total = parse_report(FIXTURE)
        self.assertEqual(critical, 2)
        self.assertEqual(high, 2)
        self.assertEqual(total, 6)

    def test_count_severities_uppercase_variants(self) -> None:
        matches = [
            {"vulnerability": {"severity": "CRITICAL"}},
            {"vulnerability": {"severity": "HIGH"}},
        ]
        critical, high, total = count_severities(matches)
        self.assertEqual((critical, high, total), (1, 1, 2))

    def test_count_severities_lowercase_variants(self) -> None:
        matches = [
            {"vulnerability": {"severity": "critical"}},
            {"vulnerability": {"severity": "high"}},
        ]
        critical, high, total = count_severities(matches)
        self.assertEqual((critical, high, total), (1, 1, 2))

    def test_round_trip_json_file(self) -> None:
        payload = json.loads(FIXTURE.read_text(encoding="utf-8"))
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as handle:
            json.dump(payload, handle)
            path = Path(handle.name)
        try:
            self.assertEqual(parse_report(path), (2, 2, 6))
        finally:
            path.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()