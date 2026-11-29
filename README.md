# JARVIS

A personal AI assistant built with Python, designed to evolve into a full JARVIS-style desktop assistant.

## Current Capabilities

- Voice input through the Windows default microphone
- Speech recognition using Google Speech Recognition
- AI conversation using Google Gemini
- Neural text-to-speech using ElevenLabs
- Custom JARVIS personality and responses
- Continuous voice interaction
- Voice command to exit the assistant

## Current Architecture

```text
Microphone
    ↓
Speech Recognition
    ↓
Google Gemini
    ↓
JARVIS Response
    ↓
ElevenLabs
    ↓
Voice Output
```

## Project Structure

```text
JARVIS/
├── brain/
│   └── ai.py
├── speech/
│   ├── listener.py
│   └── speaker.py
├── main.py
├── config.py
├── memory/
├── commands/
├── interface/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Technology

- Python 3.12
- Google Gemini
- SpeechRecognition
- PyAudio
- ElevenLabs
- python-dotenv
- VS Code
- Git / GitHub

## Status

Active development.

The core voice-to-AI-to-voice pipeline is currently working. Additional features such as memory, computer control, custom commands, web capabilities, and the graphical interface will be developed incrementally.

## Development

The project uses a Python virtual environment located at:

```text
.venv/
```

VS Code is configured to use the project's virtual environment as its Python interpreter.

Environment variables are stored locally in `.env`. Do not commit `.env` or expose API keys.

## Planned Features

- Persistent memory
- Computer and application control
- Custom system commands
- Web capabilities
- JARVIS graphical interface
- More advanced voice interaction
- Improved conversation context
- Automation and productivity features
