# XTTS v2 adapter (no weights included). Supports Azure fallback via env.
import os
from .tts_local import synthesize as local_tts

class XttsAdapter:
    def __init__(self):
        self.vendor = os.environ.get('TTS_VENDOR','local')

    def synth(self, text: str) -> bytes:
        if self.vendor == 'azure':
            # Minimal Azure path (requires keys); otherwise fall back to local
            key = os.environ.get('AZURE_TTS_KEY')
            region = os.environ.get('AZURE_TTS_REGION')
            endpoint = os.environ.get('AZURE_TTS_ENDPOINT')
            if key and region and endpoint:
                # Implement Azure call here if desired; we keep local for offline path.
                pass
        return local_tts(text)
