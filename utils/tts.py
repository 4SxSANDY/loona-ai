# utils/tts.py
import pyttsx3

def init_tts(rate: int = 160, volume: float = 1.0, voice_name: str | None = None):
    engine = pyttsx3.init()
    engine.setProperty('rate', rate)
    engine.setProperty('volume', volume)

    if voice_name:
        voices = engine.getProperty('voices')
        for v in voices:
            if voice_name.lower() in v.name.lower():
                engine.setProperty('voice', v.id)
                break
    return engine

def speak(engine, text: str, wait: bool = True):
    engine.say(text)
    if wait:
        engine.runAndWait()
