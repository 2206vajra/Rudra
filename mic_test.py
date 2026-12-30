
import sounddevice as sd
import speech_recognition as sr

print("Rudra is listening...")
print("Speak something for 5 seconds!")

# Record from your microphone
duration = 5
sample_rate = 16000

audio = sd.rec(
    int(duration * sample_rate),
    samplerate=sample_rate,
    channels=1,
    dtype="int16",
    device=1
)

sd.wait()

print("Recording finished!")
print("Rudra is understanding your voice...")

# Convert recording for speech recognition
recognizer = sr.Recognizer()

audio_data = sr.AudioData(
    audio.tobytes(),
    sample_rate,
    2
)

try:
    text = recognizer.recognize_google(audio_data)
    print("You said:", text)

except sr.UnknownValueError:
    print("Sorry, I could not understand.")

except sr.RequestError as error:
    print("Speech recognition error:", error)
