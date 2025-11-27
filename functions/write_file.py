import os

def write_file(working_directory, file_path, content):
    absolute_path = os.path.abspath(working_directory)
    target_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not target_path.startswith(absolute_path):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    directory = os.path.dirname(target_path)

    if not os.path.exists(directory):
        os.makedirs(directory)

    try:
        with open(target_path, 'w') as file:
            char_count = file.write(content)
            if char_count > 0:
                return f'Successfully wrote to "{file_path}" {char_count} characters written'
            
    except Exception as e:
        return f'Error: {e}'
    
    