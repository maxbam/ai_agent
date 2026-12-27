import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Run a specified python file. I needed arguments can be given as a extra argument.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the python file",
                },
                "args": {
                    "type": "list[str]",
                    "description": "list of strings with arguments for the python script",
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_path = os.path.join(abs_working_directory, file_path)
        target_path = os.path.normpath(target_path)
        valid_target_path =  os.path.commonpath([target_path, abs_working_directory]) == abs_working_directory
        if not valid_target_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        elif os.path.isdir(target_path) or not os.path.exists(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        elif os.path.splitext(file_path)[1] != ".py":
            return f'Error: "{file_path}" is not a Python file' 
        else:
            command = ["python", target_path]
            if args is not None:
                command.extend(args)
            proc = subprocess.run(
                args=command,
                capture_output=True,
                text=True,
                timeout=30
            )
            output_string = []
            if proc.returncode != 0:
                output_string.append(f"Process exited with code {proc.returncode}")
            if proc.stdout == "" and proc.stderr == "":
                output_string.append("No ouput produced")
            else:
                output_string.append(f"STDOUT: {proc.stdout}")
                output_string.append(f"STDERR: {proc.stderr}")
            return "\n".join(output_string)
    except Exception as e:
        print(f"Error: executing Python file: {e}")
            
            
            