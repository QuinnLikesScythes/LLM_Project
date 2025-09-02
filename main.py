import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python import schema_run_python_file
from functions.write_file_content import schema_write_file
from functions.call_function import call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

messages = [
    types.Content(
        role="user",
        parts=[types.Part(text=sys.argv[1])]
        ),
]

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)

def main():
    if len(sys.argv) > 1:
        for step in range(20):
            try:
                response = client.models.generate_content(
                    model='gemini-2.0-flash-001', 
                    contents=messages,
                    config=types.GenerateContentConfig(
                        tools=[available_functions], system_instruction=system_prompt),
                )

                for candidate in response.candidates:
                    messages.append(candidate.content)

                if not getattr(response, "function_calls", []):
                    if response.text:
                        print(f'\nFinal response:\n{response.text}')
                        return

                calls = getattr(response, "function_calls", [])
                if calls:
                    for function_call_part in calls:
                        function_call_result = call_function(
                            function_call_part,
                            verbose = len(sys.argv) > 2 and sys.argv[2] == "--verbose"
                        )

                        messages.append(function_call_result)

            except Exception as e:
                return f'Error {str(e)}'

        print("No final response after 20 interations")

    else:
        print("No prompt provided")
        sys.exit(1)

if __name__ == "__main__":
    main()