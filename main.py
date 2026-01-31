from face_auth.face_auth import authenticate_face
from speech.speaker import speak
from agent.voice_agent import start_agent
import os

def main():
    # Check if enrollment exists
    enrollment_path = os.path.join(os.path.dirname(__file__), 'web', 'uploads', 'danushka.jpg')
    
    if not os.path.exists(enrollment_path):
        print("--- SYSTEM INITIALIZATION ---")
        print("Please run 'python web/app.py' first to upload your enrollment photo.")
        print("-----------------------------")
        return

    print("Starting Security Check...")
    if authenticate_face():
        speak("Hello Danushka. Access granted.")
        start_agent()
    else:
        speak("Access denied. Face not recognized.")

if __name__ == "__main__":
    main()
