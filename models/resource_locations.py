from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class ResourceSearchLocation:
    """Describe a filesystem location that can be searched for resources."""

    path: Path
    name: str