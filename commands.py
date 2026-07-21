# ==========================
# ATHENA AI ASSISTANT
# commands.py (Part 1)
# ==========================

import webbrowser
import wikipedia
import pywhatkit
from datetime import datetime

from speech import speak
import os
import pyautogui
from datetime import datetime
from apps import open_app, open_website

def execute_command(command):
    """
    Execute the given voice command.
    """

    command = command.lower()

    # -------------------------
    # Greetings
    # -------------------------
    if "hello" in command or "hi" in command:
        speak("Hello! How can I help you?")
        return

    elif "how are you" in command:
        speak("I am doing great. Thank you for asking.")
        return

    elif "your name" in command:
        speak("My name is Athena. Your personal AI assistant.")
        return

    # -------------------------
    # Time
    # -------------------------
    elif "time" in command:
        current_time = datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {current_time}")
        return

    # -------------------------
    # Date
    # -------------------------
    elif "date" in command:
        current_date = datetime.now().strftime("%d %B %Y")
        speak(f"Today is {current_date}")
        return

    # -------------------------
    # Open Google
    # -------------------------
    elif "open google" in command:
        speak("Opening Google.")
        webbrowser.open("https://www.google.com")
        return

    # -------------------------
    # Open YouTube
    # -------------------------
    elif "open youtube" in command:
        speak("Opening YouTube.")
        webbrowser.open("https://www.youtube.com")
        return

    # -------------------------
    # Open Gmail
    # -------------------------
    elif "open gmail" in command:
        speak("Opening Gmail.")
        webbrowser.open("https://mail.google.com")
        return

    # -------------------------
    # Open ChatGPT
    # -------------------------
    elif (
        "open chatgpt" in command
        or "open chat gpt" in command
        or "open chat g p t" in command
    ):
        speak("Opening ChatGPT.")
        webbrowser.open("https://chatgpt.com")
        return

    # -------------------------
    # Open GitHub
    # -------------------------
    elif "open github" in command:
        speak("Opening GitHub.")
        webbrowser.open("https://github.com")
        return

    # -------------------------
    # Open LinkedIn
    # -------------------------
    elif "open linkedin" in command:
        speak("Opening LinkedIn.")
        webbrowser.open("https://www.linkedin.com")
        return

    elif "open settings" in command:
        os.system("start ms-settings:")
        speak("Opening Settings.")
        return

    elif "open photos" in command:
        os.system("start ms-photos:")
        speak("Opening Photos.")
        return

    elif "open store" in command:
        os.system("start ms-windows-store:")
        speak("Opening Microsoft Store.")
        return

    elif "open calculator" in command:
        os.system("calc")
        speak("Opening Calculator.")
        return

    # -------------------------
    # Wikipedia Search
    # -------------------------
    elif "wikipedia" in command:

        speak("Searching Wikipedia.")

        query = command.replace("wikipedia", "").strip()

        if query == "":
            speak("Please tell me what to search.")
            return

        try:
            result = wikipedia.summary(query, sentences=2)
            print(result)
            speak(result)

        except Exception:
            speak("Sorry, I couldn't find anything.")

        return

    # -------------------------
    # Google Search
    # -------------------------
    elif "search google for" in command:

        query = command.replace("search google for", "").strip()

        if query == "":
            speak("Please tell me what to search.")
            return

        speak(f"Searching Google for {query}")
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return

    # -------------------------
    # YouTube Search
    # -------------------------
    elif "search youtube for" in command:

        query = command.replace("search youtube for", "").strip()

        if query == "":
            speak("Please tell me what to search.")
            return

        speak(f"Searching YouTube for {query}")
        pywhatkit.playonyt(query)
        return

    # -------------------------
    # Play Song
    # -------------------------
    elif "play" in command:

        song = command.replace("play", "").strip()

        if song == "":
            speak("Please tell me the song name.")
            return

        speak(f"Playing {song} on YouTube.")
        pywhatkit.playonyt(song)
        return

    # -------------------------
    # Thank You
    # -------------------------
    elif "thank you" in command:
        speak("You're welcome. Happy to help.")
        return

    # -------------------------
    # Screenshot
    # -------------------------
    elif "take screenshot" in command or "screenshot" in command:

        folder = "Screenshots"

        if not os.path.exists(folder):
            os.makedirs(folder)

        filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"

        filepath = os.path.join(folder, filename)

        image = pyautogui.screenshot()
        image.save(filepath)

        speak("Screenshot has been saved successfully.")
        print("Saved at:", filepath)
        return

    # -------------------------
    # Open Websites
    # -------------------------
    elif "open website" in command:
        website_name = command.replace("open website", "").strip()

        if open_website(website_name):
            speak(f"Opening {website_name}.")
        else:
            speak(f"Sorry, I couldn't find the website {website_name}.")
        return

    # -------------------------
    # Open Applications
    # -------------------------
    elif "open" in command:
        app_name = command.replace("open", "").strip()

        if open_app(app_name):
            speak(f"Opening {app_name}.")
        else:
            speak(f"Sorry, I couldn't find the application {app_name}.")
        return

    # -------------------------
    # Unknown Command
    # -------------------------
    else:
        speak("Sorry, I don't understand that command yet.")