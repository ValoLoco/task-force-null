#!/usr/bin/env bash
# Fail-closed regression tests for CVE parsing and release gate.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
cd "$REPO_ROOT"

PASS=0
FAIL=0

ok_case() {
  local name="$1"
  echo "OK   case ${name}"
  PASS=$((PASS + 1))
}

fail_case() {
  local name="$1"
  local detail="${2:-}"
  echo "FAIL case ${name}${detail:+: ${detail}}" >&2
  FAIL=$((FAIL + 1))
}

assert_exit_named() {
  local name="$1"
  local want="$2"
  shift 2
  set +e
  "$@"
  local got=$?
  set -e
  if [[ "$got" -eq "$want" ]]; then
    ok_case "${name}"
  else
    fail_case "${name}" "expected exit ${want}, got ${got}"
  fi
}

assert_gate_fails() {
  local name="$1"
  shift
  set +e
  env "$@" bash "${SCRIPT_DIR}/release_gate_check.sh" >/dev/null 2>&1
  local got=$?
  set -e
  if [[ "$got" -ne 0 ]]; then
    ok_case "${name}"
  else
    fail_case "${name}" "expected non-zero exit"
  fi
}

assert_gate_passes() {
  local name="$1"
  shift
  set +e
  env "$@" bash "${SCRIPT_DIR}/release_gate_check.sh" >/dev/null 2>&1
  local got=$?
  set -e
  if [[ "$got" -eq 0 ]]; then
    ok_case "${name}"
  else
    fail_case "${name}" "expected exit 0, got ${got}"
  fi
}

assert_eval_status() {
  local name="$1"
  local want="$2"
  shift 2
  local got
  got=$(bash "${SCRIPT_DIR}/eval_security_scan_status.sh" "$@")
  if [[ "$got" == "$want" ]]; then
    ok_case "${name}"
  else
    fail_case "${name}" "expected status ${want}, got ${got}"
  fi
}

echo "test_fail_closed_security: repo=${REPO_ROOT}"

# 1. parse_garbage_json
printf '%s' 'not-json' > /tmp/tfn-garbage-cve.json
assert_exit_named parse_garbage_json 1 python3 scripts/ci/parse_cve_report_counts.py /tmp/tfn-garbage-cve.json

# 2. parse_missing_report_file
assert_exit_named parse_missing_report_file 1 \
  python3 scripts/ci/parse_cve_report_counts.py /tmp/tfn-does-not-exist-cve.json

# 3. parse_no_matches_key (empty object: matches defaults to empty list)
printf '{}' > /tmp/tfn-no-matches-key.json
assert_exit_named parse_no_matches_key 0 python3 scripts/ci/parse_cve_report_counts.py /tmp/tfn-no-matches-key.json

# 4. release_gate_empty_report_status
assert_gate_fails release_gate_empty_report_status \
  REPORT_STATUS="" CRITICAL=0 HIGH=0 REPORT_JOB_RESULT=success CVE_JOB_RESULT=success

# 5. release_gate_absent_critical_high_counts
assert_gate_fails release_gate_absent_critical_high_counts \
  REPORT_STATUS=pass CRITICAL="" HIGH="" REPORT_JOB_RESULT=success CVE_JOB_RESULT=success

# 6. release_gate_cve_job_failed
assert_gate_fails release_gate_cve_job_failed \
  REPORT_STATUS=pass CRITICAL=0 HIGH=0 REPORT_JOB_RESULT=success CVE_JOB_RESULT=failure

# 7. release_gate_cve_job_never_ran_skipped
assert_gate_fails release_gate_cve_job_never_ran_skipped \
  REPORT_STATUS=pass CRITICAL=0 HIGH=0 REPORT_JOB_RESULT=success CVE_JOB_RESULT=skipped

# 8. release_gate_cve_job_cancelled
assert_gate_fails release_gate_cve_job_cancelled \
  REPORT_STATUS=pass CRITICAL=0 HIGH=0 REPORT_JOB_RESULT=success CVE_JOB_RESULT=cancelled

# 9. release_gate_report_job_skipped
assert_gate_fails release_gate_report_job_skipped \
  REPORT_STATUS=pass CRITICAL=0 HIGH=0 REPORT_JOB_RESULT=skipped CVE_JOB_RESULT=success

# 10. emit_rejects_garbage_json
assert_exit_named emit_rejects_garbage_json 1 bash scripts/ci/emit_cve_job_outputs.sh /tmp/tfn-garbage-cve.json

# 11. emit_rejects_truncated_json
assert_exit_named emit_rejects_truncated_json 1 env GITHUB_OUTPUT=/tmp/tfn-gh-out.txt bash -c '
  printf "{" > /tmp/tfn-grype-stub.json
  bash scripts/ci/emit_cve_job_outputs.sh /tmp/tfn-grype-stub.json
'

# 12. grype_scan_nonzero_exits_propagate
printf '{}' > /tmp/tfn-empty-sbom.json
assert_exit_named grype_scan_nonzero_exits_propagate 1 \
  bash scripts/ci/run_grype_sbom_scan.sh "false" /tmp/tfn-empty-sbom.json /tmp/tfn-out.json

# 13. eval_combined_armory_only_critical_fails_status
assert_eval_status eval_combined_armory_only_critical_fails_status fail 3 0 0 67

# 14. release_gate_blocks_combined_armory_critical
assert_gate_fails release_gate_blocks_combined_armory_critical \
  REPORT_STATUS=fail CRITICAL=3 HIGH=14 REPORT_JOB_RESULT=success CVE_JOB_RESULT=success

# 15. release_gate_passes_clean_combined_counts
assert_gate_passes release_gate_passes_clean_combined_counts \
  REPORT_STATUS=pass CRITICAL=0 HIGH=0 REPORT_JOB_RESULT=success CVE_JOB_RESULT=success

rm -f /tmp/tfn-garbage-cve.json /tmp/tfn-grype-stub.json /tmp/tfn-empty-sbom.json \
  /tmp/tfn-out.json /tmp/tfn-no-matches-key.json

echo "test_fail_closed_security: ${PASS} passed, ${FAIL} failed"
[[ "$FAIL" -eq 0 ]]