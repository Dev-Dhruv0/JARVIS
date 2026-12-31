from commands.browser.search import GoogleSearchProvider
from commands.browser.windows import WindowsBrowserController
from commands.browser.windows import WindowsBrowserController
from models.capabilities import Capability, CapabilityResult
from models.responses import CommandRequest


class BrowserCapability(Capability):
    """Handle browser-related actions."""

    def __init__(self):
        self._browser = WindowsBrowserController()
        self._search_provider = GoogleSearchProvider()

    def can_handle(self, request: CommandRequest) -> bool:
        return request.command in {"open_url", "search_web"}

    def execute(self, request: CommandRequest) -> CapabilityResult:
        if request.command == "open._url":
            return self._open_url(request)

        if request.command == "search_web":
            return self._search_web(request)

        return CapabilityResult(
            success=False,
            message=f"I don't know how to perform {request.command} yet.",
        )

    def open_url(self, request: CommandRequest) -> CapabilityResult:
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

    def _search_web(self, request: CommandRequest) -> CapabilityResult:
        if not request.target:
            return CapabilityResult(
                success=False,
                message="You didn't specify what to search for.",
            )

        search_url = self._search_provider.build_search_url(request.target)

        try:
            self._browser.open_url(search_url)
        except OSError as error:
            print(f"Browser search error: {error}")

            return CapabilityResult(
                success=False,
                message=f"I couldn't search for {request.target}.",
            )
        
        return CapabilityResult(
            success=True,
            message=f"Opening {request.target}.",
        )