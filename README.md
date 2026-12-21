# 🤖 Jarvis-AI-Assistant

Jarvis is an AI voice assistant inspired by the **Iron Man** Marvel movies.

It can perform basic tasks based on voice commands.

> 🚧 This project is currently in its early development stage. I'm continuously working to improve it and add new features.

---
Operating System Compatibility & Setup

Currently, Jarvis is configured for Windows using PowerShell and the Windows "System.Speech" engine.

However, contributors using macOS and Linux can also run the project by making a small change to the text-to-speech implementation.

🍎 For macOS Users

1. Install the required libraries:

pip install SpeechRecognition pyttsx3 pyaudio

2. Replace the existing Windows "speak()" function with:

import pyttsx3

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

3. Run the project:

python jarvis.py

🐧 For Linux Users (Ubuntu/Debian)

1. Install the required system dependencies:

sudo apt update
sudo apt install espeak-ng portaudio19-dev python3-pyaudio

2. Install the Python libraries:

pip install SpeechRecognition pyttsx3

3. Replace the existing Windows "speak()" function with:

import pyttsx3

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

4. Run the project:

python jarvis.py


## 💻 How to Run on Your System

To run Jarvis on your system, you first need to install Python.

This project is developed using **Python 3.13**.

### 🪟 Windows
```bash
winget install Python.Python.3.13
```

### 🍎 macOS
```bash
brew install python@3.13
```

### 🐧 Ubuntu / Linux
```bash
sudo apt install python3.13
```

---

## 📦 Install Required Libraries

To run this project, install the following libraries:

```bash
pip install SpeechRecognition
pip install PyAudio
```

The other modules, `webbrowser` and `subprocess`, are built into Python, so you don't need to install them separately.

**Note:** The `music` module is a user-defined module included in this project.

> 🎉 Congratulations! You've successfully installed all the required libraries. 📦✅

🚀 You can now run your code!

```bash
py -3.13 main.py
```

---

## 🛠️ PyAudio Installation Troubleshooting

If you encounter any problems while installing **PyAudio**, particularly when the installation fails during wheel building, follow the instructions for your operating system.

### 🪟 Windows

**Step 1: Upgrade pip and build tools**

```bash
python -m pip install --upgrade pip setuptools wheel
```

**Step 2: Install PyAudio**

```bash
pip install PyAudio
```

**Step 3: If the installation still fails**

Try using pipwin:

```bash
pip install pipwin
pipwin install pyaudio
```

### 🍎 macOS

**Step 1: Install PortAudio using Homebrew**

```bash
brew install portaudio
```

**Step 2: Upgrade pip**

```bash
python3 -m pip install --upgrade pip setuptools wheel
```

**Step 3: Install PyAudio**

```bash
python3 -m pip install pyaudio
```

### 🐧 Linux / Ubuntu

**Step 1: Update package lists**

```bash
sudo apt update
```

**Step 2: Install PortAudio development libraries**

```bash
sudo apt install portaudio19-dev python3-pyaudio python3-dev
```

**Step 3: Install PyAudio using pip (if needed)**

```bash
python3 -m pip install --upgrade pip setuptools wheel
python3 -m pip install pyaudio
```

### ✅ Verify PyAudio Installation

After installation, run the following command:

```bash
python -c "import pyaudio; print('PyAudio installed successfully!')"
```

If you see the success message, PyAudio has been installed correctly.

---

## 🎵 Available Music Library

I've added three songs to Jarvis's music library:

| Keyword | Music / Movie |
|---|---|
| `om` | Om (Telugu Movie) |
| `deva` | Brahmastra Movie |
| `perfect` | Perfect – Ed Sheeran |

### 🎧 How to Play Music

Simply say:

- **"Jarvis, play om"**
- **"Jarvis, play deva"**
- **"Jarvis, play perfect"**

You can add more songs to the music library!

Jarvis will automatically open the corresponding YouTube link in your browser. 🚀

---
🤝 A Note to Contributors

Jarvis is currently developed and tested on Windows. However, I would love to see it working on macOS and Linux as well!

If you're using macOS or Linux, feel free to try running the project using the instructions above.

If you encounter any issues, find bugs, or have ideas to improve cross-platform compatibility, your feedback and contributions are always welcome.

I'm still learning and improving this project, so every suggestion and contribution helps me make Jarvis better.

Let's build something awesome together! 🚀

Thank you, and happy coding! 💻

> 💻 Thank you, and happy coding!
