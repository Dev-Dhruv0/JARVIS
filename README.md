# JARVIS

A personal AI assistant built with Python, designed to evolve into a modular, extensible JARVIS-style assistant for desktop and eventually multiple platforms.

## Current Capabilities

- Voice input through the system microphone
- Long-form speech recognition without premature phrase cutoffs
- Speech recognition using Google Speech Recognition
- AI conversation and intent routing using Google Gemini
- Structured and validated AI responses using Python data contracts
- Custom JARVIS personality and responses
- Continuous voice interaction
- Voice command to exit the assistant
- Persistent local memory
- Application discovery and launching on Windows
- Support for traditional desktop applications, executables, shortcuts, and packaged Windows applications
- File and folder opening
- Windows Known Folder resolution for locations such as Desktop, Documents, Downloads, Pictures, Videos, and Music
- Resource discovery by filename or folder name inside configured search locations
- Resource resolution with explicit outcomes for resolved, ambiguous, and not-found targets
- Configurable resource search locations
- Windows system audio control including volume, mute, and absolute volume adjustment
- Browser URL opening using the system default browser
- Web search through an extensible search-provider abstraction
- Capability-based command architecture designed for future expansion

## Architecture

JARVIS is being built around a capability-oriented architecture rather than a collection of hardcoded commands.

```text
User
  ↓
Speech / Text Input
  ↓
Gemini AI
  ↓
Structured JARVISResponse
  ↓
CommandRequest
  ↓
Command Router
  ↓
Capability Registry
  ↓
Capability
  ↓
Platform-specific implementation
  ↓
Operating System
```

The core design separates **what the user wants** from **how the operating system performs it**.

For example, Gemini can interpret:

```text
"Open my Downloads folder"
```

as:

```text
command = "open_file"
target = "downloads"
```

The Windows capability layer is then responsible for resolving and opening the actual location.

## Resource Resolution

File and folder handling uses a layered resolution strategy:

```text
Requested resource
       ↓
Known Windows folder?
       ↓
Explicit filesystem path?
       ↓
Resource discovery
       ↓
┌──────────────┬──────────────┬──────────────┐
│ One match    │ Many matches │ No matches   │
│ RESOLVED     │ AMBIGUOUS    │ NOT_FOUND    │
└──────────────┴──────────────┴──────────────┘
```

This prevents Gemini from inventing operating-system paths and keeps filesystem resolution deterministic and testable.

Known Windows folders are resolved through Windows' Known Folder API rather than assuming locations such as `C:\\Users\\...`, which also allows locations redirected by OneDrive or other Windows configuration to work correctly.

Resource discovery can also search explicitly supplied locations, such as:

```text
A:\\CV
```

allowing files such as:

```text
A:\\CV\\Dhruv_Sharma_s_CV.pdf
```

to be discovered without hardcoding that path into the AI layer.

## Application Control

Application launching uses dynamic discovery instead of relying on hardcoded executable paths.

JARVIS can discover applications through Windows application sources and supports:

- Start Menu applications
- Executables available through PATH
- Windows registry App Paths
- Windows system application locations
- Packaged / Microsoft Store applications

Applications are represented through an `ApplicationTarget` abstraction before being passed to the platform-specific launcher.

## Capability Architecture

Capabilities are independent modules implementing a common contract.

Current capabilities include:

```text
ApplicationCapability
FileCapability
SystemCapability
BrowserCapability
```

The capability registry allows additional functionality to be registered without rewriting the command router.

The intended architecture is:

```text
JARVIS CORE
AI / Memory / Planning / Personality
            |
      Capability API
       /     |     \\
   Windows Android Future
```

Windows is currently the first platform implementation. The long-term goal is to keep the core platform-independent so additional platforms can be introduced through adapters rather than platform-specific logic leaking into the core.

## Project Structure

```text
JARVIS/
├── brain/
│   └── ai.py
├── commands/
│   ├── capabilities/
│   │   ├── application.py
│   │   ├── browser.py
│   │   ├── file.py
│   │   └── system.py
│   ├── applications/
│   ├── browser/
│   │   ├── search.py
│   │   └── windows.py
│   ├── resources/
│   ├── system/
│   │   └── windows_audio.py
│   ├── capability_registry.py
│   └── router.py
├── memory/
│   └── memory.py
├── models/
│   ├── capabilities.py
│   ├── resolution.py
│   └── responses.py
├── speech/
│   ├── listener.py
│   └── speaker.py
├── main.py
├── config.py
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
- Windows APIs
- VS Code
- Git / GitHub

## Development

The project uses a Python virtual environment:

```text
.venv/
```

VS Code is configured to use the project's virtual environment as its Python interpreter.

Environment variables are stored locally in `.env`.

**Never commit `.env` or expose API keys.**

ElevenLabs voice output is integrated but can be disabled during development to avoid unnecessary API usage.

## Status

**Active development.**

The voice → AI → structured response → command → capability pipeline is working.

Current development is focused on building a reliable, extensible computer-control and voice-interaction foundation rather than adding isolated one-off commands.

## Roadmap

### Foundation
- [x] Voice input
- [x] AI conversation
- [x] Structured response contracts
- [x] Persistent memory
- [x] Capability architecture
- [x] Capability registry

### Windows Computer Control
- [x] Dynamic application discovery
- [x] Desktop application launching
- [x] Packaged Windows application launching
- [x] File and folder opening
- [x] Windows Known Folder resolution
- [x] Resource discovery
- [x] Resource resolution
- [x] Configurable resource search locations
- [x] System audio controls
- [ ] Window management
- [x] Browser URL opening
- [x] Web search

### Voice Pipeline
- [x] Voice input
- [x] Long-form speech recognition
- [x] Startup microphone calibration
- [x] Speech capture latency improvements
- [ ] Voice Activity Detection (VAD)
- [ ] Explicit voice pipeline state management

### Intelligence
- [ ] Short-term conversational context
- [ ] Multi-step planning
- [ ] Advanced memory
- [ ] Agentic workflows
- [ ] Better ambiguity handling

### Cross-platform
- [ ] Platform adapter architecture
- [ ] Android implementation
- [ ] Cross-device JARVIS communication

### Polish and Reliability
- [ ] Security boundaries
- [ ] Permission handling
- [ ] Error recovery
- [ ] Observability and logging
- [ ] Performance improvements
- [ ] Graphical interface

## Development Philosophy

JARVIS is intended to become a real extensible assistant rather than a collection of hardcoded demonstrations.

Key principles:

1. **Gemini decides what the user means; capabilities decide how to execute it.**
2. **Schemas and contracts are the source of truth.**
3. **Platform-specific behavior stays behind platform-specific boundaries.**
4. **Resource and application discovery should be dynamic rather than dependent on hardcoded paths.**
5. **Ambiguous operations should be represented explicitly rather than guessed.**
6. **New capabilities should be addable without rewriting the core router.**
7. **Security and reliability take priority over convenient arbitrary command execution.**
