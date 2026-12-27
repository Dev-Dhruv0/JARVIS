from pathlib import Path

from commands.file_resolver import resolve_known_folder
from models.resolution import ResolutionResult, ResolutionStatus


def resolve_resource_target(target: str) -> ResolutionResult:
    """Resolve a resource using deterministic local resolution rules."""

    normalized_target = " ".join(target.strip().split())

    if not normalized_target:
        return ResolutionResult(
            status=ResolutionStatus.NOT_FOUND,
            message="No resource target was provided.",
        )

    known_folder = resolve_known_folder(normalized_target)

    if known_folder is not None:
        return ResolutionResult(
            status=ResolutionStatus.RESOLVED,
            target=str(known_folder),
            message=f"Resolved known folder '{normalized_target}'.",
        )

    path = Path(normalized_target).expanduser()

    if path.exists():
        return ResolutionResult(
            status=ResolutionStatus.RESOLVED,
            target=str(path),
            message=f"Resolved path '{normalized_target}'.",
        )

    return ResolutionResult(
        status=ResolutionStatus.NOT_FOUND,
        message=f"Could not resolve '{target}'.",
    )
