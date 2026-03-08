import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts.system_prompt import system_prompt
from functions.call_function import available_functions, call_function

model_name = 'gemini-2.5-flash'

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def generate_content(messages, args):
    response = client.models.generate_content(
        model=model_name,
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0),
    )
    if args.verbose:
        print("User prompt: {user_prompt}")
        print("Prompt tokens: ", response.usage_metadata.prompt_token_count)
        print("Response tokens: ", response.usage_metadata.candidates_token_count)
    return response

def handle_function_calls(function_calls, args):
    function_responses = []
    for call in function_calls:
        function_call_result = call_function(call)
        if not function_call_result.parts:
            raise Exception("No parts in call result")
        if not function_call_result.parts[0].function_response:
            raise Exception("No response from called function")
        if not function_call_result.parts[0].function_response.response:
            raise Exception("No response from function call")
        function_responses.append(function_call_result.parts[0])
        if args.verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")
    return function_responses