from brain.ai import ask_jarvis
from speech.speaker import speak

def main():
    print("JARVIS is online.")
    print("Type 'exit' to shut down.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            speak("Goodbye, sir.")
            break

        response = ask_jarvis(user_input)
        speak(response)

if __name__ == "__main__":
    main()