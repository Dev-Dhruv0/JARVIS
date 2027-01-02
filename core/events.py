from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Any, Callable


class EventType(str, Enum):
    """Public events emitted by JARVIS Core."""

    STATE_CHANGED = "state_changed"
    LISTENING_STARTED = "listening_started"
    PROCESSING_STARTED = "processing_started"
    RESPONSE_GENERATED = "response_generated"
    SPEAKING_STARTED = "speaking_started"
    TASK_COMPLETED = "task_completed"
    ERROR_OCCURRED = "error_occurred"


@dataclass(frozen=True)
class JARVISEvent:
    """Immutable event published by JARVIS Core."""

    type: EventType
    timestamp: datetime
    data: dict[str, Any]


EventListener = Callable[[JARVISEvent], None]


class EventManager:
    """Publish public Core events to subscribed interfaces."""

    def __init__(self):
        self._listeners: list[EventListener] = []

    def emit(
        self,
        event_type: EventType,
        data: dict[str, Any] | None = None,
    ) -> None:
        """Publish an event to all subscribers."""
        event = JARVISEvent(
            type=event_type,
            timestamp=datetime.now(),
            data=data or {},
        )

        for listener in self._listeners:
            listener(event)

    def subscribe(self, listener: EventListener) -> None:
        """Subscribe to Core events."""
        if listener not in self._listeners:
            self._listeners.append(listener)

    def unsubscribe(self, listener: EventListener) -> None:
        """Stop receiving Core events."""
        if listener in self._listeners:
            self._listeners.remove(listener)
