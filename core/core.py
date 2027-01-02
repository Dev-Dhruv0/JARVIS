import time

from brain.ai import ask_jarvis
from commands.router import CommandRouter
from memory.memory import remember
from models.responses import Intent
from speech.speaker import speak


class JARVISCore:
    """Coordinate JARVIS intelligence, memory, and command execution."""

    def __init__(self, router: CommandRouter | None = None):
        self._router = router or CommandRouter()

    def process_input(self, user_input: str) -> None:
        """Process one user input through the current JARVIS pipeline."""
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
            speak(f"I'll remember that sir, {memory.value}.")

        elif result.intent is Intent.COMMAND:
            command = result.command

            execution_start = time.perf_counter()

            success, message = self._router.dispatch(command)

            execution_end = time.perf_counter()

            print(
                f"[JARVIS] Capability execution: "
                f"{execution_end - execution_start: 2f}s"
            )

            speak(message)

        else:
            speak(result.response)
