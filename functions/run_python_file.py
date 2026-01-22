import os
import subprocess
from google.genai import types


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute the python file using optionally provided arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Python file to execute, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Runtime argument"
                ),
                description="Arguments to pass to the python file beging run",
            ),
        },
    ),
)


def run_python_file(working_directory, file_path, args=None):
    try:
        abs_wd = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_wd, file_path))

        if os.path.commonpath([abs_wd, target_file]) != abs_wd:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if target_file.rsplit('.',1)[1] != "py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]

        if args != None:
            for arg in args:
                command.append(arg)

        print(command)

        results = ""
        comp_proc = subprocess.run(command, capture_output=True, text=True, timeout=30, cwd=abs_wd)
        if comp_proc.returncode != 0:
            results += f"Process exited with code {comp_proc.returncode}\n"
        if comp_proc.stdout == "" and comp_proc.stderr == "":
            results += f"No output produced\n"
        results += f"STDOUT:{comp_proc.stdout}\n"
        results += f"STDERR:{comp_proc.stderr}\n"
        return results

    except Exception as ex:
        return f"Error: executing Python file: {ex}"
