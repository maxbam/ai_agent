import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_dir = os.path.join(abs_working_directory, directory)
        target_dir = os.path.normpath(target_dir)
        valid_target_dir =  os.path.commonpath([target_dir, abs_working_directory]) == abs_working_directory
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        elif not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        else:
            #return f'Success: "{directory}" is within the working directory'
            contents = os.listdir(target_dir)
            if directory == '.':
                directory_name = "current"
            else:
                directory_name = f"'{directory}'"
            return_string = [f"Result for {directory_name} directory:"]
            for file in contents:
                file_path = os.path.join(target_dir, file)
                file_size = os.path.getsize(file_path)
                file_is_dir = os.path.isdir(file_path)
                return_string.append(f" - {file}: file_size={file_size} bytes, is_dir={file_is_dir}")
            return "\n".join(return_string)
    except Exception as e:
        return f"Error: {e}"
    
        
