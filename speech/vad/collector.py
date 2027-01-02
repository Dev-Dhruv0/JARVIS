from speech.vad.segment import SpeechSegment


class SpeechAudioCollector:
    """Collect audio frames belonging to a speech segment."""

    def __init__(self):
        self._frames: list[bytes] = []

    def start(self) -> None:
        """Start collecting a new speech segment."""
        self._frames.clear()

    def add(self, audio: bytes) -> None:
        """Add an audio frame to the current segment."""
        self._frames.append(audio)

    def finish(self, sample_rate: int) -> SpeechSegment:
        """Finish the current segment and return its audio."""
        audio = b"".join(self._frames)
        self._frames.clear()

        return SpeechSegment(
            audio=audio,
            sample_rate=sample_rate,
        )