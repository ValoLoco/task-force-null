#!/usr/bin/env bash
# Parse a Grype JSON report and write job outputs (fail closed on parser errors).
set -euo pipefail

REPORT_PATH="${1:-cve-report.json}"
OUTPUT_PREFIX="${2:-}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"

output_key() {
  local base="$1"
  if [[ -n "$OUTPUT_PREFIX" ]]; then
    echo "${OUTPUT_PREFIX}_${base}"
  else
    echo "$base"
  fi
}

if [[ ! -f "$REPORT_PATH" ]]; then
  echo "::error::CVE report file missing: ${REPORT_PATH}"
  exit 1
fi

parse_out="$(mktemp)"
if ! python3 "${REPO_ROOT}/scripts/ci/parse_cve_report_counts.py" "$REPORT_PATH" >"$parse_out"; then
  echo "::error::CVE count parser failed for ${REPORT_PATH}"
  rm -f "$parse_out"
  exit 1
fi

declare -A counts
while IFS= read -r line; do
  [[ "$line" == *=* ]] || continue
  key="${line%%=*}"
  val="${line#*=}"
  counts["$key"]="$val"
done <"$parse_out"
rm -f "$parse_out"

for key in critical high medium total; do
  val="${counts[$key]:-}"
  if [[ -z "$val" ]] || ! [[ "$val" =~ ^[0-9]+$ ]]; then
    echo "::error::Invalid or missing ${key} count from parser"
    exit 1
  fi
done

{
  echo "$(output_key critical)=${counts[critical]}"
  echo "$(output_key high)=${counts[high]}"
  echo "$(output_key medium)=${counts[medium]}"
  echo "$(output_key total)=${counts[total]}"
} >>"${GITHUB_OUTPUT:-/dev/null}"

if [[ -z "$OUTPUT_PREFIX" && -n "${GITHUB_STEP_SUMMARY:-}" ]]; then
  {
    echo "## CVE scan counts (template-owned, release gate)"
    echo ""
    echo "| Severity | Count |"
    echo "| --- | ---: |"
    echo "| Critical | ${counts[critical]} |"
    echo "| High | ${counts[high]} |"
    echo "| Medium | ${counts[medium]} |"
    echo "| Total matches | ${counts[total]} |"
    echo ""
  } >>"$GITHUB_STEP_SUMMARY"
elif [[ "$OUTPUT_PREFIX" == "armory" && -n "${GITHUB_STEP_SUMMARY:-}" ]]; then
  {
    echo "## CVE scan counts (armory/ecc, informational)"
    echo ""
    echo "| Severity | Count |"
    echo "| --- | ---: |"
    echo "| Critical | ${counts[critical]} |"
    echo "| High | ${counts[high]} |"
    echo "| Medium | ${counts[medium]} |"
    echo "| Total matches | ${counts[total]} |"
    echo ""
  } >>"$GITHUB_STEP_SUMMARY"
fi