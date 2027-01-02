from abc import ABC, abstractmethod

class VoiceActivityDetector(ABC):
    """Interface for estimating speech probability from audio frames."""

    @abstractmethod
    def get_speech_probability(self, audio: bytes, sample_rate: int) -> float:
        """Return the probability that the supplied audio contains speech."""
        raise NotImplementedError