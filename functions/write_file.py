import os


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