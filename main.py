import os
import sys
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


def main():
    print("Hello from aiagent!")
    if len(sys.argv) < 2:
        print("No prompt provided")
        sys.exit(1)
    prompt = sys.argv[1]
    messages = [
        types.Content(role="user", parts=[types.Part(text= prompt)]),
    ]
    res = client.models.generate_content(
        model="gemini-2.0-flash-001", 
        contents=messages
    )

    if "--verbose" in sys.argv:
        print(f"User prompt: {prompt}")
        print_tokens(res)

    print(res.text)

def print_tokens(res):
    print(f"Prompt tokens: {res.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {res.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
    main()
