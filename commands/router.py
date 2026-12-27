from commands.capabilities.application import ApplicationCapability
from models.capabilities import CapabilityResult
from models.responses import CommandRequest


class CommandRouter:
    """Route JARVIS commands to registered capabilities."""

    def __init__(self):
        self._capabilities = [
            ApplicationCapability(),
        ]

    def register(self, capability):
        """Register a capability with the router."""
        self._capabilities.append(capability)

    def dispatch(self, request: CommandRequest) -> tuple[bool, str]:
        """Find a capability for the request and execute it."""

        for capability in self._capabilities:
            if capability.can_handle(request):
                result: CapabilityResult = capability.execute(request)

                return result.success, result.message

        return (
            False,
            f"I don't know how to perform {request.command} yet.",
        )
