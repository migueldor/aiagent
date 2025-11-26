import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(working_directory, file_path))
    if not target_file.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(target_file):
        return f'Error: File "{file_path}" not found.'
    if not target_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        cmd = ["python", target_file] + args
        completed = subprocess.run(cmd,
        cwd= working_directory,
        capture_output=True,
        text=True,
        timeout=30,
        )
        out = completed.stdout
        err = completed.stderr
        code = completed.returncode
        completed_str = f'STDOUT: {out}, STDERR: {err}'
        if len(out.strip()) == 0 and len(err.strip()) == 0:
            completed_str = "No output produced."
        if code != 0:
            completed_str += f', Process exited with code {code}'
        return completed_str
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="This function runs a .py file as a subprocess on the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the .py file which will be runned by the function",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of command line arguments to pass to the Python file.",
                items=types.Schema(
                type=types.Type.STRING,
                description="Single argument string.",
                ),
            ),
        },
        required = ["file_path"],
    ),
)
    
#print(run_python_file("calculator2", "winds_of_winter.txt"))