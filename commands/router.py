from commands.applications import open_application

class CommandRouter:
    """Route JARVIS commands to their registered handlers."""

    def __init__(self):
        self._handlers = {
            "open_application": open_application,
        }

    def register(self, command_name, handler):
        """Register a handler for a command."""
        self._handlers[command_name] = handler

    def dispatch(self, command_name, target=None, **kwargs):
        """Dispatch a command to its registered handler."""

        handler = self._handlers.get(command_name)

        if not handler:
            return (
                False,
                f"I don't know how to perform {command_name} yet."
            )
        
        return handler(target, **kwargs)