from dataclasses import dataclass
from enum import Enum


class Intent(str, Enum):
    """High-level intent categories understood by JARVIS."""

    CHAT = "chat"
    REMEMBER = "remember"
    COMMAND = "command"


@dataclass
class CommandRequest:
    """Describe a computer action JARVIS wants to perform."""

    command: str
    target: str | None = None


@dataclass
class RememberRequest:
    """Describe information JARVIS should store in memory."""

    key: str
    value: str


@dataclass
class JARVISResponse:
    """Structured response produced by JARVIS's intelligence layer."""

    intent: Intent
    response: str | None = None
    command: CommandRequest | None = None
    remember: RememberRequest | None = None
