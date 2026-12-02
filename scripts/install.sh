#!/usr/bin/env bash
# Task Force Null -- Universal One-Line Install
# Usage: curl -fsSL https://raw.githubusercontent.com/ValoLoco/task-force-null/main/scripts/install.sh | bash
# Or:    curl -fsSL https://raw.githubusercontent.com/ValoLoco/task-force-null/main/scripts/install.sh | bash -s -- --harness pi --mission-slug my-project

set -euo pipefail

REPO="ValoLoco/task-force-null"
BRANCH="main"
RAW_BASE="https://raw.githubusercontent.com/${REPO}/${BRANCH}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Parse args
MISSION_SLUG="setup-mission"
CHOSEN_HARNESS=""
INSTALL_HARNESS=""
DRY_RUN=0
NON_INTERACTIVE=0
SKIP_LLM=0
INSTALL_LLM=0
SKIP_KEYS=0
SKIP_DEPLOY=0

usage() {
  cat <<EOF
Usage: $0 [options]
  --mission-slug SLUG    Mission folder name (default: setup-mission)
  --harness NAME         hermes|pi|claude|grok-bot|cursor|generic
  --install-harness NAME Install hermes or pi if missing (non-interactive)
  --dry-run              Print actions without executing
  --non-interactive      Use env/flags only (no prompts)
  --skip-llm             Skip local LLM install
  --install-llm          Accept Inkling 2 Mini download (required with --non-interactive)
  --skip-keys            Skip API key prompts
  --skip-deploy          Skip sync/detect/deploy bootstrap
  -h, --help             Show this help
EOF
  exit 1
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --mission-slug) MISSION_SLUG="$2"; shift 2 ;;
    --harness) CHOSEN_HARNESS="$2"; shift 2 ;;
    --install-harness) INSTALL_HARNESS="$2"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    --non-interactive) NON_INTERACTIVE=1; shift ;;
    --skip-llm) SKIP_LLM=1; shift ;;
    --install-llm) INSTALL_LLM=1; shift ;;
    --skip-keys) SKIP_KEYS=1; shift ;;
    --skip-deploy) SKIP_DEPLOY=1; shift ;;
    -h|--help) usage ;;
    *) echo "unknown arg: $1" >&2; usage ;;
  esac
done

log() { printf '[tfn-install] %s\n' "$*" >&2; }

run_cmd() {
  if [[ "$DRY_RUN" -eq 1 ]]; then
    log "[dry-run] would run: $*"
  else
    log "run: $*"
    "$@"
  fi
}

run_in_repo() {
  if [[ "$DRY_RUN" -eq 1 ]]; then
    log "[dry-run] would run in ${REPO_ROOT}: $*"
  else
    log "run in ${REPO_ROOT}: $*"
    (cd "$REPO_ROOT" && "$@")
  fi
}

# 1. Clone repo
REPO_ROOT="$(mktemp -d -t tfn-XXXXXX)"
log "Cloning $REPO into $REPO_ROOT..."
run_cmd git clone --depth 1 --branch "$BRANCH" "https://github.com/$REPO.git" "$REPO_ROOT"

# 2. Run setup.sh with all flags passed through
SETUP_ARGS=()
[[ "$DRY_RUN" -eq 1 ]] && SETUP_ARGS+=(--dry-run)
[[ "$NON_INTERACTIVE" -eq 1 ]] && SETUP_ARGS+=(--non-interactive)
[[ "$SKIP_LLM" -eq 1 ]] && SETUP_ARGS+=(--skip-llm)
[[ "$INSTALL_LLM" -eq 1 ]] && SETUP_ARGS+=(--install-llm)
[[ "$SKIP_KEYS" -eq 1 ]] && SETUP_ARGS+=(--skip-keys)
[[ "$SKIP_DEPLOY" -eq 1 ]] && SETUP_ARGS+=(--skip-deploy)
[[ -n "$CHOSEN_HARNESS" ]] && SETUP_ARGS+=(--harness "$CHOSEN_HARNESS")
[[ -n "$INSTALL_HARNESS" ]] && SETUP_ARGS+=(--install-harness "$INSTALL_HARNESS")
[[ -n "$MISSION_SLUG" ]] && SETUP_ARGS+=(--mission-slug "$MISSION_SLUG")

log "Running setup.sh with: ${SETUP_ARGS[*]}"
run_in_repo bash ./scripts/setup.sh "${SETUP_ARGS[@]}"

log "Done. Repo at: $REPO_ROOT"
log "Next: cd \"$REPO_ROOT\" && ./scripts/toc.sh"