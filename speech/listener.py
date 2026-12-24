import speech_recognition as sr

def listen():
    """Listen through the microphone and return recognized text."""

    recognizer = sr.Recognizer()

    recognizer.pause_threshold = 2.0
    recognizer.non_speaking_duration = 0.5

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=None
            )
        
        except sr.WaitTimeoutError:
            print("JARVIS: I didn't hear anything.")
            return ""
        
    try:
        text = recognizer.recognize_google(audio)
        print(f"You: {text}")
        return text
    

    except sr.UnknownValueError:
        print("JARVIS: I didn't catch that.")
        return ""
    
    except sr.RequestError:
        print("JARVIS: Speech recognition service is unavailable.")
        return ""

if __name__ == "__main__":
    listen()
