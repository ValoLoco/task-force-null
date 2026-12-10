#!/usr/bin/env bash
# Fail-closed regression tests for CVE parsing and release gate.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
cd "$REPO_ROOT"

PASS=0
FAIL=0

assert_exit() {
  local want="$1"
  shift
  set +e
  "$@"
  local got=$?
  set -e
  if [[ "$got" -eq "$want" ]]; then
  echo "OK   $* (exit $got)"
    PASS=$((PASS + 1))
  else
    echo "FAIL $* (expected exit $want, got $got)" >&2
    FAIL=$((FAIL + 1))
  fi
}

assert_gate_fails() {
  local label="$1"
  shift
  set +e
  env "$@" bash "${SCRIPT_DIR}/release_gate_check.sh" >/dev/null 2>&1
  local got=$?
  set -e
  if [[ "$got" -ne 0 ]]; then
    echo "OK   release_gate $label (exit $got)"
    PASS=$((PASS + 1))
  else
    echo "FAIL release_gate $label (expected non-zero)" >&2
    FAIL=$((FAIL + 1))
  fi
}

echo "test_fail_closed_security: repo=${REPO_ROOT}"

# 1. garbage JSON
printf '%s' 'not-json' > /tmp/tfn-garbage-cve.json
assert_exit 1 python3 scripts/ci/parse_cve_report_counts.py /tmp/tfn-garbage-cve.json

# 2. missing JSON file
assert_exit 1 python3 scripts/ci/parse_cve_report_counts.py /tmp/tfn-does-not-exist-cve.json

# 3. empty status
assert_gate_fails "empty status" REPORT_STATUS="" CRITICAL=0 HIGH=0 REPORT_JOB_RESULT=success CVE_JOB_RESULT=success

# 4. CVE job did not run / outputs absent (invalid counts)
assert_gate_fails "absent counts" REPORT_STATUS=pass CRITICAL="" HIGH="" REPORT_JOB_RESULT=success CVE_JOB_RESULT=success

# 5. CVE job failed
assert_gate_fails "cve job failed" REPORT_STATUS=pass CRITICAL=0 HIGH=0 REPORT_JOB_RESULT=success CVE_JOB_RESULT=failure

# 6. report job skipped
assert_gate_fails "report skipped" REPORT_STATUS=pass CRITICAL=0 HIGH=0 REPORT_JOB_RESULT=skipped CVE_JOB_RESULT=success

# 7. emit step rejects garbage
assert_exit 1 bash scripts/ci/emit_cve_job_outputs.sh /tmp/tfn-garbage-cve.json

# 8. grype stub: exit 2 with garbage JSON still fails at emit (simulates parser crash path)
assert_exit 1 env GITHUB_OUTPUT=/tmp/tfn-gh-out.txt bash -c '
  printf "{" > /tmp/tfn-grype-stub.json
  bash scripts/ci/emit_cve_job_outputs.sh /tmp/tfn-grype-stub.json
'

# 9. grype non-2 failures propagate (exit 1)
printf '{}' > /tmp/tfn-empty-sbom.json
assert_exit 1 bash scripts/ci/run_grype_sbom_scan.sh "false" /tmp/tfn-empty-sbom.json /tmp/tfn-out.json

rm -f /tmp/tfn-garbage-cve.json /tmp/tfn-grype-stub.json /tmp/tfn-empty-sbom.json /tmp/tfn-out.json

echo "test_fail_closed_security: ${PASS} passed, ${FAIL} failed"
[[ "$FAIL" -eq 0 ]]