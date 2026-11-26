## Mini Voice Assistant (Python)

I made this mini voice assistant project in Python to practice speech recognition, text-to-speech, and basic automation. It listens to my voice commands, replies back using Windows voice, tells the time and date, opens websites, and plays songs from a custom music dictionary.

# What It Can Do
- ** Wake Word Detection:** Activates on saying `"Chatbot"` (or responds directly to commands).
- **Time & Date:** Tells the current time and today's date when asked.
- **Open Websites:** Opens Google, YouTube, Brave, Claude, and Telegram directly in the browser.
- **Play Music:** Plays songs saved in `musiclibrary.py` on YouTube.
- **Exit:** Stops running when I say `"exit"`.

#Libraries Used

- `SpeechRecognition` (for capturing and recognizing voice)
- `pyttsx3` (for offline text-to-speech on Windows)
- `pyaudio` (for microphone access)
- `webbrowser` & `datetime` (built-in Python modules)

# Files in This Repo

- `mini voice assiasant.py` - Main script with voice recognition and command logic.
- `musiclibrary.py` - Python dictionary containing song names and their YouTube links.
- `.gitignore` - Ignores `__pycache__` and `.vscode` folders.

# How to Run

1. Clone this repository or download the files.
2. Install the required libraries:
   ```bash
   pip install SpeechRecognition pyttsx3 pyaudio
