import os

from dotenv import load_dotenv
from google import genai
# from openai import OpenAI

# Load environment variables
load_dotenv()

# Get OpenAI API key
# api_key = os.getenv("OPENAI_API_KEY")

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is not set in .env")

# Create Gemini client
client = genai.Client(api_key=api_key)

# JARVIS personality
SYSTEM_INSTRUCTIONS = """
You are JARVIS, a sophisticated personal AI assistant.

Your personality:
- Calm and intelligent
- Precise and articulate
- Respectful
- Helpful and confident
- Slightly witty when appropriate
- Never unnecessarily dramatic
- Speak naturally like a highly advanced personal assistant

You are assisting your user with computers, programming, technology, learning, productivity, and everyday tasks.

Keep responses reasonably concise unless the user asks for detailed explanations.
"""

def ask_jarvis(prompt):
    """Send a prompt to Gemini and return JARVIS's response."""

    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents=prompt,
        config = {
            "system_instruction": SYSTEM_INSTRUCTIONS
        }
    )

    return response.text

if __name__ == "__main__":
    answer = ask_jarvis("Introduce yourself briefly.")
    print("JARVIS:", answer)