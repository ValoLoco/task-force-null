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
        critical, high, medium, total = parse_report(FIXTURE)
        self.assertEqual(critical, 0)
        self.assertEqual(high, 2)
        self.assertEqual(medium, 3)
        self.assertEqual(total, 5)

    def test_count_severities_uppercase_variants(self) -> None:
        matches = [
            {"vulnerability": {"severity": "CRITICAL"}},
            {"vulnerability": {"severity": "HIGH"}},
        ]
        critical, high, medium, total = count_severities(matches)
        self.assertEqual((critical, high, medium, total), (1, 1, 0, 2))

    def test_count_severities_lowercase_variants(self) -> None:
        matches = [
            {"vulnerability": {"severity": "critical"}},
            {"vulnerability": {"severity": "high"}},
        ]
        critical, high, medium, total = count_severities(matches)
        self.assertEqual((critical, high, medium, total), (1, 1, 0, 2))

    def test_garbage_json_raises(self) -> None:
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as handle:
            handle.write("not-json")
            path = Path(handle.name)
        try:
            with self.assertRaises(ValueError):
                parse_report(path)
        finally:
            path.unlink(missing_ok=True)

    def test_missing_file_raises(self) -> None:
        path = Path("/tmp/tfn-nonexistent-grype-report.json")
        with self.assertRaises(ValueError):
            parse_report(path)

    def test_no_matches_key_yields_zero_counts(self) -> None:
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as handle:
            handle.write("{}")
            path = Path(handle.name)
        try:
            self.assertEqual(parse_report(path), (0, 0, 0, 0))
        finally:
            path.unlink(missing_ok=True)

    def test_round_trip_json_file(self) -> None:
        payload = json.loads(FIXTURE.read_text(encoding="utf-8"))
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as handle:
            json.dump(payload, handle)
            path = Path(handle.name)
        try:
            self.assertEqual(parse_report(path), (0, 2, 3, 5))
        finally:
            path.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()