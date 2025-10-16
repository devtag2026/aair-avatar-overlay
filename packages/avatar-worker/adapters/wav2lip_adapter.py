# Wav2Lip adapter (activation-ready). No weights included.
# Expects weights at worker/weights/wav2lip/Wav2Lip.pth
import os
import torch

class Wav2LipAdapter:
    def __init__(self, weights_dir='weights/wav2lip', device=None):
        self.device = device or ('cuda' if torch.cuda.is_available() else 'cpu')
        self.weights_path = os.path.join(weights_dir, 'Wav2Lip.pth')
        if not os.path.exists(self.weights_path):
            raise FileNotFoundError(f"Wav2Lip weights not found: {self.weights_path}")
        # Lazy import to avoid licensing/code bundling issues; assumes code present via pip or vendored.
        # You can vendor the canonical Wav2Lip model code as a git submodule or pip package.
        from importlib import import_module
        self.model = import_module('wav2lip_wrapper').load_model(self.weights_path, self.device)

    def infer(self, image_bytes: bytes, audio_wav_bytes: bytes, out_path: str, fps=25):
        # Call into your wrapper that provides: infer(image_bytes, audio_wav_bytes, out_path, fps, device)
        from importlib import import_module
        wrapper = import_module('wav2lip_wrapper')
        wrapper.infer(image_bytes, audio_wav_bytes, out_path, fps, self.device)
        return out_path

def ensure_wav2lip_ready():
    # Minimal import check; real model load occurs in inference path
    try:
        import importlib, os, sys
        # prefer vendored path
        vendor_path = os.environ.get("WAV2LIP_IMPORT_PATH", "/app/vendor/Wav2Lip")
        if os.path.isdir(vendor_path) and vendor_path not in sys.path:
            sys.path.insert(0, vendor_path)
        importlib.import_module('Wav2Lip')
        return True
    except Exception as e:
        raise RuntimeError(f"Wav2Lip import failed: {e}")
