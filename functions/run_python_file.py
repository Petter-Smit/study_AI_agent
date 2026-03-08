import os
import argparse
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file in a specified file relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to run python code from, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Arguments for the function to execute",
                items=types.Schema(
                    type=types.Type.STRING
                ),
            )
        },
        required=["file_path"]
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file]
        if args:
            if isinstance(args, list):
                command.extend(args)
            else:
                command.append(str(args))
        result = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)
        output_string = ""
        if result.returncode != 0:
            output_string += f"Process exited with code {result.returncode}"
        if not result.stdout and not result.stderr:
            output_string += "No output produced"
        else:
            if result.stdout:
                output_string += f"STDOUT: {result.stdout}"
            if result.stderr:
                output_string += f"STDERR: {result.stderr}"
        return output_string

    except Exception as e:
        return f"Error: executing Python file: {e}"