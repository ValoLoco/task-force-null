#!/usr/bin/env bash
# Single entry point to align a task force checkout with template/manifest.json.
set -euo pipefail

REPO_REMOTE="${TFN_REPO:-https://github.com/ValoLoco/task-force-null.git}"

TASKFORCE_NAME=""
REPO_DIR=""
DRY_RUN=0

usage() {
  echo "Usage: provision-taskforce.sh <taskforce-name> [--repo-dir DIR] [--dry-run]" >&2
  exit 1
}

[[ $# -ge 1 ]] || usage
TASKFORCE_NAME="$1"
shift

while [[ $# -gt 0 ]]; do
  case "$1" in
    --repo-dir)
      REPO_DIR="${2:-}"
      [[ -n "$REPO_DIR" ]] || usage
      shift 2
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    *)
      usage
      ;;
  esac
done

if [[ -z "$REPO_DIR" ]]; then
  REPO_DIR="${TMPDIR:-/tmp}/task-force-null-${TASKFORCE_NAME}"
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

run() {
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[dry-run] $*"
    return 0
  fi
  "$@"
}

ensure_checkout() {
  if [[ -d "$REPO_DIR/.git" ]]; then
    run git -C "$REPO_DIR" fetch origin main
    run git -C "$REPO_DIR" merge --ff-only origin/main
    return 0
  fi
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[dry-run] git clone $REPO_REMOTE $REPO_DIR"
    return 0
  fi
  mkdir -p "$(dirname "$REPO_DIR")"
  git clone "$REPO_REMOTE" "$REPO_DIR"
}

ensure_checkout

if [[ "$DRY_RUN" -eq 1 ]]; then
  echo "ALIGNED dry-run"
  exit 0
fi

export TFN_REPO_ROOT="$REPO_DIR"
export TFN_SYNCED_HASH_FILE="${REPO_DIR}/.tfn-synced-hash"

"${SCRIPT_DIR}/tfn-poll.sh" --pull

manifest_path="${REPO_DIR}/template/manifest.json"
[[ -f "$manifest_path" ]] || {
  echo "MISALIGNED missing template/manifest.json"
  exit 1
}

manifest_hash="$(python3 - "$manifest_path" <<'PY'
import json, sys
from pathlib import Path
print(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["hash"])
PY
)"

stored_hash="$(tr -d '[:space:]' <"${REPO_DIR}/.tfn-synced-hash")"
if [[ "$manifest_hash" != "$stored_hash" ]]; then
  echo "MISALIGNED hash file (want ${manifest_hash}, have ${stored_hash})"
  exit 1
fi

align_json="${REPO_DIR}/.tfn-taskforce.json"
new_json="$(python3 - "${TASKFORCE_NAME}" "${manifest_hash}" <<'PY'
import json, sys
from datetime import datetime
from zoneinfo import ZoneInfo
name, h = sys.argv[1], sys.argv[2]
ts = datetime.now(ZoneInfo("Europe/Madrid")).isoformat(timespec="seconds")
print(json.dumps({"name": name, "hash": h, "aligned_at": ts}, indent=2, sort_keys=True) + "\n")
PY
)"

if [[ ! -f "$align_json" ]] || [[ "$(cat "$align_json")" != "$new_json" ]]; then
  printf '%s' "$new_json" >"$align_json"
fi

echo "ALIGNED ${manifest_hash}"
exit 0