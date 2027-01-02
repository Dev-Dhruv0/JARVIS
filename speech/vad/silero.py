import torch
from silero_vad import load_silero_vad

from speech.vad.base import VoiceActivityDetector


class SileroVAD(VoiceActivityDetector):
    """Silero VAD implementation using the ONNX backend."""

    def __init__(self):
        self._model = load_silero_vad(onnx=True)

    def get_speech_probability(self, audio: bytes, sample_rate: int) -> float:
        audio_tensor = torch.frombuffer(
            bytearray(audio),
            dtype=torch.int16,
        ).float()

        audio_tensor /= 32768.0

        probability = self._model(
            audio_tensor,
            sample_rate,
        ).item()

        return probability