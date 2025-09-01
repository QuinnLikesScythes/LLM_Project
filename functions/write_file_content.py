import os

from google.genai import types

def write_file(working_directory, file_path, content):
    full_path = os.path.join(working_directory, file_path)

    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(full_path)

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    try:
        parent_dir = os.path.dirname(abs_file_path)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)

        with open(abs_file_path, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error {str(e)}'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes files in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to write in, relative to the working directory. If not provided, say 'No file to write'.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Exact text content to write to the file."
            )
        },
        required=["file_path", "content"],
    ),
)