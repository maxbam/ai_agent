import os
from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_path = os.path.join(abs_working_directory, file_path)
        target_path = os.path.normpath(target_path)
        valid_target_path =  os.path.commonpath([target_path, abs_working_directory]) == abs_working_directory
        if not valid_target_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        else:
            with open(target_path, "r") as f:
                content = f.read(MAX_CHARS)
                if f.read(1):
                    content += f'[...File "{target_path}" truncated at {MAX_CHARS} characters]' 
            return content
    except Exception as e: 
        return f"Error: {e}"    