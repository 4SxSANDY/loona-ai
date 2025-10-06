# commands/youtube_player.py
import pywhatkit as pwk

def play_on_youtube(query: str) -> bool:
    try:
        pwk.playonyt(query)
        return True
    except Exception:
        return False
