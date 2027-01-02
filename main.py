from core.core import JARVISCore
from memory.memory import recall
from speech.listener import close, listen
from speech.speaker import speak


def main():
    print("JARVIS is online.")

    name = recall("user_name")
    if name:
        print(f"Welcome back, {name}.")

    print("Type 'exit' to shut down.\n")

    core = JARVISCore()

    try:
        while True:
            user_input = core.listen(listen)

            if not user_input:
                core.state_manager.set_state(core.state_manager.state)
                continue

            if user_input.lower() == "exit":
                core.state_manager.set_state(core.state_manager.state)
                speak("Goodbye, sir.")
                break

            core.process_input(user_input)
    finally:
        close()


if __name__ == "__main__":
    main()
