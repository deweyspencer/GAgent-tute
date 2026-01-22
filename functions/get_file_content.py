import os
from google.genai import types


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Extract the first 10,000 bytes of text from the requested file. It's location is relative to working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The location of the file to read from, relative the working directory",
            ),
        },
    ),
)


MAX_CHARS = 10000


def get_file_content(working_directory, file_path):
    try:
        abs_wd = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_wd, file_path))

        if os.path.commonpath([abs_wd, target_file]) != abs_wd:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        fd = open(target_file)
        content = fd.read(MAX_CHARS)

        # After reading the first MAX_CHARS...
        if fd.read(1):
            content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content
    except Exception as ex:
        return f'Error: {ex.message}'