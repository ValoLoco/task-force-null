#!/usr/bin/env bash
# Grype template + armory SBOMs; emit template counts for release gate and armory counts for summary.
set -euo pipefail

GRYPE_CMD="${1:?grype command required}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

GRYPE_DB_UPDATE_TRIES="${GRYPE_DB_UPDATE_TRIES:-3}"
GRYPE_DB_UPDATE_DELAY_SECONDS="${GRYPE_DB_UPDATE_DELAY_SECONDS:-15}"

# grype db update calls the vulnerability DB service; on GH runners this can
# blink (rate limit / transient network). Retry instead of failing the whole
# security scan, then fall back to the cached DB rather than aborting.
db_updated=0
for ((attempt = 1; attempt <= GRYPE_DB_UPDATE_TRIES; attempt++)); do
  if $GRYPE_CMD db update; then
    db_updated=1
    break
  fi
  if [[ "$attempt" -lt "$GRYPE_DB_UPDATE_TRIES" ]]; then
    echo "::notice::grype db update attempt $attempt/$GRYPE_DB_UPDATE_TRIES failed; retrying in ${GRYPE_DB_UPDATE_DELAY_SECONDS}s"
    sleep "$GRYPE_DB_UPDATE_DELAY_SECONDS"
  fi
done

if [[ "$db_updated" -eq 1 ]]; then
  echo "::notice::grype vulnerability database updated"
else
  echo "::warning::grype db update failed after $GRYPE_DB_UPDATE_TRIES attempts; scanning with cached vulnerability database"
fi

bash "${SCRIPT_DIR}/run_grype_sbom_scan.sh" "$GRYPE_CMD" sbom-template.json cve-report-template.json
bash "${SCRIPT_DIR}/emit_cve_job_outputs.sh" cve-report-template.json

bash "${SCRIPT_DIR}/run_grype_sbom_scan.sh" "$GRYPE_CMD" sbom-armory.json cve-report-armory.json
bash "${SCRIPT_DIR}/emit_cve_job_outputs.sh" cve-report-armory.json armory

cp cve-report-template.json cve-report.json