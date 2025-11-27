import os

MAX_CHARS = 10000


def get_file_content(working_directory, file_path):
    absolute_path = os.path.abspath(working_directory)
    target_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not target_path.startswith(absolute_path):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_path):
        return f'Error: File not found or is not a regular file: {file_path}'
    

    try:
        with open(target_path, "r") as f:
            content = f.read()
            if len(content) > MAX_CHARS:
                content = f'{content[:MAX_CHARS]} [...File "{file_path}" truncated at 10000 characters]'
    except Exception as e:
        return f'Error: {e}'
    
    return content
    

