# Simulating an LLM intent classifier (Replace with real API call later)
# Returns: { "intent": "string", "parameters": { "key": "value" }, "confidence": float }

def classify_intent(text):
    text = text.lower()
    
    # Intent: Open App
    if "open" in text:
        app_name = text.replace("open", "").strip()
        return {
            "intent": "open_app",
            "parameters": { "app_name": app_name },
            "confidence": 0.9
        }
        
    # Intent: Create File
    elif "create" in text and ("file" in text or ".py" in text or ".txt" in text):
        # Very basic extraction for now
        words = text.split()
        filename = "untitled.txt"
        for word in words:
            if "." in word:
                filename = word
        return {
            "intent": "create_file",
            "parameters": { "filename": filename, "content": "" },
            "confidence": 0.8
        }
    
    # Intent: Stop
    elif "stop" in text or "exit" in text:
        return {
            "intent": "stop_agent",
            "parameters": {},
            "confidence": 0.95
        }
        
    # Intent: Type text
    elif "type" in text:
        content = text.replace("type", "").strip()
        return {
            "intent": "type_text",
            "parameters": { "text": content },
            "confidence": 0.9
        }

    # Intent: Unknown
    return {
        "intent": "unknown",
        "parameters": {},
        "confidence": 0.1
    }
