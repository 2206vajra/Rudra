
import pyttsx3

# Start Rudra's voice engine
engine = pyttsx3.init()

# Set speaking speed
engine.setProperty("rate", 170)

# Rudra speaks
def speak(text):
    print("Rudra:", text)
    engine.say(text)
    engine.runAndWait()

# Start assistant
speak("Hello! I am Rudra.")
speak("Your personal AI assistant is starting.")
speak("How can I help you today?")