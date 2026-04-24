import os
from google.genai import types

def get_files_info(working_dir, directory="."):
    abs_working_dir = os.path.abspath(working_dir)
    target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
    valid_target_dir = os.path.commonpath([abs_working_dir, target_dir]) == abs_working_dir
    if not valid_target_dir:
        return ValueError(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
    if not valid_target_dir:
        return ValueError(f'Error: "{directory}" is not a directory')
    try:
        res = ""
        for item in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item)
            if os.path.isfile(item_path):
                size = os.path.getsize(item_path)
                res += f"- {item}: {size} bytes, is_dir=False\n"
            if os.path.isdir(item_path):
                size = os.path.getsize(item_path)
                res += f"- {item}: {size} bytes, is_dir=True\n"
        return res
    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)