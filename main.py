
from speech import speak
from listen import take_command
from commands import execute_command
from datetime import datetime


def wish_user():
    """Wish the user based on current time."""
    hour = datetime.now().hour

    if 5 <= hour < 12:
        speak("Good Morning Akash How May I Help You?")
    elif 12 <= hour < 17:
        speak("Good Afternoon Akash How May I Help You?")
    elif 17 <= hour < 21:
        speak("Good Evening Akash How May I Help You?")
    else:
        speak("Hello Akash How May I Help You?")

    speak("I am Athena, your personal AI assistant.")
    speak("How can I help you today?")


def main():
    wish_user()

    while True:
        command = take_command()

        if not command:
            continue

        command = command.lower().strip()

        # Exit Commands
        if command in [
            "exit",
            "quit",
            "stop",
            "goodbye",
            "bye",
            "close athena"
        ]:
            speak("Goodbye! Have a great day.")
            break

        try:
            execute_command(command)

        except Exception as e:
            print("Error:", e)
            speak("Sorry, something went wrong.")


if __name__ == "__main__":
    main()