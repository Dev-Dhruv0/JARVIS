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
        return request.command in self._COMMANDS or request.command == "set_volume"

    def execute(self, request: CommandRequest) -> CapabilityResult:
        if request.command == "set_volume":
            return self._set_volume(request)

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

    def _set_volume(self, request: CommandRequest) -> CapabilityResult:
        if request.target is None:
            return CapabilityResult(
                success=False,
                message="You didn't specify a volume level.",
            )

        try:
            level = float(request.target.strip().rstrip("%"))
        except ValueError:
            return CapabilityResult(
                success=False,
                message="I couldn't understand that volume level.",
            )

        if not 0 <= level <= 100:
            return CapabilityResult(
                success=False,
                message="Volume must be between 0 and 100 percent.",
            )

        try:
            self._audio.set_volume(level)
        except Exception as error:
            print(f"System control error: {error}")
            return CapabilityResult(
                success=False,
                message="I couldn't control the system audio.",
            )

        return CapabilityResult(
            success=True,
            message=f"Volume set to {level:g} percent.",
        )
