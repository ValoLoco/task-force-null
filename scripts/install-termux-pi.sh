#!/usr/bin/env sh
# Pi Coding Agent -- Termux One-Line Install
# Usage: curl -fsSL https://raw.githubusercontent.com/ValoLoco/task-force-null/main/scripts/install-termux-pi.sh | sh

set -eu

PI_PACKAGE="@earendil-works/pi-coding-agent"
PI_CMD="pi"

log() {
  printf '\033[1m  %s\033[0m\n' "$*"
}

step() {
  printf '\033[2m  %s\033[0m\n' "$*"
}

err() {
  printf '\033[31m  ERROR: %s\033[0m\n' "$*" >&2
}

# Check if running in Termux
case "${PREFIX:-}" in
  *com.termux*)
    # Running in Termux - no additional check needed
    ;;
  *)
    if [ -z "${TERMUX_VERSION:-}" ]; then
      err "This installer is for Termux only. For desktop, use: curl -fsSL https://pi.dev/install.sh | sh"
      exit 1
    fi
    ;;
esac

log "Pi Coding Agent -- Termux Installer"

# 1. Update packages
step "Updating Termux packages..."
pkg update -y && pkg upgrade -y

# 2. Install Node.js and Git
step "Installing Node.js and Git..."
pkg install -y nodejs git

# 3. Install Pi
step "Installing Pi Coding Agent..."
npm install -g --ignore-scripts "$PI_PACKAGE"

# 4. Install pi-agents (durable sub-agents)
step "Installing pi-agents..."
pi install npm:pi-agents

# 5. Verify
step "Verifying installation..."
pi --version

log "Done! Start Pi in your working folder:"
printf '\033[2m  cd /path/to/project && pi\033[0m\n'