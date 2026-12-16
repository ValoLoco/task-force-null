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
LOCK_DIRS=(
  editors/vscode-extension
  scripts/vscode-extension
  sandbox
)

for lock in "${LOCK_PATHS[@]}"; do
  if [[ ! -f "$lock" ]]; then
    echo "::error::Template lock file missing: ${lock}"
    exit 1
  fi
done

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

merge_python="${tmp}/merge_sboms.py"
cat >"$merge_python" <<'PY'
import json
import sys
from pathlib import Path

out_path = Path(sys.argv[1])
count_path = Path(sys.argv[2])
inputs = sys.argv[3:]

artifacts: list = []
seen: set = set()
counts: dict[str, int] = {}

for arg in inputs:
    if "=" not in arg:
        continue
    lock, path_s = arg.split("=", 1)
    data = json.loads(Path(path_s).read_text())
    items = data.get("artifacts") or data.get("packages") or []
    counts[lock] = len(items)
    for item in items:
        key = json.dumps(item, sort_keys=True)
        if key in seen:
            continue
        seen.add(key)
        artifacts.append(item)

with open(out_path, "w", encoding="utf-8") as handle:
    json.dump({"artifacts": artifacts}, handle, indent=2)
    handle.write("\n")

with open(count_path, "w", encoding="utf-8") as handle:
    json.dump(counts, handle, indent=2)
    handle.write("\n")
PY

merge_args=()
for idx in "${!LOCK_PATHS[@]}"; do
  lock="${LOCK_PATHS[$idx]}"
  dir="${LOCK_DIRS[$idx]}"
  lock_out="${tmp}/lock-$(echo "$lock" | tr '/' '-').json"
  # Catalog npm deps from the lock file without traversing committed node_modules.
  # shellcheck disable=SC2086
  if ! $SYFT_CMD packages "$dir" --exclude '**/node_modules/**' -o json >"$lock_out" 2>/dev/null; then
    if ! $SYFT_CMD scan "dir:${dir}" --exclude '**/node_modules/**' -o json >"$lock_out" 2>/dev/null; then
      $SYFT_CMD "$dir" --exclude '**/node_modules/**' -o json >"$lock_out"
    fi
  fi
  merge_args+=("${lock}=${lock_out}")
done

root_out="${tmp}/root.json"
# shellcheck disable=SC2086
if $SYFT_CMD . \
  --exclude './armory/**' \
  --exclude '**/node_modules/**' \
  -o json >"$root_out" 2>/dev/null; then
  merge_args+=("repo-root=${root_out}")
fi

python3 "$merge_python" sbom-template.json sbom-lock-counts.json "${merge_args[@]}"

python3 - <<'PY'
import json
import sys

locks = (
    "editors/vscode-extension/package-lock.json",
    "scripts/vscode-extension/package-lock.json",
    "sandbox/package-lock.json",
)
counts = json.load(open("sbom-lock-counts.json", encoding="utf-8"))
failed = False
for lock in locks:
    count = int(counts.get(lock, 0))
    print(f"lock_packages path={lock} count={count}")
    if count <= 0:
        print(f"::error::No packages cataloged from lock file {lock}", file=sys.stderr)
        failed = True
if failed:
    sys.exit(1)
PY

# shellcheck disable=SC2086
$SYFT_CMD armory/ecc \
  --exclude '**/node_modules/**' \
  -o json >sbom-armory.json || \
  $SYFT_CMD dir:armory/ecc -o json >sbom-armory.json

cp sbom-template.json sbom.json
echo "Generated sbom-template.json, sbom-lock-counts.json, and sbom-armory.json"