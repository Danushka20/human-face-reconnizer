import os

def create_file(file_name, content=""):
    try:
        with open(file_name, 'w') as f:
            f.write(content)
        return True
    except Exception as e:
        print(f"Error creating file: {e}")
        return False

def list_files(directory="."):
    return os.listdir(directory)
