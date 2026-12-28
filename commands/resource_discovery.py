from pathlib import Path

from commands.resource_location_provider import ResourceLocationProvider


def discover_resource(
    name: str,
    search_roots: tuple[Path, ...] | None = None,
) -> list[Path]:
    """Search configured locations for files or folders matching a name."""

    target = " ".join(name.lower().strip().split())

    if not target:
        return []

    if search_roots is None:
        locations = ResourceLocationProvider().get_locations()
        roots = tuple(location.path for location in locations)
    else:
        roots = search_roots

    matches = []

    for root in roots:
        if not root.exists():
            continue

        try:
            for path in root.rglob("*"):
                if path.name.lower() == target:
                    matches.append(path)

        except OSError as error:
            print(f"Resource discovery error in {root}: {error}")

    return matches