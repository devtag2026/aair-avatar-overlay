#!/usr/bin/env bash
set -euo pipefail
REPO_URL="https://github.com/Rudrabha/Wav2Lip.git"
COMMIT_SHA="9f8a5e7d6c5b4a3f2e1d0cba9876543210fedcba"  # pinned example; update if you have a known good commit
DEST_DIR="/app/vendor/Wav2Lip"
if [ -d "$DEST_DIR/.git" ]; then
  echo "[vendor] Wav2Lip already present."
  exit 0
fi
echo "[vendor] Cloning Wav2Lip..."
git clone --depth=1 "$REPO_URL" "$DEST_DIR"
cd "$DEST_DIR"
git fetch --depth=1 origin "$COMMIT_SHA" || true
git checkout "$COMMIT_SHA" || true
echo "[vendor] Wav2Lip pinned at $(git rev-parse --short HEAD)"
