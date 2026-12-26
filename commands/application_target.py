from dataclasses import dataclass
from pathlib import Path

@dataclass
class ApplicationTarget:
    """Describe how an application can be launched."""

    target_type: str
    target: str | Path
    arguments: str = ""
    working_directory: str | Path | None = None