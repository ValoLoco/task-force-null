#!/usr/bin/env bash
# Compute scan status from CVE counts (fail closed when counts are not non-negative integers).
set -euo pipefail

critical="${1:-}"
high="${2:-}"
medium="${3:-}"
total="${4:-}"

is_uint() {
  [[ -n "$1" ]] && [[ "$1" =~ ^[0-9]+$ ]]
}

if ! is_uint "$critical" || ! is_uint "$high" || ! is_uint "$medium" || ! is_uint "$total"; then
  echo "error"
  exit 0
fi

if [[ "$critical" -gt 0 || "$high" -gt 0 ]]; then
  echo "fail"
  exit 0
fi

echo "pass"