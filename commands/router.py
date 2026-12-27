from commands.applications import open_application
from models.responses import CommandRequest


class CommandRouter:
    """Route JARVIS commands to their registered handlers."""

    def __init__(self):
        self._handlers = {
            "open_application": open_application,
        }

    def register(self, command_name, handler):
        """Register a handler for a command."""
        self._handlers[command_name] = handler

    def dispatch(self, request: CommandRequest, **kwargs):
        """Dispatch a structured command request to its handler."""

        handler = self._handlers.get(request.command)

        if not handler:
            return (
                False,
                f"I don't know how to perform {request.command} yet."
            )

        return handler(request.target, **kwargs)
