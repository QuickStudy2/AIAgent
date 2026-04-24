import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Arguments to pass to the Python file",
                items=types.Schema(
                    type=types.Type.STRING
                )
            ),
        },
    ),
)



def run_python_file(working_dir, file_path, args=None):
    abs_working_dir = os.path.abspath(working_dir)
    target_file = os.path.normpath(os.path.join(abs_working_dir, file_path))
    valid_target_file = os.path.commonpath([abs_working_dir, target_file]) == abs_working_dir
    if not valid_target_file:
        return ValueError(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
    if not os.path.isfile(target_file):
        return ValueError(f'Error: "{file_path}" does not exist or is not a regular file')
    if not target_file.endswith(".py"):
        return ValueError(f'Error: "{file_path}" is not a Python file')
    try:
        cmd = ["python", target_file]
        if args:
            cmd.extend(args)
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return f"STDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}"
    except Exception as e:
        return f"Error: {e}"