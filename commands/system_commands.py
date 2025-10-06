# commands/system_commands.py
import platform
import subprocess
import webbrowser

def open_app(app_name: str) -> str:
    app = app_name.lower().strip()
    system = platform.system()

    if 'chrome' in app or 'browser' in app:
        try:
            webbrowser.open('https://www.google.com')
        except Exception:
            pass
        return 'Opened the browser.'

    if 'edge' in app:
        try:
            if system == 'Windows':
                subprocess.Popen(['start', 'msedge'], shell=True)
            else:
                webbrowser.open('https://www.bing.com')
        except Exception:
            webbrowser.open('https://www.bing.com')
        return 'Opened Edge.'

    if 'notepad' in app or 'editor' in app:
        if system == 'Windows':
            subprocess.Popen(['notepad'])
        elif system == 'Linux':
            subprocess.Popen(['gedit'])
        return 'Opened text editor.'

    if 'calculator' in app or 'calc' in app:
        if system == 'Windows':
            subprocess.Popen(['calc'])
        elif system == 'Linux':
            subprocess.Popen(['gnome-calculator'])
        return 'Opened calculator.'

    return f"Sorry — I don't have a routine to open '{app_name}' yet."

def close_app(app_name: str) -> str:
    app = app_name.lower().strip()
    system = platform.system()

    if system == 'Windows':
        mapping = {
            'chrome': 'chrome.exe',
            'edge': 'msedge.exe',
            'notepad': 'notepad.exe',
            'calculator': 'Calculator.exe',
            'calc': 'Calculator.exe',
        }
        proc = mapping.get(app)
        if proc:
            subprocess.call(['taskkill', '/F', '/IM', proc], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return f'Closed {app_name}.'
        return f"I couldn't locate a process mapping for '{app_name}'."
    else:
        try:
            subprocess.call(['pkill', '-f', app_name])
            return f'Attempted to close {app_name} (pkill used).'
        except Exception as e:
            return f'Failed to close {app_name}: {e}'
