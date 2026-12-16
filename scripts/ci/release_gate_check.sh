#!/usr/bin/env bash
# Release gate: block when upstream jobs did not succeed or status/counts are invalid.
# CRITICAL/HIGH are combined template-owned + armory/ecc totals from the report job.
set -euo pipefail

REPORT_STATUS="${REPORT_STATUS:-}"
CRITICAL="${CRITICAL:-}"
HIGH="${HIGH:-}"
REPORT_JOB_RESULT="${REPORT_JOB_RESULT:-}"
CVE_JOB_RESULT="${CVE_JOB_RESULT:-}"

fail_gate() {
  echo "::error::$1"
  exit 1
}

if [[ "$CVE_JOB_RESULT" != "success" ]]; then
  fail_gate "CVE scanning job did not succeed (result=${CVE_JOB_RESULT:-missing}); release blocked."
fi

if [[ "$REPORT_JOB_RESULT" != "success" ]]; then
  fail_gate "Security report job did not succeed (result=${REPORT_JOB_RESULT:-missing}); release blocked."
fi

if [[ -z "$REPORT_STATUS" ]]; then
  fail_gate "Security scan status is empty; release blocked."
fi

case "$REPORT_STATUS" in
  pass) ;;
  fail)
    fail_gate "Security scan failed (critical/high findings); release blocked."
    ;;
  error)
    fail_gate "Security scan status is error (invalid counts); release blocked."
    ;;
  *)
    fail_gate "Security scan status unknown (${REPORT_STATUS}); release blocked."
    ;;
esac

is_uint() {
  [[ -n "$1" ]] && [[ "$1" =~ ^[0-9]+$ ]]
}

if ! is_uint "$CRITICAL" || ! is_uint "$HIGH"; then
  fail_gate "CVE critical/high counts missing or invalid; release blocked."
fi

echo "Release gate: status=${REPORT_STATUS}, combined_critical=${CRITICAL}, combined_high=${HIGH}"