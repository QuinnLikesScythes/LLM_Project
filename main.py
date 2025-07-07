import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

messages = [
    types.Content(role="user", parts=[types.Part(text=sys.argv[1])]),
]

def main():
    if len(sys.argv) > 1:
        response = client.models.generate_content(
            model='gemini-2.0-flash-001', 
            contents=messages
        )
        print(response.text)

        if len(sys.argv) > 2 and sys.argv[2] == "--verbose":
            print(
                f"User prompt: {sys.argv[1]}\nPrompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}"
            )

    else:
        print("No prompt provided")
        sys.exit(1)

if __name__ == "__main__":
    main()