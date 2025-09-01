import os
import subprocess

from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    full_path = os.path.join(working_directory, file_path)

    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(full_path)

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(abs_file_path):
        return f'Error: File "{file_path}" not found.'

    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    list = ['python', file_path] + args

    try:
        result = subprocess.run(
            ['python', file_path] + args, 
            timeout = 30, 
            stdout = subprocess.PIPE, 
            stderr = subprocess.PIPE, 
            cwd = working_directory
            )

        out = result.stdout.decode('utf-8').strip()
        err = result.stderr.decode('utf-8').strip()
        code = result.returncode

        output_lines = []
        if out:
            output_lines.append(f'STDOUT: {out}')
        if err:
            output_lines.append(f'STDERR: {err}')

        if not output_lines:
            return 'No output produced.'

        final_output = '\n'.join(output_lines)

        if code != 0:
            final_output += f'\nProcess exited with code {code}'

        return final_output

    except Exception as e:
        return f'Error: executing Python file: {e}'

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs specified python file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to run python files from, relative to the working directory. If not provided, say 'No file provided'.",
            ),
        },
    ),
)    