import pyautogui
import time

def type_text(text):
    # Give user a moment to focus on the target window
    time.sleep(2)
    pyautogui.write(text, interval=0.05)

def press_key(key):
    pyautogui.press(key)

def hotkey(*args):
    pyautogui.hotkey(*args)

def click():
    pyautogui.click()
