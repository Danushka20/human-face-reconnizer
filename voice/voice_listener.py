import speech_recognition as sr
import sys

# Try importing sounddevice as fallback
try:
    import sounddevice as sd
    import numpy as np
except ImportError:
    sd = None

def listen():
    r = sr.Recognizer()
    audio = None

    # Method 1: Try PyAudio (Standard)
    try:
        with sr.Microphone() as source:
            print("Listening (PyAudio)...")
            r.pause_threshold = 1
            r.adjust_for_ambient_noise(source, duration=1)
            audio = r.listen(source)
    except (OSError, AttributeError): # Catch PyAudio not found or OS mic error
        # Method 2: Fallback to SoundDevice
        if sd is not None:
            print("PyAudio failed. Listening with sounddevice (5s fixed limit)...")
            try:
                fs = 44100  # Sample rate
                seconds = 5  # Duration of recording
                
                # Record audio as integer 16-bit
                print("  -> Speak now...")
                recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1, dtype='int16')
                sd.wait()  # Wait until recording is finished
                print("  -> Processing...")
                
                # Convert to raw bytes and create AudioData for SpeechRecognition
                # AudioData(frame_data, sample_rate, sample_width)
                audio = sr.AudioData(recording.tobytes(), fs, 2)
            except Exception as ex:
                print(f"SoundDevice error: {ex}")
        else:
            print("Microphone access failed and 'sounddevice' is not installed.")
    
    if audio:
        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language='en-in')
            print(f"User said: {query}\n")
            return query.lower()
        except sr.UnknownValueError:
            print("Could not understand audio.")
            return ""
        except sr.RequestError:
            print("Network error with Google Speech API.")
            return ""
    
    # Method 3: Text Input Fallback
    print("\n--- MICROPHONE ERROR ---")
    print("Could not access microphone.")
    print("Type your command below:")
    query = input("Danushka > ")
    return query.lower()
