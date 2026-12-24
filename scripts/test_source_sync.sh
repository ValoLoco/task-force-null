#!/usr/bin/env bash
# Tests for manifest, sync_template, tfn-poll, and provision-taskforce.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

fail() { echo "FAIL: $*" >&2; exit 1; }

python3 -m py_compile \
  "${ROOT}/scripts/manifest.py" \
  "${ROOT}/scripts/sync_template.py" \
  || fail "py_compile"

bash -n "${ROOT}/scripts/tfn-poll.sh" || fail "tfn-poll bash -n"
bash -n "${ROOT}/scripts/provision-taskforce.sh" || fail "provision bash -n"

[[ -x "${ROOT}/scripts/tfn-poll.sh" ]] || fail "tfn-poll not executable"
[[ -x "${ROOT}/scripts/provision-taskforce.sh" ]] || fail "provision not executable"

python3 "${ROOT}/scripts/sync_template.py" || fail "sync_template generate"
python3 "${ROOT}/scripts/sync_template.py" --check || fail "sync_template --check"

manifest="${ROOT}/template/manifest.json"
[[ -f "$manifest" ]] || fail "missing manifest"
python3 - "$manifest" <<'PY' || fail "manifest schema"
import json, sys
from pathlib import Path
m = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
need = {"schema", "hash", "generated", "version", "surfaces"}
extra = set(m.keys()) - need
if extra:
    raise SystemExit(f"unexpected manifest keys: {extra}")
if m["schema"] != 1:
    raise SystemExit("schema must be 1")
if len(m["hash"]) != 12:
    raise SystemExit("hash must be 12 chars")
if "+" not in m["generated"] and "T" not in m["generated"]:
    raise SystemExit("generated must look like ISO time")
PY

OUT="$("${ROOT}/scripts/tfn-poll.sh" --local "$manifest" 2>&1)" || fail "poll local"
echo "$OUT" | grep -qE '^(UP_TO_DATE|CHANGED)' || fail "poll output format"

HASH_FILE="${TMP}/.tfn-synced-hash"
printf '000000000000\n' >"$HASH_FILE"
export TFN_SYNCED_HASH_FILE="$HASH_FILE"
export TFN_REPO_ROOT="$ROOT"
OUT="$("${ROOT}/scripts/tfn-poll.sh" --local "$manifest" 2>&1)" || fail "poll changed"
echo "$OUT" | grep -q '^CHANGED' || fail "expected CHANGED"

OUT="$(python3 "${ROOT}/scripts/tfn.py" provision test-force --repo-dir "$ROOT" --dry-run 2>&1)" || fail "tfn provision dry-run"
echo "$OUT" | grep -q 'ALIGNED' || fail "provision dry-run output"

echo "test_source_sync: ok"