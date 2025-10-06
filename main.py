# main.py - entry point for Loona (basic ready-to-run)
from utils.tts import init_tts, speak
from utils.speech_recognizer import SpeechRecognizer
from commands.system_commands import open_app, close_app
from commands.youtube_player import play_on_youtube
from commands.time_commands import tell_time
import time
import sys

def handle_command(engine, recognizer, cmd_text: str):
    if cmd_text is None:
        speak(engine, "I couldn't reach the speech service. Check your internet connection.")
        return

    text = cmd_text.lower()
    print('Command received:', text)

    if text.startswith('open'):
        app = text.replace('open', '', 1).strip()
        response = open_app(app)
        speak(engine, response)
        return

    if text.startswith('close') or 'kill' in text or 'stop' in text:
        app = text.replace('close', '').replace('kill', '').replace('stop', '').strip()
        response = close_app(app)
        speak(engine, response)
        return

    if text.startswith('play'):
        q = text.replace('play', '', 1).replace('on youtube', '').strip()
        if not q:
            speak(engine, 'What should I play?')
            q = recognizer.listen(phrase_time_limit=6)
            if not q:
                speak(engine, 'Okay, nevermind.')
                return
        speak(engine, f'Playing {q} on YouTube')
        play_on_youtube(q)
        return

    if 'time' in text:
        speak(engine, tell_time())
        return

    if 'how are you' in text or 'how are you doing' in text:
        speak(engine, 'I am Loona — ready to help!')
        return

    if 'exit' in text or 'quit' in text or 'goodbye' in text:
        speak(engine, 'Goodbye!')
        sys.exit(0)

    speak(engine, "Sorry, I don't understand that command yet.")

def main():
    engine = init_tts()
    recognizer = SpeechRecognizer()

    speak(engine, 'Loona is up and listening for the wake word. Say "loona" to wake me.')

    try:
        while True:
            print('Listening for wake word... (say "loona")')
            heard = recognizer.listen(timeout=8, phrase_time_limit=5)
            if heard is None:
                print('Speech service error (maybe offline).')
                time.sleep(1)
                continue

            if 'loona' in heard:
                print('Wake word detected!')
                speak(engine, 'Yes?')
                cmd = recognizer.listen(timeout=6, phrase_time_limit=8)
                if cmd is None:
                    speak(engine, 'I could not reach the speech service. Try again later.')
                    continue
                if cmd == '':
                    speak(engine, "I didn't catch that. Say the command again.")
                    continue
                handle_command(engine, recognizer, cmd)

            time.sleep(0.2)

    except KeyboardInterrupt:
        speak(engine, 'Shutting down. Bye!')
        print('\nExiting...')

if __name__ == '__main__':
    main()
