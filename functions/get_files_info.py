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


def get_files_info(working_directory, directory="."):
    try:
        abs_wd = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_wd, directory))

        if os.path.commonpath([abs_wd, target_dir]) != abs_wd:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        contents = ""
        for file in os.listdir(target_dir):
            tf = os.path.join(target_dir, file)
            fid = os.path.isdir(tf)
            fsz = os.path.getsize(tf)
            contents += f' - {file}: file_size={fsz} bytes, is_dir={fid}\n'
        return contents
    except Exception as ex:
        return f'Error:{ex.message}'