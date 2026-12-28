import os
import json
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function

def run_model(client, messages):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions
        )

    return response


def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
      raise RuntimeError("No API key found!")
  
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    for iterations in range(20):
        response = run_model(client=client, messages=messages)
        
        if response.usage is None:
            raise RuntimeError("No response usage information!")
        
        message = response.choices[0].message
        messages.append(message)
        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call=tool_call, verbose=args.verbose)
                if result_message["content"] == "":
                    raise Exception("empty tool call content")
                if args.verbose:
                    print(f"-> {result_message['content']}")
                messages.append(result_message)
        else:
            print("Response: \n" + message.content)
            break
        
    if iterations == 19:
        print("Maximum iterations reached")
        exit(1)

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"No. iterations: {iterations+1}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
    


if __name__ == "__main__":
    main()
