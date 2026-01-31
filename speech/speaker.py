import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty('voices')
# You can try changing the index [0] to [1] for a female voice
engine.setProperty('voice', voices[0].id) 

def speak(text):
    print(f"AI: {text}")
    engine.say(text)
    engine.runAndWait()
