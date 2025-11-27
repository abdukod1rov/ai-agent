import os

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
    

