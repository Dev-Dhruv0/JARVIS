import os
import json


from dotenv import load_dotenv
from google import genai
from memory.memory import load_memory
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

When the user clearly provides information that should be remembered,
identify it as a memory request.

For memory reuests, return JSON in this format:
{
    "intent": "remember",
    "key": "the_memory_key",
    "value": "the_information_to_remember"
}

For normal conversation, return:
{
    "intent": "chat",
    "response": "your natural response to the user"
}

"""

def ask_jarvis(prompt):
    """Send a prompt to Gemini and return JARVIS's response."""

    memory = load_memory()

    try:

        response = client.models.generate_content(
            model = "gemini-3.5-flash-lite",
            contents=f"""
            Known information about the user:
            {json.dumps(memory)}
            
            User's current request:
            {prompt}
            """,
            config = {
                "system_instruction": SYSTEM_INSTRUCTIONS,
                "response_mime_type": "application/json"
            }
        )

        return json.loads(response.text)

    except Exception as error:
        print(f"JARVIS AI error: {error}")

        return {
            "intent": "chat",
            "response": "I'm having trouble reaching my AI services at the moment."
        }

if __name__ == "__main__":
    answer = ask_jarvis("Good evening, JARVIS. Introduce yourself briefly.")
    print("JARVIS:", answer)