#!/usr/bin/env python3
"""Tests for npm_lock_to_syft_json.py."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from npm_lock_to_syft_json import artifacts_from_lock


class NpmLockToSyftJsonTests(unittest.TestCase):
    def test_lockfile_v3_packages(self) -> None:
        payload = {
            "name": "demo",
            "lockfileVersion": 3,
            "packages": {
                "": {"name": "demo", "version": "1.0.0"},
                "node_modules/foo": {"version": "1.2.3"},
                "node_modules/@scope/bar": {"version": "4.5.6"},
            },
        }
        with tempfile.TemporaryDirectory() as tmp:
            lock = Path(tmp) / "package-lock.json"
            lock.write_text(json.dumps(payload), encoding="utf-8")
            artifacts = artifacts_from_lock(lock)
        names = {(a["name"], a["version"]) for a in artifacts}
        self.assertEqual(names, {("foo", "1.2.3"), ("@scope/bar", "4.5.6")})
        self.assertTrue(all(a["type"] == "npm" for a in artifacts))
        self.assertTrue(all("package-lock.json" in a["locations"][0]["path"] for a in artifacts))


if __name__ == "__main__":
    unittest.main()