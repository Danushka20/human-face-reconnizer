# Registry mapping tool names to actual python functions

from actions.open_apps import open_app
from actions.file_manager import create_file
from actions.keyboard_mouse import type_text
import sys

def get_tool(tool_name):
    if tool_name == "open_app":
        return open_app
    elif tool_name == "create_file":
        return create_file
    elif tool_name == "type_text":
        return type_text
    elif tool_name == "stop_agent":
        return stop_agent_tool
    return None

def stop_agent_tool():
    print("Agent stopping...")
    sys.exit(0)
