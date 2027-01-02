import pyaudio
import torch
from silero_vad import load_silero_vad


SAMPLE_RATE = 16000
CHUNK_SIZE = 512


model = load_silero_vad(onnx=True)

audio = pyaudio.PyAudio()

stream = audio.open(
    format=pyaudio.paInt16,
    channels=1,
    rate=SAMPLE_RATE,
    input=True,
    frames_per_buffer=CHUNK_SIZE,
)

print("VAD test started.")
print("Speak into the microphone. Press Ctrl+C to stop.")

try:
    while True:
        data = stream.read(
            CHUNK_SIZE,
            exception_on_overflow=False,
        )

        audio_tensor = torch.frombuffer(
            bytearray(data),
            dtype=torch.int16,
        ).float()

        audio_tensor /= 32768.0

        speech_probability = model(
            audio_tensor,
            SAMPLE_RATE,
        ).item()

        print(f"Speech probability: {speech_probability:.3f}")

except KeyboardInterrupt:
    print("\nStopping VAD test.")

finally:
    stream.stop_stream()
    stream.close()
    audio.terminate()