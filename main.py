import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function
import sys
def main():
    
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("API key not found")
    func_result_list = []
    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    for _ in range(20):
        content = client.models.generate_content(model="gemini-2.5-flash", contents=messages, config=types.GenerateContentConfig(tools=[available_functions],system_instruction=system_prompt))
        if content.usage_metadata == None:
            raise RuntimeError("Metadata does not exist")
        if content.candidates != None:
            for candidate in content.candidates:
                messages.append(candidate)

        prompt_token = content.usage_metadata.prompt_token_count
        response_token = content.usage_metadata.candidates_token_count
        if args.verbose == True:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {prompt_token}")
            print(f"Response tokens: {response_token}")
        if content.function_calls == None:
            print(f"Response: {content.text}")
            break
        
        for item in content.function_calls:
            #print(f"Calling function: {item.name}({item.args})")
            function_call_result = call_function(item)

            if function_call_result.parts is None:
                raise Exception
            if function_call_result.parts[0].function_response == None:
                raise Exception
            if function_call_result.parts[0].function_response.response == None:
                raise Exception
            func_result_list.append(function_call_result.parts[0])
            if args.verbose == True:
                print(f"-> {function_call_result.parts[0].function_response.response}")
            

        messages.append(types.Content(role="user", parts=func_result_list))
    else:
        sys.exit("Model timed out")
        
        


if __name__ == "__main__":
    main()
