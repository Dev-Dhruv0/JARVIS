import pyaudio


class MicrophoneAudioCapture:
    """Capture mono PCM audio frames from the system microphone."""

    def __init__(
        self,
        sample_rate: int = 16000,
        chunk_size: int = 512,
        device_index: int | None = None,
    ):
        self._sample_rate = sample_rate
        self._chunk_size = chunk_size
        self._device_index = device_index

        self._audio = pyaudio.PyAudio()
        self._stream = None

    @property
    def sample_rate(self) -> int:
        """Return the configured sample rate."""
        return self._sample_rate

    @property
    def sample_width(self) -> int:
        """Return the PCM sample width in bytes."""
        return self._audio.get_sample_size(pyaudio.paInt16)

    def start(self) -> None:
        """Open the microphone input stream."""
        if self._stream is not None:
            return

        self._stream = self._audio.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=self._sample_rate,
            input=True,
            input_device_index=self._device_index,
            frames_per_buffer=self._chunk_size,
        )

    def read(self) -> bytes:
        """Read one PCM audio frame from the microphone."""
        if self._stream is None:
            raise RuntimeError("Microphone capture has not been started.")

        return self._stream.read(
            self._chunk_size,
            exception_on_overflow=False,
        )

    def stop(self) -> None:
        """Close the microphone input stream."""
        if self._stream is None:
            return

        self._stream.stop_stream()
        self._stream.close()
        self._stream = None

    def close(self) -> None:
        """Release the underlying PyAudio resources."""
        self.stop()
        self._audio.terminate()
