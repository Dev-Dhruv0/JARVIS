import os

from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.play import play

# Load environment variables from .env file
load_dotenv()

# Get ElevenLabs API key
api_key = os.getenv("ELEVENLABS_API_KEY")

if not api_key:
    raise ValueError("ELEVENLABS_API_KEY is not set in .env")

# Create ElevenLabs client
client = ElevenLabs(api_key=api_key)

VOICE_ID = "Hnue6YXraCHbqzVXXCGp"

def speak(text):
    """Convert text to speech and play it."""
    print(f"JARVIS: {text}")

    audio = client.text_to_speech.convert(
        text = text,
        voice_id = VOICE_ID,
        model_id = "eleven_multilingual_v2"
    )

    # Play the generated audio
    play(audio)

    # with open("jarvis_output.mp3", "wb") as file:
    #     for chunk in audio:
    #         file.write(chunk)

if __name__ == "__main__":
    speak("Good evening, sir. JARVIS is now online.")