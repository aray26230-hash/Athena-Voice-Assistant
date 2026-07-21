
import pyttsx3

# Initialize the text-to-speech engine
engine = pyttsx3.init()

# Configure voice
voices = engine.getProperty("voices")

# Try to use a female voice if available
if len(voices) > 1:
    engine.setProperty("voice", voices[1].id)
else:
    engine.setProperty("voice", voices[0].id)

# Configure speaking rate and volume
engine.setProperty("rate", 175)     # Speed (default is around 200)
engine.setProperty("volume", 1.0)   # Volume (0.0 to 1.0)


def speak(text):
    """
    Convert text to speech.
    """
    if not text:
        return

    print(f"Athena: {text}")

    engine.say(text)
    engine.runAndWait()


def stop_speaking():
    """
    Stop current speech immediately.
    """
    engine.stop()


if __name__ == "__main__":
    speak("Hello! I am Athena, your personal AI assistant.")