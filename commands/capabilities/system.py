from commands.system.windows_audio import WindowsAudioController
from models.capabilities import Capability, CapabilityResult
from models.responses import CommandRequest


class SystemCapability(Capability):
    """Handle system-level controls."""

    _COMMANDS = {
        "volume_up": "volume_up",
        "volume_down": "volume_down",
        "mute": "mute",
        "unmute": "unmute",
    }

    def __init__(self):
        self._audio = WindowsAudioController()

    def can_handle(self, request: CommandRequest) -> bool:
        return request.command in self._COMMANDS

    def execute(self, request: CommandRequest) -> CapabilityResult:
        action = self._COMMANDS.get(request.command)

        if action is None:
            return CapabilityResult(
                success=False,
                message=f"I don't know how to perform {request.command} yet.",
            )

        try:
            getattr(self._audio, action)()
        except Exception as error:
            print(f"System control error: {error}")
            return CapabilityResult(
                success=False,
                message="I couldn't control the system audio.",
            )

        messages = {
            "volume_up": "Volume increased.",
            "volume_down": "Volume decreased.",
            "mute": "System audio muted.",
            "unmute": "System audio unmuted.",
        }

        return CapabilityResult(
            success=True,
            message=messages[action],
        )
