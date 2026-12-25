from brain.ai import ask_jarvis
from speech.listener import listen
from speech.speaker import speak
from memory.memory import recall, remember
from commands.applications import open_application

def main():
    print("JARVIS is online.")

    name = recall("user_name")
    if name:
        print(f"Welcome back, {name}.")

    print("Type 'exit' to shut down.\n")

    while True:
        user_input = listen()

        if not user_input:
            continue

        if user_input.lower() == "exit":
            speak("Goodbye, sir.")
            break

        result = ask_jarvis(user_input)

        if result["intent"] == "remember":
            remember(result["key"], result["value"])
            speak(f"I'll remember that sir, {result['value']}.")

        elif result["intent"] == "command":
            command = result["command"]
            target = result["target"]

            if command == "open_application":
                success, message = open_application(target)
                speak(message)

            else:
                speak(f"I don't know how to perform {command} yet.")

        else:
            speak(result["response"])

if __name__ == "__main__":
    main()