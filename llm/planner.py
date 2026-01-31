# Simulating a Planner that converts Intent -> Steps
# Replace with real LLM planner later

def plan_tasks(intent_data):
    intent = intent_data.get("intent")
    params = intent_data.get("parameters", {})
    
    steps = []
    
    if intent == "open_app":
        app = params.get("app_name", "app")
        steps.append({
            "tool": "open_app",
            "args": [app],
            "description": f"Opening {app}"
        })
        
    elif intent == "create_file":
        filename = params.get("filename")
        steps.append({
            "tool": "create_file",
            "args": [filename, "# Created by AI Agent"],
            "description": f"Creating file {filename}"
        })
        # Often after creating a file, we might want to open it, but sticking to basics for now.
        
    elif intent == "type_text":
        text = params.get("text")
        steps.append({
            "tool": "type_text",
            "args": [text],
            "description": f"Typing text: {text}"
        })
        
    elif intent == "stop_agent":
        steps.append({
            "tool": "stop_agent",
            "args": [],
            "description": "Stopping the agent"
        })
        
    return steps
