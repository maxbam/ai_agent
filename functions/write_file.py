import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write content to a specified file.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to write.",
                },
                "content": {
                    "type": "string",
                    "description": "Content to write into the file.",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_path = os.path.join(abs_working_directory, file_path)
        target_path = os.path.normpath(target_path)
        valid_target_path =  os.path.commonpath([target_path, abs_working_directory]) == abs_working_directory
        if not valid_target_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        elif os.path.isdir(file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        else:
            if not os.path.exists(os.path.split(target_path)[0]):
                os.makedirs(os.path.split(target_path)[0], exist_ok=True)
            with open(target_path, "w") as f:
                f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e: 
        return f"Error: {e}"        