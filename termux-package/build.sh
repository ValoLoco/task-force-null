#!/bin/bash
# Termux build script for tfn - Task Force Null CLI
set -euo pipefail

PREFIX="/tmp/tfn-termux-test"

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

VERSION="$(cat "${REPO_ROOT}/VERSION")"

echo "Building tfn ${VERSION} for Termux..."

# Create installation directories
mkdir -p "${PREFIX}/bin"
mkdir -p "${PREFIX}/lib/tfn"
mkdir -p "${PREFIX}/share/tfn"
mkdir -p "${PREFIX}/etc/tfn"

# Copy the tfn Python script
cp "${REPO_ROOT}/scripts/tfn.py" "${PREFIX}/bin/tfn"
chmod +x "${PREFIX}/bin/tfn"

# Copy embedded data
cp -r "${REPO_ROOT}/profiles" "${PREFIX}/share/tfn/"
cp -r "${REPO_ROOT}/missions" "${PREFIX}/share/tfn/"
cp -r "${REPO_ROOT}/brain" "${PREFIX}/share/tfn/"
cp "${REPO_ROOT}/VERSION" "${PREFIX}/share/tfn/"
cp "${REPO_ROOT}/AGENTS.md" "${PREFIX}/share/tfn/"

# Create tfn.yaml defaults for Termux (no systemd, tmux persistence)
mkdir -p "${PREFIX}/etc/tfn"
cat > "${PREFIX}/etc/tfn/tfn.yaml" << 'TFCONF'
# tfn Task Force Null - Termux defaults
# Designed for Android - no systemd, tmux persistence enabled

# Cloud mode (GitHub OAuth)
cloud:
  enabled: false
  auto_login: false

# Autonomous loop settings
autonomous_mode: false
battery_threshold: 20  # Pause below this %

# Termux-specific paths
termux:
  home: /data/data/com.termux/files/home
  config: /data/data/com.termux/files/usr/etc/tfn

# Mission settings
mission:
  active_slug: null
  auto_deploy: false
TFCONF

# Create wrapper script that sets Termux-aware paths
python3 /home/chato/chato-desk/second-brain/task-force-null/termux-package/gen_wrapper.py "${PREFIX}"

# Post-install message
echo "tfn ${VERSION} installed successfully for Termux!"
echo "Run: tfn version"
echo "Run: tfn doctor"

exit 0