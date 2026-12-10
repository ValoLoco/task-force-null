#!/usr/bin/env bash
# Run Grype against sbom.json, tolerate exit 2 (--fail-on), then emit parsed counts.
set -euo pipefail

GRYPE_CMD="${1:?grype command required}"
SBOM_PATH="${2:-sbom.json}"
REPORT_PATH="${3:-cve-report.json}"

if [[ ! -f "$SBOM_PATH" ]]; then
  echo "::error::SBOM missing: ${SBOM_PATH}"
  exit 1
fi

set +e
# shellcheck disable=SC2086
$GRYPE_CMD sbom:"$SBOM_PATH" --fail-on medium -o json >"$REPORT_PATH"
grype_status=$?
set -e

if [[ "$grype_status" -eq 2 ]]; then
  echo "::notice::Grype exit 2 (findings at or above medium); continuing to parse counts."
elif [[ "$grype_status" -ne 0 ]]; then
  echo "::error::Grype failed with exit ${grype_status}"
  exit "$grype_status"
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
bash "${SCRIPT_DIR}/emit_cve_job_outputs.sh" "$REPORT_PATH"