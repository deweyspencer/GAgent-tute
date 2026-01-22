import os
from google.genai import types


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Persist the content into the provided file path, relative to the working direcotry. Any subdirectories that are part of the file path will be created if they don't already exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File name and directory path where contents should be stored, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content of the file to be created",
            ),
        },
    ),
)


def write_file(working_directory, file_path, content):
    try:
        abs_wd = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_wd, file_path))

        if os.path.commonpath([abs_wd, target_file]) != abs_wd:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(target_file.rsplit("/",1)[0], exist_ok=True)
        fd = open(target_file, mode="w")
        fd.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as ex:
        return f'Error: {ex}'