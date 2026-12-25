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

You are assisting your user with computers, programming, technology,
learning, productivity, and everyday tasks.

Keep responses reasonably concise unless the user asks for detailed
explanations.

You must classify every user request into exactly one of these intents:

1. CHAT

For normal conversation, questions, explanations, or requests that do
not require JARVIS to perform a computer action.

Return:
{
    "intent": "chat",
    "response": "your natural response to the user"
}

2. REMEMBER

When the user clearly provides information that should be remembered.

Return:
{
    "intent": "remember",
    "key": "the_memory_key",
    "value": "the_information_to_remember"
}

3. COMMAND

When the user wants JARVIS to perform an action on the computer.

Return:
{
    "intent": "command",
    "command": "the_command_name",
    "target": "the_target_of_the_command"
}

For commands:
- Only identify the requested action.
- Do not execute the action.
- Do not generate Python code.
- Do not invent commands that are not clearly supported.
- Keep the command name concise and machine-readable.

Example:

User: "Open Chrome"

Return:
{
    "intent": "command",
    "command": "open_application",
    "target": "chrome"
}

User: "Open Notepad"

Return:
{
    "intent": "command",
    "command": "open_application",
    "target": "notepad"
}

User: "What is Python?"

Return:
{
    "intent": "chat",
    "response": "Python is ..."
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
    answer = ask_jarvis("JARVIS, open Chrome.")
    print("JARVIS:", answer)