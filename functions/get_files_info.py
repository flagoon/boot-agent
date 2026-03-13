import os
from google.genai import types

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

def get_dir_details(target_dir, item):
    path = os.path.join(target_dir, item)
    return f"- {item}: file_size={os.path.getsize(path)} is_dir={os.path.isdir(path)}"

def get_files_info(working_directory, directory="."):
    try:
        abspath = os.path.abspath(working_directory);
        target_dir = os.path.normpath(os.path.join(abspath, directory))

        valid_target_dir = os.path.commonpath([abspath, target_dir]) == abspath

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        list_dir = os.listdir(target_dir)

        dir_details = map(lambda param: get_dir_details(target_dir, param), list_dir)
        response = "\n".join(dir_details)

        return response

    except Exception as e:
        return "Error: something went wrong"

