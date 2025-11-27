import os
from dotenv import load_dotenv
from google import genai
import sys
from google.genai import types


load_dotenv()

api_key = os.environ.get('GEMINI_API_KEY')
client = genai.Client(api_key=api_key)


def main():
    model_name = 'gemini-2.0-flash-001'
    #contents = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

    user_command = sys.argv

    if len(user_command) <= 1:
        print("Prompt not provided")
        sys.exit(1)

    user_prompt = user_command[1]

    messages = [
        types.Content(role='user', parts=[types.Part(text=user_prompt)]),        
    ]

    print(user_prompt)

    content = client.models.generate_content(model=model_name, contents=messages)
    print(content.text)
    
    if len(user_command) > 2 and user_command[-1] == '--verbose':
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {content.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {content.usage_metadata.candidates_token_count}")


if __name__ == '__main__':
    main()