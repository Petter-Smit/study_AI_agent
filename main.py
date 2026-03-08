import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts.system_prompt import system_prompt
from functions.call_function import available_functions, call_function
from functions.content_generator import generate_content, handle_function_calls

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    for _ in range(20):
        response = generate_content(messages, args)
        if not response.function_calls:
            print(response.text)
            break
        for candidate in response.candidates:
            messages.append(candidate.content)
        function_responses = handle_function_calls(response.function_calls, args)
        messages.append(types.Content(role="user", parts=function_responses))
        if _ == 19:
            sys.exit("No result after all iterations")



if __name__ == "__main__":
    main()
