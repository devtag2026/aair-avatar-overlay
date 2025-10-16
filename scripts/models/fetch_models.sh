#!/usr/bin/env bash
set -euo pipefail
# Fetch model weights into worker/weights. No weights are shipped with this repo.
# Provide URLs via environment variables or place files manually:
#   export WEIGHTS_WAV2LIP_URL="https://.../Wav2Lip.pth"
#   export WEIGHTS_XTTS_URL="https://.../model_files.zip"
#
# Usage:
#   bash scripts/fetch_models.sh
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
mkdir -p "$root/worker/weights/wav2lip" "$root/worker/weights/xtts"
cd "$root/worker/weights/wav2lip"
if [[ -n "${WEIGHTS_WAV2LIP_URL:-}" ]]; then
  curl -L "$WEIGHTS_WAV2LIP_URL" -o Wav2Lip.pth
  echo "[ok] Wav2Lip.pth downloaded."
else
  echo "[info] WEIGHTS_WAV2LIP_URL not set; place Wav2Lip.pth here manually."
fi
cd "$root/worker/weights/xtts"
if [[ -n "${WEIGHTS_XTTS_URL:-}" ]]; then
  curl -L "$WEIGHTS_XTTS_URL" -o xtts_weights.bin
  echo "[ok] XTTS weights downloaded (rename/split as needed per vendor)."
else
  echo "[info] WEIGHTS_XTTS_URL not set; place XTTS files here manually."
fi
echo "[done] Weights fetch step finished."
