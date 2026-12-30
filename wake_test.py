import sounddevice as sd
import numpy as np
from scipy.signal import resample_poly
from openwakeword.model import Model

print("Loading detector...")

model = Model(
    wakeword_models=["hey_jarvis"],
    inference_framework="onnx"
)

print("Listening. Say Hey Jarvis!")

try:
    with sd.InputStream(
        samplerate=48000,
channels=2,
dtype="int16",
device=15,
blocksize=3840
    ) as mic:

        while True:
            audio, overflowed = mic.read(3840)

            # Convert stereo to mono
            mono = audio.astype(np.float32).mean(axis=1)

            # Convert 48,000 Hz to 16,000 Hz
            converted = resample_poly(mono, 1, 3)

            # Convert to int16 audio
            converted = converted.astype(np.int16)

            prediction = model.predict(converted)

            score = prediction.get("hey_jarvis", 0)

            print(f"Confidence: {score:.4f}")

            if score > 0.3:
                print("HEY JARVIS DETECTED!")
                model.reset()

except KeyboardInterrupt:
    print("Stopped.")

except Exception as error:
    print("Error:", error)