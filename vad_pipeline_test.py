import pyaudio

from speech.vad.collector import SpeechAudioCollector
from speech.vad.segment import SpeechSegmentDetector
from speech.vad.silero import SileroVAD


SAMPLE_RATE = 16000
CHUNK_SIZE = 512


vad = SileroVAD()
detector = SpeechSegmentDetector()
collector = SpeechAudioCollector()

audio = pyaudio.PyAudio()

stream = audio.open(
    format=pyaudio.paInt16,
    channels=1,
    rate=SAMPLE_RATE,
    input=True,
    frames_per_buffer=CHUNK_SIZE,
)

print("VAD pipeline test started.")
print("Speak normally. Press Ctrl+C to stop.")

collecting = False

try:
    while True:
        frame = stream.read(
            CHUNK_SIZE,
            exception_on_overflow=False,
        )

        probability = vad.get_speech_probability(
            frame,
            SAMPLE_RATE,
        )

        ended = detector.update(probability)

        if detector.state.value == "speaking":
            if not collecting:
                collector.start()
                collecting = True
                print("\n[Speech started]")

            collector.add(frame)

        elif collecting:
            collector.add(frame)

        if ended:
            segment = collector.finish(SAMPLE_RATE)
            collecting = False

            print(
                f"[Speech ended] "
                f"Captured {len(segment.audio)} bytes"
            )

except KeyboardInterrupt:
    print("\nStopping VAD pipeline test.")

finally:
    stream.stop_stream()
    stream.close()
    audio.terminate()