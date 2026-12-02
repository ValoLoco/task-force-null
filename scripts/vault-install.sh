#!/usr/bin/env bash
# Field Manual Vault — Install Script
# Downloads FieldManualVault_MD_2026-11.zip from T-REX Arms if missing,
# then extracts into md/. Idempotent: safe to re-run.
#
# Usage:
#   ./scripts/vault-install.sh [missions/field-manual-vault/]
#
# Environment:
#   VAULT_DIR   Override mission folder path (default: ./missions/field-manual-vault/)
#   TFN_VAULT_URL   Override download URL (default: https://files.trex-arms.com/vault/2026-11/FieldManualVault_MD_2026-11.zip)

set -euo pipefail

VAULT_DIR="${VAULT_DIR:-./missions/field-manual-vault}"
ZIP_FILE="$VAULT_DIR/FieldManualVault_MD_2026-11.zip"
MD_DIR="$VAULT_DIR/md"
INDEX_FILE="$VAULT_DIR/index.csv"
SHA256SUMS="$VAULT_DIR/SHA256SUMS"
VAULT_URL="${TFN_VAULT_URL:-https://files.trex-arms.com/vault/2026-11/FieldManualVault_MD_2026-11.zip}"

echo "[vault-install] Field Manual Vault install"

# Download zip if missing
if [[ ! -f "$ZIP_FILE" ]]; then
  echo "  ZIP not found — downloading from $VAULT_URL ..."
  mkdir -p "$VAULT_DIR"
  if command -v curl >/dev/null 2>&1; then
    curl -L --fail --retry 3 --retry-delay 5 -o "$ZIP_FILE.part" "$VAULT_URL"
    mv "$ZIP_FILE.part" "$ZIP_FILE"
  elif command -v wget >/dev/null 2>&1; then
    wget -O "$ZIP_FILE.part" "$VAULT_URL"
    mv "$ZIP_FILE.part" "$ZIP_FILE"
  else
    echo "  ERROR: neither curl nor wget available"
    echo "  Download manually: $VAULT_URL"
    echo "  Place zip at: $ZIP_FILE"
    exit 1
  fi
  echo "  Download complete ($(du -h "$ZIP_FILE" | cut -f1))"
else
  echo "  ZIP already present ($(du -h "$ZIP_FILE" | cut -f1))"
fi

# Extract if md/ not populated
if [[ -d "$MD_DIR" ]] && [[ "$(find "$MD_DIR" -name '*.md' 2>/dev/null | wc -l)" -gt 0 ]]; then
  echo "  md/ already populated ($(find "$MD_DIR" -name '*.md' | wc -l) files) — skipping extraction"
else
  echo "  Extracting $ZIP_FILE → $MD_DIR ..."
  mkdir -p "$MD_DIR"
  unzip -o -q "$ZIP_FILE" -d "$MD_DIR"
  echo "  Extraction complete"
fi

# Verify index.csv exists
if [[ ! -f "$INDEX_FILE" ]]; then
  echo "  ERROR: index.csv not found after extraction"
  exit 1
fi

# Verify checksums if available
if [[ -f "$SHA256SUMS" ]]; then
  echo "  Verifying checksums..."
  if sha256sum -c "$SHA256SUMS" --ignore-missing >/dev/null 2>&1; then
    echo "  Checksums OK"
  else
    echo "  WARNING: Some checksums did not match (expected for partial downloads)"
  fi
fi

echo "  MD files: $(find "$MD_DIR" -name '*.md' | wc -l)"
echo "  Index: $INDEX_FILE"
echo "  Done."
