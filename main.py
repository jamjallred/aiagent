import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

def main():
    verbose = False
    if len(sys.argv) == 1:
        print("error: no input argument found")
        os._exit(1)
    user_prompt = sys.argv[1]
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)])
    ]

    if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
        verbose = True


    response = client.models.generate_content(
        model="gemini-2.0-flash-001", 
        contents=messages,
    )
    if verbose:
        print(f"User prompt: {user_prompt}")
    print(response.text)
    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
