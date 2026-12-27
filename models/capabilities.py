from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any

from models.responses import CommandRequest


@dataclass
class CapabilityResult:
    """Describe the outcome of a capability execution."""

    success: bool
    message: str
    data: dict[str, Any] = field(default_factory=dict)


class Capability(ABC):
    """Base contract for capabilities JARVIS can execute."""

    @abstractmethod
    def can_handle(self, request: CommandRequest) -> bool:
        """Return whether this capability can handle the request."""
        raise NotImplementedError

    @abstractmethod
    def execute(self, request: CommandRequest) -> CapabilityResult:
        """Execute the request and return a standardized result."""
        raise NotImplementedError
