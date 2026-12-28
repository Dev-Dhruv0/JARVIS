import os

from commands.resources.resolver import resolve_resource_target
from models.capabilities import Capability, CapabilityResult
from models.responses import CommandRequest
from models.resources import ResolutionStatus


class FileCapability(Capability):
    def can_handle(self, request: CommandRequest) -> bool:
        return request.command == "open_file"

    def execute(self, request: CommandRequest) -> CapabilityResult:
        if not request.target:
            return CapabilityResult(
                success=False,
                message="You didn't specify a file or folder.",
            )

        resolution = resolve_resource_target(request.target)

        if resolution.status is ResolutionStatus.NOT_FOUND:
            return CapabilityResult(
                success=False,
                message=f"I couldn't find {request.target}.",
            )

        if resolution.status is ResolutionStatus.AMBIGUOUS:
            candidates = ", ".join(resolution.candidates)

            return CapabilityResult(
                success=False,
                message=(
                    f"I found multiple matches for {request.target}: "
                    f"{candidates}"
                ),
            )

        if resolution.target is None:
            return CapabilityResult(
                success=False,
                message=f"I couldn't resolve {request.target}.",
            )

        try:
            os.startfile(resolution.target)

            return CapabilityResult(
                success=True,
                message=f"Opening {resolution.target}.",
            )

        except OSError as error:
            print(f"File opening error: {error}")

            return CapabilityResult(
                success=False,
                message=f"I couldn't open {request.target}.",
            )