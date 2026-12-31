from commands.browser.windows import WindowsBrowserController
from models.capabilities import Capability, CapabilityResult
from models.responses import CommandRequest


class BrowserCapability(Capability):
    """Handle browser-related actions."""

    def __init__(self):
        self._browser = WindowsBrowserController()

    def can_handle(self, request: CommandRequest) -> bool:
        return request.command == "open_url"

    def execute(self, request: CommandRequest) -> CapabilityResult:
        if not request.target:
            return CapabilityResult(
                success=False,
                message="You didn't specify a website to open.",
            )
        
        try:
            self._browser.open_url(request.target)
        except OSError as error:
            print(f"Browser error: {error}")

            return CapabilityResult(
                success=False,
                message=f"I couldn't open {request.target}.",
            )
        return CapabilityResult(
            success=True,
            message=f"Opening {request.target}.",
        )