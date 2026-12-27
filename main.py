from brain.ai import ask_jarvis
from speech.listener import listen
from speech.speaker import speak
from memory.memory import recall, remember
from commands.router import CommandRouter
from models.responses import Intent


def main():
    print("JARVIS is online.")

    name = recall("user_name")
    if name:
        print(f"Welcome back, {name}.")

    print("Type 'exit' to shut down.\n")

    router = CommandRouter()

    while True:
        user_input = listen()

        if not user_input:
            continue

        if user_input.lower() == "exit":
            speak("Goodbye, sir.")
            break

        result = ask_jarvis(user_input)

        if result.intent is Intent.REMEMBER:
            memory = result.remember

            remember(memory.key, memory.value)
            speak(f"I'll remember that sir, {memory.value}.")

        elif result.intent is Intent.COMMAND:
            command = result.command

            success, message = router.dispatch(
                command.command,
                command.target,
            )

            speak(message)

        else:
            speak(result.response)


if __name__ == "__main__":
    main()
