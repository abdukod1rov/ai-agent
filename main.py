import os
from dotenv import load_dotenv
from google import genai
import sys
from google.genai import types
from prompts import system_prompt
from functions.get_files_info import (
    schema_get_files_info, 
    schema_get_file_content,
    schema_run_python_file,
    schema_write_file
    )
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file


load_dotenv()

api_key = os.environ.get('GEMINI_API_KEY')
client = genai.Client(api_key=api_key)

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ],
)


def call_function(function_call_part:types.FunctionCall, verbose=False):
    if verbose:
        print(f"Caling function: {function_call_part.name}({function_call_part.args})")

    print(f" - Calling function: {function_call_part.name}")

    function_name = function_call_part.name



    working_directory = './calculator'

    function_mapping = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file, 
    }

    if function_mapping.get(function_name) is None:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"eror": f"Unknown function: {function_name}"},
                )
            ],
        )

    function_result = function_mapping[function_name](working_directory=working_directory, **function_call_part.args)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )



def main():
    model_name = 'gemini-2.0-flash-001'
    #contents = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

    user_command = sys.argv

    if len(user_command) <= 1:
        print("Prompt not provided")
        sys.exit(1)

    user_prompt = user_command[1]
    is_verbose = user_command[-1] == '--verbose'

    messages = [
        types.Content(role='user', parts=[types.Part(text=user_prompt)]),        
    ]

    print(user_prompt)
    
    is_model_finished = False
    max_loops = 20

    while not is_model_finished and max_loops > 0:
        try:
            response = client.models.generate_content(
                model=model_name, 
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=system_prompt),

                )
    
            response_variants = response.candidates
            if response_variants:
                for candidate in response_variants:
                    messages.append(candidate.content)
            

            functions = response.function_calls

            function_responses = []

            if functions:
                for function_call_part in functions:
                    function_call_result = call_function(function_call_part)
                    if function_call_result.parts[0].function_response.response:
                        function_responses.append(function_call_result.parts[0])
                    else:
                        raise Exception('No response from called function')
                    if is_verbose:
                        print(f"-> {function_call_result.parts[0].function_response.response}")
                    

            else:
                if response.text:
                    print(response.text)
                    is_model_finished = True

            
            messages.append(types.Content(
                role='user',
                parts=function_responses
            ))
            max_loops -= 1
        except Exception as e:
            print(f'Error: {e}')

    
    if len(user_command) > 2 and is_verbose:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == '__main__':
    main()