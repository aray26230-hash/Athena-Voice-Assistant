# ==========================
# ATHENA AI ASSISTANT
# listen.py
# ==========================

import speech_recognition as sr


def take_command():
    """
    Listens to the microphone and returns the recognized text.
    Returns None if speech is not recognized.
    """

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.pause_threshold = 1
        recognizer.energy_threshold = 300
        recognizer.dynamic_energy_threshold = True

        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
        except Exception:
            print("No speech detected.")
            return None

    try:
        print("Recognizing...")
        command = recognizer.recognize_google(audio, language="en-IN")
        print(f"You said: {command}")
        return command.lower()

    except sr.UnknownValueError:
        print("Sorry, I couldn't understand.")
        return None

    except sr.RequestError:
        print("Network error. Please check your internet connection.")
        return None

    except Exception as e:
        print("Error:", e)
        return None