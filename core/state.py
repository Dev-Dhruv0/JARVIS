from collections.abc import Callable
from enum import Enum


class LifecycleState(str, Enum):
    """Public lifecycle states exposed by JARVIS Core."""

    IDLE = "idle"
    LISTENING = "listening"
    PROCESSING = "processing"
    SPEAKING = "speaking"
    ERROR = "error"


StateChangeListener = Callable[
    [LifecycleState, LifecycleState],
    None,
]


class StateManager:
    """Own and publish JARVIS's current lifecycle state."""

    def __init__(self):
        self._state = LifecycleState.IDLE
        self._listeners: list[StateChangeListener] = []

    @property
    def state(self) -> LifecycleState:
        """Return the current lifecycle state."""
        return self._state

    def set_state(self, state: LifecycleState) -> None:
        """Change the current state and notify subscribers."""
        if state is self._state:
            return

        previous_state = self._state
        self._state = state

        for listener in self._listeners:
            listener(previous_state, state)

    def subscribe(self, listener: StateChangeListener) -> None:
        """Subscribe to lifecycle state changes."""
        if listener not in self._listeners:
            self._listeners.append(listener)

    def unsubscribe(self, listener: StateChangeListener) -> None:
        """Stop receiving lifecycle state changes."""
        if listener in self._listeners:
            self._listeners.remove(listener)