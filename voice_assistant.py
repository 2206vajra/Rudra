
import sounddevice as sd
import speech_recognition as sr
import pyttsx3
import json
import urllib.request
import urllib.error
import subprocess
import pyautogui
import time
import numpy as np

from datetime import datetime
from openwakeword.model import Model

# =====================================
# RUDRA SETTINGS
# =====================================

MODEL = "llama3.2:1b"
OLLAMA_URL = "http://localhost:11434/api/chat"

WAKE_MODEL_PATH = (
   r"C:\Rudra\rudra_wake_word.onnx"
)

MICROPHONE_DEVICE = 1
SAMPLE_RATE = 16000
WAKE_THRESHOLD = 0.35

# =====================================
# SPEECH SETUP
# =====================================

recognizer = sr.Recognizer()

speaker = pyttsx3.init()
speaker.setProperty("rate", 175)

# =====================================
# WAKE WORD SETUP
# =====================================

print("Loading Rudra wake-word model...")

wake_model = Model(
    wakeword_models=[WAKE_MODEL_PATH],
    inference_framework="onnx"
)

print("Wake-word model loaded!")

# =====================================
# CONVERSATION MEMORY
# =====================================

messages = [
    {
        "role": "system",
        "content": (
            "You are Rudra, a helpful personal AI assistant. "
            "Help with questions, ideas, tasks and organisation. "
            "Speak naturally and keep answers concise. "
            "Never guess the current time or date."
        )
    }
]

# =====================================
# SPEAK FUNCTION
# =====================================

def speak(text):
    global speaker

    print("\nRudra:", text)

    try:
        speaker.stop()
        del speaker

        speaker = pyttsx3.init()
        speaker.setProperty("rate", 175)
        speaker.setProperty("volume", 1.0)

        speaker.say(text)
        speaker.runAndWait()
        speaker.stop()

        print("Speech playback completed.")

    except Exception as error:
        print("Speech error:", error)
# =====================================
# WAKE WORD LISTENER
# =====================================

def wait_for_wake_word():

    print("\nRudra is waiting for his wake word...")
    print("Say Hello Rudra or Morning Rudra.")

    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        blocksize=1280,
        device=MICROPHONE_DEVICE,
        channels=1,
        dtype="int16"
    ) as microphone:

        while True:

            audio, overflowed = microphone.read(1280)

            audio = np.squeeze(audio)

            predictions = wake_model.predict(audio)

            score = max(predictions.values())

            if score >= WAKE_THRESHOLD:

                print(
                    "\nWake word detected! Confidence:",
                    round(float(score), 3)
                )

                return

# =====================================
# COMMAND LISTENER
# =====================================

def listen():

    print("\nListening for your command...")

    try:

        audio = sd.rec(
            int(8 * SAMPLE_RATE),
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype="int16",
            device=MICROPHONE_DEVICE
        )

        sd.wait()

        audio_data = sr.AudioData(
            audio.tobytes(),
            SAMPLE_RATE,
            2
        )

        text = recognizer.recognize_google(
            audio_data,
            language="en-GB"
        )

        print("\nYou:", text)

        return text.lower()

    except sr.UnknownValueError:

        print("Sorry, I didn't understand.")
        return ""

    except sr.RequestError as error:

        print("Speech recognition error:", error)
        return ""

    except Exception as error:

        print("Microphone error:", error)
        return ""

# =====================================
# REAL COMPUTER CLOCK
# =====================================

def get_current_time():

    now = datetime.now().strftime("%I:%M %p")

    return f"The current time is {now}."

def get_current_date():

    today = datetime.now().strftime("%A, %d %B %Y")

    return f"Today is {today}."

# =====================================
# OPEN WINDOWS APPLICATIONS
# =====================================


def open_application(question):

    original_question = question.strip()
    question = question.lower()

    try:

        if "notepad" in question:

            subprocess.Popen(["notepad.exe"])
            time.sleep(2)

            if "date" in question or "today" in question:

                today = datetime.now().strftime("%d %B %Y")
                pyautogui.write(today, interval=0.05)

                return "I opened Notepad and typed today's date."

            elif "write " in question or "type " in question:

                marker = "write " if "write " in question else "type "

                start = question.find(marker) + len(marker)
                text_to_type = original_question[start:].strip()

                if text_to_type:
                    pyautogui.write(text_to_type, interval=0.05)
                    return "I typed your message in Notepad."

            return "Notepad is now open."

        elif "calculator" in question:

            subprocess.Popen(["calc.exe"])
            return "Calculator is now open."

        elif "youtube" in question:

            subprocess.Popen([
                "cmd.exe", "/c", "start", "",
                "https://www.youtube.com"
            ])

            return "Opening YouTube in your browser."

        elif "google" in question:

            subprocess.Popen([
                "cmd.exe", "/c", "start", "",
                "https://www.google.com"
            ])

            return "Opening Google in your browser."

        elif "chrome" in question:

            subprocess.Popen([
                "cmd.exe", "/c", "start", "", "chrome"
            ])

            return "Opening Google Chrome."

        return None

    except Exception as error:

        print("Application error:", error)

        return "Sorry, I couldn't open that application."

# =====================================
# ASK LOCAL AI (OLLAMA)
# =====================================

def ask_ollama(question):

    messages.append({
        "role": "user",
        "content": question
    })

    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    try:

        with urllib.request.urlopen(
            request,
            timeout=120
        ) as response:

            result = json.loads(
                response.read().decode("utf-8")
            )

        answer = result["message"]["content"].strip()

        messages.append({
            "role": "assistant",
            "content": answer
        })

        return answer

    except urllib.error.URLError:

        return (
            "I cannot connect to my AI brain. "
            "Please check that Ollama is running."
        )

    except Exception as error:

        print("AI error:", error)

        return "Sorry, something went wrong while thinking."

# =====================================
# PROCESS COMMAND
# =====================================

def process_command(question):

    if not question:
        speak("I didn't catch that. Please try again.")
        return

    if any(word in question for word in [
        "goodbye",
        "shut down",
        "stop listening",
        "exit"
    ]):

        speak("Goodbye! See you later.")
        raise SystemExit

    app_response = open_application(question)

    if app_response:

        answer = app_response

    elif "time" in question:

        answer = get_current_time()

    elif "date" in question or "day is it" in question:

        answer = get_current_date()

    else:

        answer = ask_ollama(question)

    speak(answer)

# =====================================
# MAIN RUDRA PROGRAM
# =====================================

def main():

    speak("Hello! Rudra is ready.")

    while True:
        wait_for_wake_word()
        time.sleep(1)
        speak("Yes, I am listening!")
        question = listen()
        process_command(question)


if __name__ == "__main__":
    main()