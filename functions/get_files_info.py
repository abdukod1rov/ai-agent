import os
from google.genai import types

def get_files_info(working_directory, directory='.'):
    absolute_path = os.path.abspath(working_directory)
    target_path = os.path.abspath(os.path.join(working_directory, directory))

    if not os.path.isdir(target_path):
        return f'Error: "{directory}" is not a directory'

    if not target_path.startswith(absolute_path):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'


    #if not os.path.realpath(directory, absolute_path):
        #return False

    content = ''
    data = []
    try:
        for entry in os.listdir(target_path):
            is_directory = True

            full_path = os.path.join(target_path, entry)

            content_size = os.path.getsize(full_path)

            if os.path.isfile(full_path):
                is_directory = False

            content = f"- {entry}: file_size={content_size}, is_dir={is_directory}"
            data.append(content)
    except Exception as e:
        return f'Error: {e}'

    return '\n'.join(data)
    


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            )
        }
    )

)



schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and return all the content of a file constrained to the working directory." \
    "Truncates if more than 10.000 chars",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The files to read content from, relative to the working directory"
            )
        }
    )
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs python files in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A path of a file",
            )
        }
    )
)

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write content",
            ),
            'content': types.Schema(
                type=types.Type.STRING,
                description="Actual content of a file"
            )
        }
    )
)