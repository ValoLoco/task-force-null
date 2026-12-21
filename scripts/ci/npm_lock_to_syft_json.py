#!/usr/bin/env python3
"""Build Syft-compatible SBOM JSON from npm package-lock.json (lockfile v2/v3 packages map)."""

from __future__ import annotations

import json
import sys
from pathlib import Path


def _package_name_from_lock_key(key: str) -> str:
    if not key:
        return ""
    prefix = "node_modules/"
    while key.startswith(prefix):
        key = key[len(prefix) :]
    return key


def artifacts_from_lock(lock_path: Path) -> list[dict]:
    data = json.loads(lock_path.read_text(encoding="utf-8"))
    packages = data.get("packages")
    if not isinstance(packages, dict):
        raise ValueError(f"unsupported lock file (expected packages map): {lock_path}")

    lock_ref = str(lock_path).replace("\\", "/")
    artifacts: list[dict] = []
    seen: set[tuple[str, str]] = set()

    for key, meta in packages.items():
        if not key or not isinstance(meta, dict):
            continue
        version = meta.get("version")
        if not version:
            continue
        name = _package_name_from_lock_key(str(key))
        if not name:
            continue
        dedupe = (name, str(version))
        if dedupe in seen:
            continue
        seen.add(dedupe)
        artifacts.append(
            {
                "name": name,
                "version": str(version),
                "type": "npm",
                "foundBy": "npm-lock-cataloger",
                "language": "javascript",
                "locations": [
                    {
                        "path": lock_ref,
                        "accessPath": lock_ref,
                        "annotations": {"evidence": "primary"},
                    }
                ],
            }
        )

    return artifacts


def main() -> int:
    if len(sys.argv) not in (2, 3):
        print("usage: npm_lock_to_syft_json.py <package-lock.json> [output.json]", file=sys.stderr)
        return 2

    lock_path = Path(sys.argv[1])
    if not lock_path.is_file():
        print(f"error: lock file not found: {lock_path}", file=sys.stderr)
        return 1

    artifacts = artifacts_from_lock(lock_path)
    doc = {"artifacts": artifacts}
    payload = json.dumps(doc, indent=2) + "\n"

    if len(sys.argv) == 3:
        Path(sys.argv[2]).write_text(payload, encoding="utf-8")
    else:
        sys.stdout.write(payload)

    print(f"lock_packages path={lock_path.as_posix()} count={len(artifacts)}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())