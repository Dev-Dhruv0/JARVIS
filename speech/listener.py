import time
from collections import deque

import speech_recognition as sr

from speech.audio.microphone import MicrophoneAudioCapture
from speech.vad.collector import SpeechAudioCollector
from speech.vad.segment import SpeechSegmentDetector
from speech.vad.silero import SileroVAD


class VoiceListener:
    """Handle microphone input, VAD, and speech recognition."""

    def __init__(self):
        self._recognizer = sr.Recognizer()
        self._capture = MicrophoneAudioCapture()
        self._vad = SileroVAD()
        self._detector = SpeechSegmentDetector()
        self._collector = SpeechAudioCollector()

        self._pre_roll = deque(maxlen=6)

        print("[JARVIS] Microphone:")
        print(f"  Sample Rate: {self._capture.sample_rate}")
        print(f"  Sample width: {self._capture.sample_width}")

    def listen(self) -> str:
        """Listen for speech using VAD and return the recognized text."""

        listen_start = time.perf_counter()
        speech_started = False
        speech_deadline = listen_start + 5.0

        self._capture.start()

        try:
            print("[JARVIS] Listening...")

            while True:
                frame = self._capture.read()
                probability = self._vad.get_speech_probability(
                    frame,
                    self._capture.sample_rate,
                )

                ended = self._detector.update(probability)

                if self._detector.state.value == "speaking":
                    if not speech_started:
                        self._collector.start()
                        for buffered_frame in self._pre_roll:
                            self._collector.add(buffered_frame)
                        speech_started = True
                        print("[JARVIS] Speech started.")

                    self._collector.add(frame)
                else:
                    self._pre_roll.append(frame)

                if ended:
                    segment = self._collector.finish(
                        self._capture.sample_rate,
                    )
                    self._pre_roll.clear()

                    print(
                        f"[JARVIS] VAD endpoint: "
                        f"speech={self._detector.last_speech_duration:.2f}s, "
                        f"silence={self._detector.last_silence_duration:.2f}s"
                    )

                    break

                if not speech_started and time.perf_counter() >= speech_deadline:
                    print("[JARVIS] I didn't hear anything.")
                    return ""

            listen_end = time.perf_counter()

            print(
                f"[JARVIS] Speech capture: "
                f"{listen_end - listen_start:.2f}s"
            )

            audio = sr.AudioData(
                segment.audio,
                segment.sample_rate,
                self._capture.sample_width,
            )

        finally:
            self._capture.stop()

        recognition_start = time.perf_counter()

        try:
            text = self._recognizer.recognize_google(audio)

            recognition_end = time.perf_counter()

            print(
                f"[JARVIS] Speech recognition: "
                f"{recognition_end - recognition_start:.2f}s"
            )

            print(f"You: {text}")

            return text

        except sr.UnknownValueError:
            recognition_end = time.perf_counter()

            print(
                f"[JARVIS] Speech recognition: "
                f"{recognition_end - recognition_start:.2f}s"
            )

            print("[JARVIS] I didn't catch that.")
            return ""

        except sr.RequestError:
            recognition_end = time.perf_counter()

            print(
                f"[JARVIS] Speech recognition: "
                f"{recognition_end - recognition_start:.2f}s"
            )

            print("[JARVIS] Speech recognition service is unavailable.")
            return ""

    def close(self) -> None:
        """Release microphone capture resources."""
        self._capture.close()


_listener = VoiceListener()


def listen():
    """Listen using the shared voice listener."""

    return _listener.listen()


def close():
    """Close the shared voice listener."""

    _listener.close()
