import time

from brain.ai import ask_jarvis
from commands.router import CommandRouter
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
    ):
        self._router = router or CommandRouter()
        self._state_manager = state_manager or StateManager()

    @property
    def state_manager(self) -> StateManager:
        """Return the lifecycle state manager."""
        return self._state_manager

    def listen(self, listen_function) -> str:
        """Capture and recognize user speech through the voice interface."""
        self._state_manager.set_state(LifecycleState.LISTENING)

        try:
            return listen_function()
        except Exception:
            self._state_manager.set_state(LifecycleState.ERROR)
            raise
        finally:
            if self._state_manager.state is LifecycleState.LISTENING:
                self._state_manager.set_state(LifecycleState.IDLE)

    def process_input(self, user_input: str) -> None:
        """Process one user input through the current JARVIS pipeline."""
        self._state_manager.set_state(LifecycleState.PROCESSING)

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

                self.speak(message)

            else:
                self.speak(result.response)

        except Exception:
            self._state_manager.set_state(LifecycleState.ERROR)
            raise

    def speak(self, text: str) -> None:
        """Speak a response and return to idle when finished."""
        self._state_manager.set_state(LifecycleState.SPEAKING)

        try:
            speak(text)
        finally:
            self._state_manager.set_state(LifecycleState.IDLE)
