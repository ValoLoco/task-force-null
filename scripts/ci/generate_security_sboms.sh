#!/usr/bin/env bash
# Build template-owned and armory SBOMs (explicit npm lock files; no node_modules tree).
set -euo pipefail

SYFT_CMD="${1:?syft command required}"
REPO_ROOT="${2:-.}"

cd "$REPO_ROOT"

LOCK_PATHS=(
  editors/vscode-extension/package-lock.json
  scripts/vscode-extension/package-lock.json
  sandbox/package-lock.json
)

for lock in "${LOCK_PATHS[@]}"; do
  if [[ ! -f "$lock" ]]; then
    echo "::error::Template lock file missing: ${lock}"
    exit 1
  fi
done

# shellcheck disable=SC2086
if ! $SYFT_CMD scan \
    "file:${LOCK_PATHS[0]}" \
    "file:${LOCK_PATHS[1]}" \
    "file:${LOCK_PATHS[2]}" \
    dir:. \
    --exclude './armory/**' \
    --exclude '**/node_modules/**' \
    -o json >sbom-template.json
then
  echo "::notice::syft scan multi-target failed; falling back to lock files plus root dir"
  tmp="$(mktemp -d)"
  # shellcheck disable=SC2086
  $SYFT_CMD "${LOCK_PATHS[0]}" -o json >"${tmp}/lock0.json"
  $SYFT_CMD "${LOCK_PATHS[1]}" -o json >"${tmp}/lock1.json"
  $SYFT_CMD "${LOCK_PATHS[2]}" -o json >"${tmp}/lock2.json"
  # shellcheck disable=SC2086
  $SYFT_CMD . --exclude './armory' --exclude '**/node_modules' -o json >"${tmp}/root.json" || \
    $SYFT_CMD . -o json >"${tmp}/root.json"
  python3 - "${tmp}" <<'PY' >sbom-template.json
import json, sys
from pathlib import Path

tmp = Path(sys.argv[1])
artifacts: list = []
seen: set = set()
for path in sorted(tmp.glob("*.json")):
    data = json.loads(path.read_text())
    for item in data.get("artifacts") or data.get("packages") or []:
        key = json.dumps(item, sort_keys=True)
        if key not in seen:
            seen.add(key)
            artifacts.append(item)
json.dump({"artifacts": artifacts}, sys.stdout, indent=2)
PY
  rm -rf "$tmp"
fi

# shellcheck disable=SC2086
$SYFT_CMD armory/ecc \
  --exclude '**/node_modules/**' \
  -o json >sbom-armory.json || \
  $SYFT_CMD dir:armory/ecc -o json >sbom-armory.json

cp sbom-template.json sbom.json

echo "Generated sbom-template.json and sbom-armory.json"