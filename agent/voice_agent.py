from voice.voice_listener import listen
from speech.speaker import speak
from llm.intent_classifier import classify_intent
from llm.planner import plan_tasks
from llm.tool_registry import get_tool
import time

def start_agent():
    speak("Voice control activated. How can I help you, Danushka?")

    while True:
        user_input = listen()
        if not user_input:
            continue

        # 1. Classify Intent (LLM Brain)
        print(f"Analyzing: {user_input}")
        intent_data = classify_intent(user_input)
        
        # 2. Plan Steps
        steps = plan_tasks(intent_data)
        
        if not steps:
            speak("I heard you, but I'm not sure how to do that yet.")
            continue

        # 3. Execute Steps
        for step in steps:
            tool_name = step.get("tool")
            tool_args = step.get("args", [])
            description = step.get("description", "Executing action")
            
            speak(description)
            
            # Find the actual python function
            tool_func = get_tool(tool_name)
            
            if tool_func:
                try:
                    # Call the function with arguments
                    result = tool_func(*tool_args)
                    # We could use 'result' to feedback into the LLM if needed
                except Exception as e:
                    speak(f"Sorry, I encountered an error: {e}")
            
            # Special handling for stop
            if tool_name == "stop_agent":
                return
