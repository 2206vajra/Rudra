# Rudra — Personal AI Voice Assistant



**Rudra** is a personal, voice-activated AI assistant built with Python, Ollama and OpenWakeWord. It runs locally on Windows and allows users to interact with their computer using natural voice commands.



Rudra listens for a custom wake phrase, responds verbally, and can perform useful desktop tasks.



## Features


- **Custom wake-word detection:** Activate Rudra by saying "Hello Rudra" or "Morning Rudra".
- **Voice interaction:** Listen to spoken commands and respond using text-to-speech.
- **Local AI:** Uses Ollama with the Llama 3.2 1B model to answer questions.
- **Application launching:** Open Notepad, Calculator and Google Chrome.
- **Browser shortcuts:** Open Google and YouTube.
- **Voice typing:** Dictate text directly into Notepad.
- **Date and time:** Ask Rudra for the current date or time.
- **Standby mode:** Return to listening for the wake phrase after completing a command.


## Screenshots

### 1. Rudra Startup

![Rudra Startup](docs/images/rudra-startup.png)

### 2. Wake-Word Detection

![Wake-Word Detection](docs/images/rudra-wake-word.png)

### 3. Voice Typing in Notepad

![Voice Typing in Notepad](docs/images/rudra-notepad.png)

## Requirements

- Windows 10 or Windows 11
- Python 3.12
- Ollama
- A working microphone and speakers
- Internet connection for initial software and model downloads

## Installation




=======
### 1. Rudra Startup

![Rudra Startup](docs/images/rudra-startup.png)

### 2. Wake-Word Detection

![Wake-Word Detection](docs/images/rudra-wake-word.png)

### 3. Voice Typing in Notepad

![Voice Typing in Notepad](docs/images/rudra-notepad.png)



## Requirements



- Windows 10 or Windows 11

- Python 3.12

- Ollama

- A working microphone and speakers

- Internet connection for initial software and model downloads



## Installation



>>>>>>> d959bc0 (Add Rudra screenshots to README)
### 1. Clone the repository



```bash

git clone https://github.com/2206vajra/Rudra.git

cd Rudra

```



### 2. Create a Python virtual environment



```bash

py -3.12 -m venv .venv

```



Activate it:



```bash

.venv\Scripts\activate

```



### 3. Install Python dependencies



```bash

python -m pip install --upgrade pip

pip install numpy sounddevice SpeechRecognition pyttsx3 pyautogui openwakeword

```



### 4. Install Ollama



Download and install Ollama:



https://ollama.com/download



Download the model used by Rudra:



```bash

ollama pull llama3.2:1b

```



Make sure Ollama is running before starting Rudra.



### 5. Start Rudra



The custom wake-word model is included in the repository as:



`rudra_wake_word.onnx`



Start the assistant:



```bash

python voice_assistant.py

```



Rudra will announce that it is ready and begin listening for its wake phrase.



## Example Voice Commands



First say **Hello Rudra** or **Morning Rudra**.



Then try these commands:



| Say this | Rudra does this |

|---|---|

| Open Notepad | Opens Notepad |

| Open Calculator | Opens Calculator |

| Open Google | Opens Google in your browser |

| Open YouTube | Opens YouTube |

| Open Chrome | Opens Google Chrome |

| What time is it? | Announces the current time |

| What is today's date? | Announces the current date |

| Open Notepad and write good morning | Opens Notepad and types the message |

| Open Notepad and enter today's date | Opens Notepad and types the date |

| Ask a question | Uses the local Ollama model to respond |



## Project Structure



```text

Rudra/
│
├── voice_assistant.py
├── Rudra.py
├── mic_test.py
├── wake_test.py
├── rudra_wake_word.onnx
├── .gitignore
└── README.md
```



## Technology Stack



- Python — application logic

- Ollama — local AI inference

- Llama 3.2 1B — language model

- OpenWakeWord — wake-word detection

- SoundDevice — microphone audio input

- SpeechRecognition — speech recognition

- pyttsx3 — text-to-speech

- PyAutoGUI — keyboard and desktop automation



## Current Development



Rudra is an evolving personal AI assistant.



Future improvements may include:



- Improved speech recognition

- More natural voice interaction

- Better computer automation

- Persistent conversational memory

- Additional wake-word improvements

- More desktop productivity features



## Contributing



Suggestions, bug reports and contributions are welcome.



Please open an issue or submit a pull request through GitHub.



## Repository



https://github.com/2206vajra/Rudra



---



**Built with Python and a passion for personal AI assistants.**

