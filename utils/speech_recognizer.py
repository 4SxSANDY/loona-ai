# utils/speech_recognizer.py
import speech_recognition as sr

class SpeechRecognizer:
    def __init__(self, energy_threshold: int = 300):
        self.r = sr.Recognizer()
        self.r.energy_threshold = energy_threshold

    def listen(self, timeout: float = 5, phrase_time_limit: float = 5):
        with sr.Microphone() as source:
            self.r.adjust_for_ambient_noise(source, duration=0.5)
            try:
                audio = self.r.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            except sr.WaitTimeoutError:
                return ""
        try:
            text = self.r.recognize_google(audio)
            return text.lower()
        except sr.UnknownValueError:
            return ""
        except sr.RequestError:
            return None
