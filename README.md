# 🧠 Loona - AI Voice Assistant (Basic)

##***Overview***
Loona is a **Python-based voice assistant** that listens for the wake word `"loona"` and responds to voice commands.  
It can open/close applications, tell the current time, and play YouTube videos.

##***Features***
- 🎙️ **Wake Word Detection** – Listens continuously for `"loona"`.  
- 🧠 **Voice Commands** – Recognizes voice input and performs actions.  
- 🗂️ **Open/Close Applications** – Chrome, Edge, Notepad, Calculator.  
- 📺 **YouTube Control** – Plays videos from voice commands.  
- 🕐 **Time Query** – Tells the current system time.  
- 🔊 **Text-to-Speech** – Speaks responses aloud.  

python -m venv venv
venv\Scripts\activate


***
Ready-to-run basic Loona (wake word: 'loona').
***

## Quick start
1. Create and activate venv:
   ```powershell
   python -m venv venv
   venv\Scripts\activate
   ```
2. Install deps:
   ```powershell
   pip install -r requirements.txt
   ```
3. Run:
   ```powershell
   python main.py
   ```

## Commands
- Say `loona` to wake the assistant.
- `open chrome`, `close notepad`, `play <song>`, `what is the time`, `exit`.
