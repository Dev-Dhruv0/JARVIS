import time

from brain.ai import ask_jarvis
from commands.router import CommandRouter
from memory.memory import recall, remember
from models.responses import Intent
from speech.listener import close, listen
from speech.speaker import speak


def main():
    print("JARVIS is online.")

    name = recall("user_name")
    if name:
        print(f"Welcome back, {name}.")

    print("Type 'exit' to shut down.\n")

    router = CommandRouter()

    try:
        while True:
            user_input = listen()

            if not user_input:
                continue

            if user_input.lower() == "exit":
                speak("Goodbye, sir.")
                break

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

                success, message = router.dispatch(command)

                execution_end = time.perf_counter()

                print(
                    f"[JARVIS] Capability execution: "
                    f"{execution_end - execution_start: 2f}s"
                )

                speak(message)

            else:
                speak(result.response)
    finally:
        close()


if __name__ == "__main__":
    main()
