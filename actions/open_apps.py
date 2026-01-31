import subprocess
import os

def open_app(app_name):
    try:
        if "code" in app_name:
            subprocess.Popen("code", shell=True)
        elif "word" in app_name:
            subprocess.Popen("start winword", shell=True)
        elif "excel" in app_name:
            subprocess.Popen("start excel", shell=True)
        elif "chrome" in app_name:
            subprocess.Popen("start chrome", shell=True)
        elif "notepad" in app_name:
            subprocess.Popen("notepad.exe")
        else:
            # Try running as a general command
            subprocess.Popen(app_name, shell=True)
        return True
    except Exception as e:
        print(f"Error opening app: {e}")
        return False
