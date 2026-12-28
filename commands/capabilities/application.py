from commands.applications import open_application
from models.capabilities import Capability, CapabilityResult
from models.responses import CommandRequest


class ApplicationCapability(Capability):
    """Handle commands that open applications on the current platform."""

    def can_handle(self, request: CommandRequest) -> bool:
        """Return whether this capability handles the requested command."""
        return request.command == "open_application"

    def execute(self, request: CommandRequest) -> CapabilityResult:
        """Open the requested application."""

        success, message = open_application(request.target or "")

        return CapabilityResult(
            success=success,
            message=message,
        )
