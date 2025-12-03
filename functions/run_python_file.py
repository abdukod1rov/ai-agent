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
                    check=False,
                    capture_output=True) 
    except subprocess.TimeoutExpired as e:
        return f'Error: Script execution timed out after 30 seconds'
    except Exception as e:
        return f'Error: {e}'
    
    output_parts = []
    if result.stdout:
        output_parts.append(f"STDOUT:\n{result.stdout}")
    if result.stderr:
        output_parts.append(f"STDERR:\n{result.stderr}")
    
    if not output_parts:
        return "No output produced"
    
    data = "\n".join(output_parts)
    if result.returncode != 0:
        data += f"\n\nProcess exited with code {result.returncode}"
    
    return data