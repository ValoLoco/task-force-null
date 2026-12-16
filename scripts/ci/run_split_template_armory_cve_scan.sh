#!/usr/bin/env bash
# Grype template + armory SBOMs; emit template counts for release gate and armory counts for summary.
set -euo pipefail

GRYPE_CMD="${1:?grype command required}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# shellcheck disable=SC2086
$GRYPE_CMD db update

bash "${SCRIPT_DIR}/run_grype_sbom_scan.sh" "$GRYPE_CMD" sbom-template.json cve-report-template.json
bash "${SCRIPT_DIR}/emit_cve_job_outputs.sh" cve-report-template.json

bash "${SCRIPT_DIR}/run_grype_sbom_scan.sh" "$GRYPE_CMD" sbom-armory.json cve-report-armory.json
bash "${SCRIPT_DIR}/emit_cve_job_outputs.sh" cve-report-armory.json armory

cp cve-report-template.json cve-report.json