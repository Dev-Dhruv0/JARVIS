from pathlib import Path

from commands.file_resolver import resolve_known_folder
from commands.resource_discovery import discover_resource
from commands.resource_location_provider import ResourceLocationProvider
from models.resolution import ResolutionResult, ResolutionStatus


def resolve_resource_target(
    target: str,
    search_roots: tuple[Path, ...] | None = None,
) -> ResolutionResult:
    """Resolve a resource using deterministic local resolution rules."""

    normalized_target = " ".join(target.strip().split())

    if not normalized_target:
        return ResolutionResult(
            status=ResolutionStatus.NOT_FOUND,
            message="No resource target was provided.",
        )

    # 1. Known Windows folder
    known_folder = resolve_known_folder(normalized_target)

    if known_folder is not None:
        return ResolutionResult(
            status=ResolutionStatus.RESOLVED,
            target=str(known_folder),
            message=f"Resolved known folder '{normalized_target}'.",
        )

    # 2. Configured resource location
    normalized_target_lower = normalized_target.lower()

    for location in ResourceLocationProvider().get_locations():
        if location.name.lower().strip() != normalized_target_lower:
            continue

        if not location.path.exists():
            continue

        return ResolutionResult(
            status=ResolutionStatus.RESOLVED,
            target=str(location.path),
            message=f"Resolved configured location '{normalized_target}'.",
        )

    # 3. Explicit filesystem path
    path = Path(normalized_target).expanduser()

    if path.exists():
        return ResolutionResult(
            status=ResolutionStatus.RESOLVED,
            target=str(path),
            message=f"Resolved path '{normalized_target}'.",
        )

    # 4. Resource discovery
    matches = discover_resource(
        normalized_target,
        search_roots=search_roots,
    )

    if len(matches) == 1:
        match = matches[0]

        return ResolutionResult(
            status=ResolutionStatus.RESOLVED,
            target=str(match),
            message=f"Discovered '{normalized_target}'.",
        )

    if len(matches) > 1:
        return ResolutionResult(
            status=ResolutionStatus.AMBIGUOUS,
            candidates=tuple(str(match) for match in matches),
            message=f"Found multiple matches for '{normalized_target}'.",
        )

    # 5. Nothing found
    return ResolutionResult(
        status=ResolutionStatus.NOT_FOUND,
        message=f"Could not resolve '{target}'.",
    )
