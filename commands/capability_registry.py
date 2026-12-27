from models.capabilities import Capability
from models.responses import CommandRequest


class CapabilityRegistry:
    """Store and provide the capabilities available to JARVIS."""

    def __init__(self):
        self._capabilities: list[Capability] = []

    def register(self, capability: Capability) -> None:
        """Register a capability."""
        self._capabilities.append(capability)

    def find(self, request: CommandRequest) -> Capability | None:
        """Find the first capability that can handle the request."""

        for capability in self._capabilities:
            if capability.can_handle(request):
                return capability

        return None

    def all(self) -> tuple[Capability, ...]:
        """Return all registered capabilities."""
        return tuple(self._capabilities)
