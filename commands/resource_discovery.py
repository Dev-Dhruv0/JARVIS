from pathlib import Path

from commands.file_resolver import resolve_known_folder


KNOWN_SEARCH_FOLDERS = (
    "desktop",
    "documents",
    "downloads",
    "pictures",
    "videos",
    "music",
)


def get_search_roots() -> tuple[Path, ...]:
    """Return the actual Windows locations of the user's known folders."""

    roots = []

    for folder_name in KNOWN_SEARCH_FOLDERS:
        folder = resolve_known_folder(folder_name)

        if folder is not None and folder.exists():
            roots.append(folder)

    return tuple(roots)


def discover_resource(name: str) -> list[Path]:
    """Search known user folders for files or folders matching a name."""

    target = " ".join(name.lower().strip().split())

    if not target:
        return []

    matches = []

    for root in get_search_roots():
        try:
            for path in root.rglob("*"):
                if path.name.lower() == target:
                    matches.append(path)

        except OSError as error:
            print(f"Resource discovery error in {root}: {error}")

    return matches