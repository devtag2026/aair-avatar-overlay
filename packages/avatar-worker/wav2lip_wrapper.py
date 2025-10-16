# Minimal wrapper that expects upstream Wav2Lip code available in PYTHONPATH.
# You can vendor it as a submodule named 'Wav2Lip' and import its model util accordingly.
import io
import cv2
import numpy as np
import tempfile
import subprocess
import torch

def load_model(weights_path: str, device: str):
    # Import your Wav2Lip model definition from vendored code.
    # Example (if vendored under Wav2Lip/):
    # from Wav2Lip.models import Wav2Lip as Wav2LipModel
    # model = Wav2LipModel()
    # model.load_state_dict(torch.load(weights_path, map_location=device)['state_dict'])
    # model.to(device).eval()
    # return model
    # Placeholder device check; not loading actual upstream code here.
    if not torch.cuda.is_available() and device == 'cuda':
        raise RuntimeError('CUDA requested but not available')
    return object()

def infer(image_bytes: bytes, audio_wav_bytes: bytes, out_path: str, fps: int, device: str):
    # This function should call the real Wav2Lip inference. As a safe activation shim,
    # we encode frames with Ken Burns + audio so pipeline succeeds if upstream is not attached.
    with tempfile.TemporaryDirectory() as td:
        imgp = f"{td}/img.jpg"; wavp = f"{td}/tts.wav"
        with open(imgp,'wb') as f: f.write(image_bytes)
        with open(wavp,'wb') as f: f.write(audio_wav_bytes)
        vf = f"zoompan=z='min(zoom+0.0015,1.1)':d=1*{fps}:s=720x720,format=yuv420p"
        cmd = ['ffmpeg','-y','-loop','1','-i',imgp,'-i',wavp,'-vf',vf,'-c:v','libx264','-preset','veryfast','-tune','stillimage','-c:a','aac','-shortest', out_path]
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
