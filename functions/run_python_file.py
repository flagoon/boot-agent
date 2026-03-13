import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file at the specified path relative to the working directory and returns its stdout and stderr output.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python (.py) file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of command-line arguments to pass to the Python script",
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        abspath = os.path.abspath(working_directory);
        target_dir = os.path.normpath(os.path.join(abspath, file_path))
        valid_target_dir = os.path.commonpath([abspath, target_dir]) == abspath
        
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if "py" not in list(file_path.split(sep=".")):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_dir]

        if args != None:
            command.extend(args)

        completed_process = subprocess.run(command, text=True, capture_output=True, timeout=30)
        return_code = completed_process.returncode
        stdout = completed_process.stdout
        stderr = completed_process.stderr

        if return_code != 0:
            return f'Process exited with code {return_code}'

        if not stdout and not stderr:
            return "No output produced"

        return f"STDOUT: {stdout}STDERR: {stderr}"
    except Exception as e:
        return "ERROR: something went wrong"
