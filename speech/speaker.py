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

# Voice ID for JARVIS
VOICE_ID = "Hnue6YXraCHbqzVXXCGp"
VOICE_ENABLED = False #Voice switch

def speak(text):
    """Convert text to speech and play it."""
    print(f"JARVIS: {text}")

    if not VOICE_ENABLED:
        return

    audio = client.text_to_speech.convert(
        text = text,
        voice_id = VOICE_ID,
        model_id = "eleven_multilingual_v2"
    )

    # Play the generated audio
    play(audio)

if __name__ == "__main__":
    speak("Good evening, sir. JARVIS is now online.")