from dataclasses import dataclass
import time
from enum import Enum


class SpeechState(Enum):
    WAITING = "waiting"
    SPEAKING = "speaking"

@dataclass
class SpeechSegment:
    """A complete captured speech segment."""

    audio: bytes
    sample_rate: int


class SpeechSegmentDetector:
    """Track speech start and end using VAD probabilities."""

    def __init__(
            self,
            start_threshold: float = 0.5,
            end_threshold: float = 0.3,
            end_silence_duration: float = 1.0,
    ):
        self._start_threshold = start_threshold
        self._end_threshold = end_threshold
        self._end_silence_duration = end_silence_duration

        self._state = SpeechState.WAITING
        self._silence_started_at: float | None = None

    @property
    def state(self) -> SpeechState:
        return self._state

    def update(self, probability: float) -> bool:
        """
        Update the detector with a speech probability.
        Returns True when a speech segment has ended.
        """

        now = time.monotonic()

        if self._state is SpeechState.WAITING:
            if probability >= self._start_threshold:
                self._state = SpeechState.SPEAKING

            return False
        
        if probability < self._end_threshold:
            if self._silence_started_at is None:
                self._silence_started_at = now


            if now - self._silence_started_at >= self._end_silence_duration:
                self._state = SpeechState.WAITING
                self._silence_started_at = None
                return True
            
        else:
            self._silence_started_at = None
        
        return False