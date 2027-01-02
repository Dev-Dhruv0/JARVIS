import time
from dataclasses import dataclass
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
        self._speech_started_at: float | None = None
        self._last_silence_duration = 0.0
        self._last_speech_duration = 0.0

    @property
    def state(self) -> SpeechState:
        return self._state

    @property
    def silence_duration(self) -> float:
        """Return the current continuous silence duration."""

        if self._silence_started_at is None:
            return 0.0

        return time.monotonic() - self._silence_started_at

    @property
    def speech_duration(self) -> float:
        """Return the current speech segment duration."""

        if self._speech_started_at is None:
            return 0.0

        return time.monotonic() - self._speech_started_at

    @property
    def last_speech_duration(self) -> float:
        """Return the speech duration of the last completed segment."""

        return self._last_speech_duration

    @property
    def last_silence_duration(self) -> float:
        """Return the silence duration that ended the last segment."""

        return self._last_silence_duration

    def update(self, probability: float) -> bool:
        """
        Update the detector with a speech probability.

        Returns True when a speech segment has ended.
        """

        now = time.monotonic()

        if self._state is SpeechState.WAITING:
            if probability >= self._start_threshold:
                self._state = SpeechState.SPEAKING
                self._speech_started_at = now

            return False

        if probability < self._end_threshold:
            if self._silence_started_at is None:
                self._silence_started_at = now

            if now - self._silence_started_at >= self._end_silence_duration:
                if self._speech_started_at is not None:
                    self._last_speech_duration = (
                        now - self._speech_started_at
                    )
                    
                self._last_silence_duration = now - self._silence_started_at
                self._state = SpeechState.WAITING
                self._silence_started_at = None
                self._speech_started_at = None
                return True
        else:
            self._silence_started_at = None

        return False
