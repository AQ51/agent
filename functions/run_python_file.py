import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified file Python file relative to the working directory with optional arguments",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path of the Python file to execute, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": "string",
                    "description": "Optional arguments for the executed Python file",
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    if not valid_target_file:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not file_path.endswith("py"):
        return f'Error: "{file_path}" is not a Python file'
    try:
        command = ["python", target_file]
        if args is not None:
            command.extend(args)
        complete_process = subprocess.run(command, capture_output=True, text=True, timeout=30, check=False)
        lines = []

        if complete_process.returncode != 0:
            lines.append("Process exited with code X")
        if complete_process.stderr is None and complete_process.stdout is None:
            lines.append("No output produced")
        else:
            if complete_process.stdout is not None:
                lines.append(f"STDOUT: {complete_process.stdout}")
            if complete_process.stderr is not None:
                lines.append(f"STDERR: {complete_process.stderr}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"
