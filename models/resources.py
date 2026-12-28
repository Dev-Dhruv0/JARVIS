from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path


class ResolutionStatus(str, Enum):
    """Describe the outcome of resolving a resource target."""

    RESOLVED = "resolved"
    AMBIGUOUS = "ambiguous"
    NOT_FOUND = "not_found"


@dataclass
class ResolutionResult:
    """Describe the result of resolving a user-provided resource target."""

    status: ResolutionStatus
    target: str | None = None
    candidates: tuple[str, ...] = field(default_factory=tuple)
    message: str = ""


@dataclass(frozen=True)
class ResourceSearchLocation:
    """Describe a filesystem location that can be searched for resources."""

    path: Path
    name: str
