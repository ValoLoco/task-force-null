#!/usr/bin/env python3
"""Tests for sbom_lockfile_package_counts.py."""

from __future__ import annotations

import unittest

from sbom_lockfile_package_counts import TEMPLATE_LOCKS, count_packages_by_lock


class SbomLockfilePackageCountsTests(unittest.TestCase):
    def test_counts_packages_per_lock_path(self) -> None:
        sbom = {
            "artifacts": [
                {
                    "name": "left-pad",
                    "version": "1.0.0",
                    "locations": [{"path": "/repo/editors/vscode-extension/package-lock.json"}],
                },
                {
                    "name": "lodash",
                    "version": "4.0.0",
                    "locations": [{"path": "/repo/scripts/vscode-extension/package-lock.json"}],
                },
                {
                    "name": "ws",
                    "version": "8.0.0",
                    "locations": [{"path": "/repo/sandbox/package-lock.json"}],
                },
            ]
        }
        counts = count_packages_by_lock(sbom)
        self.assertEqual(counts[TEMPLATE_LOCKS[0]], 1)
        self.assertEqual(counts[TEMPLATE_LOCKS[1]], 1)
        self.assertEqual(counts[TEMPLATE_LOCKS[2]], 1)


if __name__ == "__main__":
    unittest.main()