from commands.capabilities.application import ApplicationCapability
from commands.capabilities.file import FileCapability
from commands.capabilities.system import SystemCapability
from commands.capability_registry import CapabilityRegistry
from commands.capabilities.browser import BrowserCapability
from models.responses import CommandRequest


class CommandRouter:
    """Route JARVIS commands through registered capabilities."""

    def __init__(self, registry: CapabilityRegistry | None = None):
        self._registry = registry or self._create_default_registry()

    @staticmethod
    def _create_default_registry() -> CapabilityRegistry:
        """Create the default set of capabilities available to JARVIS."""

        registry = CapabilityRegistry()
        registry.register(ApplicationCapability())
        registry.register(FileCapability())
        registry.register(SystemCapability())
        registry.register(BrowserCapability())

        return registry

    def register(self, capability):
        """Register a capability with the router."""
        self._registry.register(capability)

    def dispatch(self, request: CommandRequest) -> tuple[bool, str]:
        """Find a capability for the request and execute it."""

        capability = self._registry.find(request)

        if not capability:
            return (
                False,
                f"I don't know how to perform {request.command} yet.",
            )

        result = capability.execute(request)

        return result.success, result.message
