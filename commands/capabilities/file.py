import os
from pathlib import Path

from commands.file_resolver import resolve_known_folder
from models.capabilities import Capability, CapabilityResult
from models.responses import CommandRequest


class FileCapability(Capability):
    """Handle commands that open files or folders."""

    def can_handle(self, request: CommandRequest) -> bool:
        """Return whether this capability handles the requested command."""
        return request.command == "open_file"

    def execute(self, request: CommandRequest) -> CapabilityResult:
        """Open the requested file or folder."""

        if not request.target:
            return CapabilityResult(
                success=False,
                message="You didn't specify a file or folder.",
            )

        known_folder = resolve_known_folder(request.target)

        if known_folder is not None:
            target = known_folder
        else:
            target = Path(request.target).expanduser()

        if not target.exists():
            return CapabilityResult(
                success=False,
                message=f"I couldn't find {request.target}.",
            )

        try:
            os.startfile(str(target))

            return CapabilityResult(
                success=True,
                message=f"Opening {target.name}.",
            )

        except OSError as error:
            print(f"File opening error: {error}")

            return CapabilityResult(
                success=False,
                message=f"I couldn't open {target.name}.",
            )
