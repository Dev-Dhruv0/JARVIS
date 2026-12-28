from commands.file_resolver import KNOWN_FOLDERS, resolve_known_folder
from models.resource_locations import ResourceSearchLocation
from commands.resource_location_config import load_configured_locations


class ResourceLocationProvider:
    """Provide filesystem locations that can be searched for resources."""

    def get_locations(self) -> tuple[ResourceSearchLocation, ...]:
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