#!/usr/bin/env python3
"""Tests for check_grype_db_validate_age_policy.py."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from check_grype_db_validate_age_policy import (
    _collect_env_hits,
    _is_false_setting,
    check_release_workflow,
    check_security_scan_workflow,
)


class GrypeDbPolicyTests(unittest.TestCase):
    def test_is_false_setting(self) -> None:
        self.assertTrue(_is_false_setting("false"))
        self.assertTrue(_is_false_setting("False"))
        self.assertFalse(_is_false_setting("true"))
        self.assertFalse(_is_false_setting(""))

    def test_release_workflow_live_file(self) -> None:
        errors = check_release_workflow()
        self.assertEqual(errors, [])

    def test_security_scan_workflow_live_file(self) -> None:
        errors = check_security_scan_workflow()
        self.assertEqual(errors, [])

    def test_collect_flags_false_on_release_job(self) -> None:
        doc = {
            "jobs": {
                "security-scan": {
                    "steps": [
                        {
                            "name": "Scan",
                            "env": {"GRYPE_DB_VALIDATE_AGE": "false"},
                            "run": "grype",
                        }
                    ]
                }
            }
        }
        hits: list[tuple[str, object, str | None]] = []
        _collect_env_hits(doc, inherited_if=None, location="release.yml", hits=hits)
        self.assertEqual(len(hits), 1)
        self.assertTrue(_is_false_setting(hits[0][1]))

    def test_pr_only_false_allowed_with_if(self) -> None:
        doc = {
            "on": {"pull_request": {"branches": ["main"]}},
            "jobs": {
                "cve": {
                    "steps": [
                        {
                            "name": "Scan",
                            "if": "github.event_name == 'pull_request'",
                            "env": {"GRYPE_DB_VALIDATE_AGE": "false"},
                            "run": "grype",
                        }
                    ]
                }
            }
        }
        hits: list[tuple[str, object, str | None]] = []
        _collect_env_hits(doc, inherited_if=None, location="security-scan.yml", hits=hits)
        if_expr = hits[0][2]
        self.assertIsNotNone(if_expr)
        self.assertIn("pull_request", if_expr or "")


if __name__ == "__main__":
    unittest.main()