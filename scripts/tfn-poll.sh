#!/usr/bin/env bash
# Compare remote manifest hash to .tfn-synced-hash (minimal bytes).
set -euo pipefail

_SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
_DEFAULT_ROOT="$(cd "${_SCRIPT_DIR}/.." && pwd)"
REPO_ROOT="${TFN_REPO_ROOT:-${_DEFAULT_ROOT}}"
HASH_FILE="${TFN_SYNCED_HASH_FILE:-${REPO_ROOT}/.tfn-synced-hash}"
RAW_BASE="${TFN_MANIFEST_RAW_URL:-https://raw.githubusercontent.com/ValoLoco/task-force-null/main/template/manifest.json}"
LOCAL_MANIFEST=""
DO_PULL=0

usage() {
  echo "Usage: tfn-poll.sh [--local PATH] [--pull]" >&2
  exit 1
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --local)
      LOCAL_MANIFEST="${2:-}"
      [[ -n "$LOCAL_MANIFEST" ]] || usage
      shift 2
      ;;
    --pull)
      DO_PULL=1
      shift
      ;;
    -h|--help)
      usage
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage
      ;;
  esac
done

fetch_manifest() {
  if [[ -n "$LOCAL_MANIFEST" ]]; then
    cat "$LOCAL_MANIFEST"
    return 0
  fi
  if command -v curl >/dev/null 2>&1; then
    curl -fsSL --max-time 15 "$RAW_BASE"
    return 0
  fi
  if git -C "$REPO_ROOT" rev-parse --git-dir >/dev/null 2>&1; then
    git -C "$REPO_ROOT" show "origin/main:template/manifest.json" 2>/dev/null \
      || git -C "$REPO_ROOT" show "HEAD:template/manifest.json"
    return 0
  fi
  echo "tfn-poll: no curl or git manifest source" >&2
  return 1
}

parse_hash() {
  python3 - "$1" <<'PY'
import json, sys
data = json.loads(sys.argv[1])
print(data.get("hash", ""))
PY
}

parse_surfaces() {
  python3 - "$1" <<'PY'
import json, sys
data = json.loads(sys.argv[1])
surfaces = data.get("surfaces") or []
print(" ".join(surfaces))
PY
}

manifest_json="$(fetch_manifest)"
remote_hash="$(parse_hash "$manifest_json")"
[[ -n "$remote_hash" ]] || {
  echo "tfn-poll: manifest missing hash" >&2
  exit 1
}

local_hash=""
if [[ -f "$HASH_FILE" ]]; then
  local_hash="$(tr -d '[:space:]' <"$HASH_FILE")"
fi

if [[ "$remote_hash" == "$local_hash" ]]; then
  echo "UP_TO_DATE"
  exit 0
fi

surfaces="$(parse_surfaces "$manifest_json")"
echo "CHANGED ${surfaces}"

if [[ "$DO_PULL" -eq 1 ]]; then
  if ! git -C "$REPO_ROOT" rev-parse --git-dir >/dev/null 2>&1; then
    echo "tfn-poll: --pull requires a git checkout" >&2
    exit 1
  fi
  git -C "$REPO_ROOT" fetch origin main
  if ! git -C "$REPO_ROOT" merge --ff-only origin/main; then
    echo "tfn-poll: fast-forward pull failed" >&2
    exit 1
  fi
  printf '%s\n' "$remote_hash" >"$HASH_FILE"
fi

exit 0