import time

import speech_recognition as sr


class VoiceListener:
    """Handle microphone input and speech recognition."""

    def __init__(self):
        self._recognizer = sr.Recognizer()

        self._recognizer.pause_threshold = 1.0
        self._recognizer.non_speaking_duration = 0.5

        self._microphone = sr.Microphone()

        print("[JARVIS] Microphone:")
        print(f"  Name: {self._microphone.device_index}")
        print(f"  Sample Rate: {self._microphone.SAMPLE_RATE}")
        print(f"  Chunk size: {self._microphone.CHUNK}")

    def calibrate(self) -> None:
        """Calibrate the microphone for the current environment."""

        with self._microphone as source:
            print("[JARVIS] Calibrating microphone...")
            self._recognizer.adjust_for_ambient_noise(
                source,
                duration=1,
            )

        print("[JARVIS] Microphone calibrated.")

    def listen(self) -> str:
        """Listen for speech and return the recognized text."""

        listen_start = time.perf_counter()

        with self._microphone as source:
            print("[JARVIS] Listening...")

            try:
                audio = self._recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=None,
                )

            except sr.WaitTimeoutError:
                print("[JARVIS] I didn't hear anything.")
                return ""

        listen_end = time.perf_counter()

        print(
            f"[JARVIS] Speech capture: "
            f"{listen_end - listen_start:.2f}s"
        )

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


_listener = VoiceListener()


def calibrate():
    """Calibrate the shared voice listener."""

    _listener.calibrate()


def listen():
    """Listen using the shared voice listener."""

    return _listener.listen()