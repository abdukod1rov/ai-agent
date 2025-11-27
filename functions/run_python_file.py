import os
import subprocess
import sys

def run_python_file(working_directory, file_path, args=[]):
    absolute_path = os.path.abspath(working_directory)
    target_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not target_path.startswith(absolute_path):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(target_path):
        return f'Error: File "{file_path}" not found.'
    
    if not target_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'
    

    try:
        result = subprocess.run(
                    [sys.executable, target_path] + args,
                    timeout=30, 
                    text=True,
                    check=True,
                    capture_output=True) 
    except subprocess.CalledProcessError as e:
        return f'Error running script: {e}'
    except Exception as e:
        return f'Error: {e}'
    if not result.stdout:
        return "No output produced"

    if result.returncode == 0:
        data = f"STDOUT:\n{result.stdout}"
    else:
        data = f"STDERR:7\n{result.stderr}\nProcess exited with code {result.returncode}"
    return data