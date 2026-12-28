import json
from pathlib import Path

from commands.resources.windows import KNOWN_FOLDERS, resolve_known_folder
from models.resources import ResourceSearchLocation


CONFIG_FILE = (
    Path(__file__).resolve().parent.parent.parent
    / "config"
    / "resource_locations.json"
)


def load_configured_locations() -> tuple[ResourceSearchLocation, ...]:
    """Load user-configured resource search locations."""

    if not CONFIG_FILE.exists():
        return ()

    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as file:
            config = json.load(file)
    except (OSError, json.JSONDecodeError) as error:
        print(f"Resource location configuration error: {error}")
        return ()

    locations = []

    for entry in config.get("resource_search_locations", []):
        name = entry.get("name")
        path = entry.get("path")

        if not name or not path:
            continue

        locations.append(
            ResourceSearchLocation(
                path=Path(path),
                name=name,
            )
        )

    return tuple(locations)


def get_resource_locations() -> tuple[ResourceSearchLocation, ...]:
    """Return system and user-configured locations available for discovery."""

    locations = []

    for folder_name in KNOWN_FOLDERS:
        folder = resolve_known_folder(folder_name)

        if folder is None or not folder.exists():
            continue

        locations.append(
            ResourceSearchLocation(
                path=folder,
                name=folder_name,
            )
        )

    locations.extend(load_configured_locations())

    return tuple(locations)
