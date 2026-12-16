#!/usr/bin/env python3
"""Tests for sbom_lockfile_package_counts.py."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from sbom_lockfile_package_counts import TEMPLATE_LOCKS, count_packages_by_lock, load_counts


class SbomLockfilePackageCountsTests(unittest.TestCase):
    def test_counts_packages_per_lock_path(self) -> None:
        sbom = {
            "artifacts": [
                {
                    "name": "left-pad",
                    "version": "1.0.0",
                    "locations": [{"path": "/repo/editors/vscode-extension/package-lock.json"}],
                },
            ]
        }
        counts = count_packages_by_lock(sbom)
        self.assertEqual(counts[TEMPLATE_LOCKS[0]], 1)

    def test_load_counts_from_sidecar(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sbom_path = root / "sbom-template.json"
            sbom_path.write_text("{}", encoding="utf-8")
            sidecar = root / "sbom-lock-counts.json"
            sidecar.write_text(
                json.dumps(
                    {
                        TEMPLATE_LOCKS[0]: 10,
                        TEMPLATE_LOCKS[1]: 11,
                        TEMPLATE_LOCKS[2]: 12,
                    }
                ),
                encoding="utf-8",
            )
            counts = load_counts(sbom_path)
            self.assertEqual(counts[TEMPLATE_LOCKS[0]], 10)
            self.assertEqual(counts[TEMPLATE_LOCKS[1]], 11)
            self.assertEqual(counts[TEMPLATE_LOCKS[2]], 12)


if __name__ == "__main__":
    unittest.main()