#!/usr/bin/env bash
# Single entry point for repo health checks (CI and local).
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO_ROOT"

FAILURES=0

pass() {
  echo "PASS: $*"
}

fail() {
  echo "FAIL: $*" >&2
  FAILURES=$((FAILURES + 1))
}

run_check() {
  local name="${1:?}"
  local cmd="${2:?}"
  shift 2
  if "$cmd" "$@"; then
    pass "$name"
  else
    fail "$name"
  fi
}

check_shell_scripts() {
  local s ok=0
  shopt -s nullglob
  for s in "${REPO_ROOT}"/scripts/*.sh; do
    if [[ ! -x "$s" ]]; then
      echo "not executable: $s" >&2
      ok=1
    fi
    if ! bash -n "$s"; then
      echo "bash -n failed: $s" >&2
      ok=1
    fi
  done
  [[ "$ok" -eq 0 ]]
}

check_router() {
  python3 -m py_compile "${REPO_ROOT}/scripts/router.py" &&
    python3 "${REPO_ROOT}/scripts/router.py" --test
}

check_toc_python() {
  local f ok=0
  for f in toc_lib.py toc_config.py toc_mission.py toc_state.py toc_render.py toc_actions.py toc-web.py; do
    python3 -m py_compile "${REPO_ROOT}/scripts/${f}" || ok=1
  done
  [[ "$ok" -eq 0 ]]
}

check_sync_armory() {
  local pinned="${REPO_ROOT}/armory/ecc/PINNED_SHA"
  if [[ ! -f "$pinned" ]] || [[ ! -s "$pinned" ]]; then
    echo "missing or empty armory/ecc/PINNED_SHA" >&2
    return 1
  fi
  if [[ "${VERIFY_SKIP_ONLINE_SYNC:-1}" == "1" ]]; then
    SKIP_SYNC_ARMORY=1 "${REPO_ROOT}/scripts/sync-armory.sh" --allow-offline
  else
    "${REPO_ROOT}/scripts/sync-armory.sh" --allow-offline
  fi
}

check_profiles() {
  local f base count limit=25 ok=0
  local names=(command lead recon builder medic-qa comms)
  for base in "${names[@]}"; do
    f="${REPO_ROOT}/profiles/${base}.md"
    if [[ ! -f "$f" ]]; then
      echo "missing profile: $f" >&2
      ok=1
      continue
    fi
    count="$(wc -l <"$f" | tr -d '[:space:]')"
    echo "  profiles/${base}.md: ${count} lines"
    if [[ "$count" -gt "$limit" ]]; then
      echo "profile over ${limit} lines: $f ($count)" >&2
      ok=1
    fi
  done
  [[ "$ok" -eq 0 ]]
}

check_license_readme() {
  [[ -f "${REPO_ROOT}/LICENSE" ]] || return 1
  grep -q 'MIT' "${REPO_ROOT}/LICENSE" || return 1
  grep -qi 'buenatura' "${REPO_ROOT}/README.md" || return 1
  grep -qi 'task force null' "${REPO_ROOT}/README.md" || return 1
}

check_pace_artifacts() {
  local tpl="${REPO_ROOT}/missions/_template/mission.md"
  local pb="${REPO_ROOT}/brain/playbooks/pace.md"
  [[ -f "$pb" ]] || { echo "missing brain/playbooks/pace.md" >&2; return 1; }
  [[ -f "$tpl" ]] || { echo "missing missions/_template/mission.md" >&2; return 1; }
  grep -q '## PACE plan' "$tpl" || {
    echo "missions/_template/mission.md missing ## PACE plan section" >&2
    return 1
  }
  grep -q '| Dependency |' "$tpl" || {
    echo "missions/_template/mission.md missing PACE table header" >&2
    return 1
  }
  grep -q 'PACE is a military' "$pb" || {
    echo "brain/playbooks/pace.md missing intro anchor" >&2
    return 1
  }
  return 0
}

check_setup_artifacts() {
  local ok=0 ps1 shell_cmd f
  local ps_files=(setup.ps1 inkling_detect.ps1)
  [[ -f "${REPO_ROOT}/scripts/setup.ps1" ]] || { echo "missing setup.ps1" >&2; ok=1; }
  [[ -f "${REPO_ROOT}/scripts/inkling_detect.ps1" ]] || { echo "missing inkling_detect.ps1" >&2; ok=1; }
  [[ -f "${REPO_ROOT}/scripts/setup.bat" ]] || { echo "missing setup.bat" >&2; ok=1; }
  shell_cmd=""
  if command -v pwsh >/dev/null 2>&1; then
    shell_cmd="pwsh"
  elif command -v powershell >/dev/null 2>&1; then
    shell_cmd="powershell"
  fi
  if [[ -n "$shell_cmd" ]]; then
    for f in "${ps_files[@]}"; do
      ps1="${REPO_ROOT}/scripts/${f}"
      [[ -f "$ps1" ]] || continue
      if ! "$shell_cmd" -NoProfile -Command "
        \$e = \$null; \$t = \$null
        [void][System.Management.Automation.Language.Parser]::ParseFile('$ps1', [ref]\$t, [ref]\$e)
        if (\$e.Count -gt 0) { \$e | ForEach-Object { Write-Error \$_.ToString() }; exit 1 }
      "; then
        echo "PowerShell parse failed: $ps1" >&2
        ok=1
      fi
    done
  else
    grep -q 'param' "${REPO_ROOT}/scripts/setup.ps1" \
      && grep -q 'function Write-SetupLog' "${REPO_ROOT}/scripts/setup.ps1" || ok=1
    grep -q 'function Select-InklingQuant' "${REPO_ROOT}/scripts/inkling_detect.ps1" || ok=1
  fi
  [[ "$ok" -eq 0 ]]
}

check_setup_dry_run() {
  local out
  out="$("${REPO_ROOT}/scripts/setup.sh" \
    --dry-run --non-interactive --skip-llm --skip-keys --skip-deploy --harness generic 2>&1)" || true
  echo "$out" | grep -q '\[dry-run\]'
}

check_workflows_yaml() {
  if ! python3 -c "import yaml" 2>/dev/null; then
    python3 -m pip install --quiet pyyaml
  fi
  python3 "${REPO_ROOT}/scripts/ci/check_workflows_yaml.py"
}

check_operator_avatars() {
  local slug f ok=0 require=0
  if [[ "${TFN_REQUIRE_AVATARS:-0}" == "1" ]]; then
    require=1
  fi
  local slugs=(command lead recon builder medic-qa comms)
  for slug in "${slugs[@]}"; do
    f="${REPO_ROOT}/assets/operators/${slug}.png"
    if [[ ! -f "$f" ]]; then
      echo "WARNING: missing operator avatar: assets/operators/${slug}.png"
      if [[ "$require" -eq 1 ]]; then
        ok=1
      fi
    fi
  done
  [[ "$ok" -eq 0 ]]
}

check_no_em_dashes() {
  local hits emdash
  emdash="$(printf '\\342\\200\\224')"
  hits="$(
    find "$REPO_ROOT" \
      -path "${REPO_ROOT}/.git" -prune -o \
      -path "${REPO_ROOT}/armory" -prune -o \
      -path "${REPO_ROOT}/build" -prune -o \
      -path "${REPO_ROOT}/dist" -prune -o \
      -path "${REPO_ROOT}/toc-gpui/target" -prune -o \
      -path "${REPO_ROOT}/sandbox" -prune -o \
      -name "*.pyc" -prune -o \
      -name "*.bak*" -prune -o \
      -name "node_modules" -prune -o \
      -name "tfn" -prune -o \
      -type f -print 2>/dev/null |
      while IFS= read -r f; do
        if grep -qF "$emdash" "$f" 2>/dev/null; then
          echo "$f"
        fi
      done
  )"
  if [[ -n "$hits" ]]; then
    echo "em dash (U+2014) in owned files:" >&2
    echo "$hits" >&2
    return 1
  fi
  return 0
}

echo "verify: repo=${REPO_ROOT}"

if [[ "${VERIFY_RUN_GPUI:-0}" == "1" ]] && command -v cargo >/dev/null 2>&1; then
  run_check "test_toc_gpui.sh (VERIFY_RUN_GPUI=1)" "${REPO_ROOT}/scripts/test_toc_gpui.sh"
elif [[ "${VERIFY_RUN_GPUI:-0}" == "1" ]]; then
  echo "NOTE: VERIFY_RUN_GPUI=1 but cargo not found; skipped scripts/test_toc_gpui.sh"
elif command -v cargo >/dev/null 2>&1; then
  echo "NOTE: Native GPUI checks live in scripts/test_toc_gpui.sh and .github/workflows/toc-gpui.yml"
  echo "      (optional). Re-run with VERIFY_RUN_GPUI=1 to include GPUI here."
else
  echo "NOTE: toc-gpui/ is covered by scripts/test_toc_gpui.sh when Rust/Cargo is installed"
  echo "      and by .github/workflows/toc-gpui.yml in CI. verify.sh stays Rust-free by default."
fi

run_check "scripts/*.sh executable and bash -n" check_shell_scripts
run_check "router.py py_compile and --test" check_router
run_check "GitHub workflow YAML parses" check_workflows_yaml
run_check "Grype DB validate-age policy" python3 "${REPO_ROOT}/scripts/ci/check_grype_db_validate_age_policy.py"
run_check "Grype DB validate-age policy unittest" bash -c "cd '${REPO_ROOT}/scripts/ci' && python3 -m unittest -q test_check_grype_db_validate_age_policy.py"
run_check "toc python modules py_compile" check_toc_python
run_check "test_op_log.sh" "${REPO_ROOT}/scripts/test_op_log.sh"
run_check "test_detect_models.sh" "${REPO_ROOT}/scripts/test_detect_models.sh"
run_check "sync-armory offline-safe and PINNED_SHA" check_sync_armory
run_check "parse_cve_report_counts unittest" bash -c "cd '${REPO_ROOT}/scripts/ci' && python3 -m unittest -q test_parse_cve_report_counts.py"
run_check "sbom lockfile package counts unittest" bash -c "cd '${REPO_ROOT}/scripts/ci' && python3 -m unittest -q test_sbom_lockfile_package_counts.py"
run_check "npm lock to syft json unittest" bash -c "cd '${REPO_ROOT}/scripts/ci' && python3 -m unittest -q test_npm_lock_to_syft_json.py"
run_check "fail-closed security checks" "${REPO_ROOT}/scripts/ci/test_fail_closed_security.sh"
run_check "compute combined CVE counts shellcheck" shellcheck -S error "${REPO_ROOT}/scripts/ci/compute_combined_cve_counts.sh"
run_check "test_setup.sh" "${REPO_ROOT}/scripts/test_setup.sh"
run_check "test_toc.sh" "${REPO_ROOT}/scripts/test_toc.sh"
run_check "test_tfn_dispatch.sh" "${REPO_ROOT}/scripts/test_tfn_dispatch.sh"
run_check "test_toc_web.sh" "${REPO_ROOT}/scripts/test_toc_web.sh"
run_check "setup.ps1 setup.bat syntax" check_setup_artifacts
run_check "setup.sh --dry-run smoke" check_setup_dry_run
run_check "profiles (6 files, <=25 lines)" check_profiles
run_check "LICENSE and README branding" check_license_readme
run_check "PACE playbook and mission template" check_pace_artifacts
run_check "test_source_sync.sh" "${REPO_ROOT}/scripts/test_source_sync.sh"
run_check "operator avatars (WARN unless TFN_REQUIRE_AVATARS=1)" check_operator_avatars
run_check "no em dashes in owned files" check_no_em_dashes
run_check "prose rules (citations, profiles, template, toc keys, skills)" "${REPO_ROOT}/scripts/test_prose_rules.sh"

if [[ "$FAILURES" -gt 0 ]]; then
  echo "verify: ${FAILURES} check(s) failed" >&2
  exit 1
fi

echo "verify: all checks passed"
exit 0