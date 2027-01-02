import time

from brain.ai import ask_jarvis
from commands.router import CommandRouter
from core.events import EventManager, EventType
from core.state import LifecycleState, StateManager
from memory.memory import remember
from models.responses import Intent
from speech.speaker import speak


class JARVISCore:
    """Coordinate JARVIS intelligence, memory, and command execution."""

    def __init__(
        self,
        router: CommandRouter | None = None,
        state_manager: StateManager | None = None,
        event_manager: EventManager | None = None,
    ):
        self._router = router or CommandRouter()
        self._state_manager = state_manager or StateManager()
        self._event_manager = event_manager or EventManager()

    @property
    def state_manager(self) -> StateManager:
        """Return the lifecycle state manager."""
        return self._state_manager

    @property
    def event_manager(self) -> EventManager:
        """Return the public Core event manager."""
        return self._event_manager

    def listen(self, listen_function) -> str:
        """Capture and recognize user speech through the voice interface."""
        self._set_state(LifecycleState.LISTENING)
        self._emit(EventType.LISTENING_STARTED)

        try:
            return listen_function()
        except Exception as error:
            self._handle_error(error)
            raise
        finally:
            if self._state_manager.state is LifecycleState.LISTENING:
                self._set_state(LifecycleState.IDLE)

    def process_input(self, user_input: str) -> None:
        """Process one user input through the current JARVIS pipeline."""
        self._set_state(LifecycleState.PROCESSING)
        self._emit(EventType.PROCESSING_STARTED)

        try:
            ai_start = time.perf_counter()

            result = ask_jarvis(user_input)

            ai_end = time.perf_counter()

            print(
                f"[JARVIS] AI processing: "
                f"{ai_end - ai_start: 2f}s"
            )

            if result.intent is Intent.REMEMBER:
                memory = result.remember

                remember(memory.key, memory.value)
                self.speak(
                    f"I'll remember that sir, {memory.value}."
                )

            elif result.intent is Intent.COMMAND:
                command = result.command

                execution_start = time.perf_counter()

                success, message = self._router.dispatch(command)

                execution_end = time.perf_counter()

                print(
                    f"[JARVIS] Capability execution: "
                    f"{execution_end - execution_start: 2f}s"
                )

                self._emit(
                    EventType.RESPONSE_GENERATED,
                    {"response": message},
                )
                self.speak(message)

            else:
                self._emit(
                    EventType.RESPONSE_GENERATED,
                    {"response": result.response},
                )
                self.speak(result.response)

        except Exception as error:
            self._handle_error(error)
            raise

    def speak(self, text: str) -> None:
        """Speak a response and return to idle when finished."""
        self._set_state(LifecycleState.SPEAKING)
        self._emit(
            EventType.SPEAKING_STARTED,
            {"text": text},
        )

        try:
            speak(text)
        finally:
            self._set_state(LifecycleState.IDLE)

    def _set_state(self, state: LifecycleState) -> None:
        """Change lifecycle state and publish the change."""
        previous_state = self._state_manager.state
        self._state_manager.set_state(state)

        if previous_state is not state:
            self._emit(
                EventType.STATE_CHANGED,
                {
                    "previous_state": previous_state.value,
                    "state": state.value,
                },
            )

    def _emit(
        self,
        event_type: EventType,
        data: dict | None = None,
    ) -> None:
        """Publish a Core event."""
        self._event_manager.emit(event_type, data)

    def _handle_error(self, error: Exception) -> None:
        """Publish an error event and enter the error state."""
        self._set_state(LifecycleState.ERROR)
        self._emit(
            EventType.ERROR_OCCURRED,
            {"error": str(error)},
        )
