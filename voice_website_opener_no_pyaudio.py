import speech_recognition as sr
import webbrowser
from urllib.parse import quote

# Voice Website Opener
# Python 3.13 friendly: uses sounddevice instead of PyAudio.

WEBSITES = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "github": "https://github.com",
    "gmail": "https://mail.google.com",
    "chatgpt": "https://chatgpt.com",
    "wikipedia": "https://www.wikipedia.org",
    "spotify": "https://open.spotify.com",
    "canva": "https://www.canva.com",
}

SAMPLE_RATE = 16000


def listen():
    """Record a short microphone clip using sounddevice and recognize it."""
    import sounddevice as sd

    recognizer = sr.Recognizer()

    print("\nListening...")

    # Record up to 6 seconds from the default microphone.
    recording = sd.rec(
        int(6 * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16",
    )
    sd.wait()

    audio = sr.AudioData(recording.tobytes(), SAMPLE_RATE, 2)

    try:
        command = recognizer.recognize_google(audio)
        print(f"You said: {command}")
        return command.lower().strip()

    except sr.UnknownValueError:
        print("I couldn't understand that.")
    except sr.RequestError:
        print("Google speech recognition is unavailable. Check your internet connection.")
    except Exception as e:
        print(f"Microphone/recognition error: {e}")

    return ""


def open_website(command):
    words = command.split()

    # Open known websites.
    for site_name, url in WEBSITES.items():
        if site_name in words:
            print(f"Opening {site_name}...")
            webbrowser.open(url)
            return True

    # Search Google.
    if command.startswith("search for "):
        query = command.removeprefix("search for ").strip()

        if query:
            url = "https://www.google.com/search?q=" + quote(query)
            print(f"Searching for: {query}")
            webbrowser.open(url)
            return True

    return False


def main():
    print("=" * 35)
    print("     VOICE WEBSITE OPENER")
    print("=" * 35)
    print("Say: 'open YouTube'")
    print("Say: 'open GitHub'")
    print("Say: 'open Google'")
    print("Say: 'search for Python tutorials'")
    print("Say: 'stop' to exit")
    print("=" * 35)

    while True:
        try:
            command = listen()

            if not command:
                continue

            if command in {"stop", "exit", "quit", "close"}:
                print("Goodbye!")
                break

            if not open_website(command):
                print("I don't know that command.")

        except KeyboardInterrupt:
            print("\nStopped.")
            break
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
