# commands/time_commands.py
from datetime import datetime

def tell_time() -> str:
    now = datetime.now()
    return now.strftime("It's %I:%M %p")
