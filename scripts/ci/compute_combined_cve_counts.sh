#!/usr/bin/env bash
# Sum template-owned and armory/ecc CVE counts for release gating and status.
set -euo pipefail

if [[ $# -ne 8 ]]; then
  echo "usage: compute_combined_cve_counts.sh <tpl_c> <tpl_h> <tpl_m> <tpl_t> <arm_c> <arm_h> <arm_m> <arm_t>" >&2
  exit 2
fi

is_uint() {
  [[ -n "$1" ]] && [[ "$1" =~ ^[0-9]+$ ]]
}

for val in "$@"; do
  if ! is_uint "$val"; then
    echo "status=error"
    exit 0
  fi
done

tpl_c=$1 tpl_h=$2 tpl_m=$3 tpl_t=$4
arm_c=$5 arm_h=$6 arm_m=$7 arm_t=$8

combined_c=$((tpl_c + arm_c))
combined_h=$((tpl_h + arm_h))
combined_m=$((tpl_m + arm_m))
combined_t=$((tpl_t + arm_t))

status=$(bash "$(dirname "$0")/eval_security_scan_status.sh" "$combined_c" "$combined_h" "$combined_m" "$combined_t")

printf 'template_critical=%s\ntemplate_high=%s\ntemplate_medium=%s\ntemplate_total=%s\n' "$tpl_c" "$tpl_h" "$tpl_m" "$tpl_t"
printf 'armory_critical=%s\narmory_high=%s\narmory_medium=%s\narmory_total=%s\n' "$arm_c" "$arm_h" "$arm_m" "$arm_t"
printf 'combined_critical=%s\ncombined_high=%s\ncombined_medium=%s\ncombined_total=%s\nstatus=%s\n' \
  "$combined_c" "$combined_h" "$combined_m" "$combined_t" "$status"