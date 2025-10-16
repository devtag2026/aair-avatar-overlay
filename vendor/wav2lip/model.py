class Wav2LipModel:
    def __init__(self, weights_path: str):
        self.weights_path = weights_path
    def infer(self, audio_path: str, video_path: str, out_path: str):
        raise NotImplementedError("Replace vendor/wav2lip with upstream Wav2Lip code at deploy time.")
