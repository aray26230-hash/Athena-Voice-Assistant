# ==========================
# ATHENA AI ASSISTANT
# apps.py
# ==========================

import os
import webbrowser


# ----------------------------
# Desktop Applications
# ----------------------------

apps = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "paint": "mspaint.exe",
    "command prompt": "cmd.exe",
    "cmd": "cmd.exe",
    "file explorer": "explorer.exe",
    "explorer": "explorer.exe",
}


# ----------------------------
# Websites
# ----------------------------

websites = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "gmail": "https://mail.google.com",
    "github": "https://github.com",
    "linkedin": "https://www.linkedin.com",
    "chatgpt": "https://chat.openai.com",
    "facebook": "https://www.facebook.com",
    "instagram": "https://www.instagram.com",
    "x": "https://x.com",
    "twitter": "https://twitter.com",
    "whatsapp": "https://web.whatsapp.com",
    "amazon": "https://www.amazon.in",
    "flipkart": "https://www.flipkart.com",
    "netflix": "https://www.netflix.com",
    "spotify": "https://open.spotify.com",
    "leetcode": "https://leetcode.com",
    "geeksforgeeks": "https://www.geeksforgeeks.org",
    "stackoverflow": "https://stackoverflow.com",
}


def open_app(name):
    """
    Open a Windows application.
    Returns True if opened successfully.
    """

    name = name.lower().strip()

    if name in apps:
        try:
            os.startfile(apps[name])
            return True
        except Exception:
            return False

    return False


def open_website(name):
    """
    Open a website.
    Returns True if opened successfully.
    """

    name = name.lower().strip()

    if name in websites:
        webbrowser.open(websites[name])
        return True

    return False