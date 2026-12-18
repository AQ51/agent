import os
import sys
import json
import argparse
from dotenv import load_dotenv
from openai import OpenAI
from typing import Any
from openai.types.chat import ChatCompletionMessageParam
from prompts import system_prompt
from call_function import available_functions, call_function

def generate_content(client: OpenAI, messages:  list[ChatCompletionMessageParam]):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )

    return response

def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("API Key not found.")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    for _ in range(20):
        response = generate_content(client, messages)

        usage = response.usage
        if usage is None:
            raise RuntimeError("Response usage property not found. Bad API Request?")

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {usage.prompt_tokens}")
            print(f"Response tokens: {usage.completion_tokens}")

        message = response.choices[0].message
        messages.append(message)

        if message.tool_calls is not None:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, args.verbose)
                messages.append(result_message)
                if not result_message.get("content"):
                    raise Exception(f"Function call for {tool_call.function.name} resulted in empty content")
                if args.verbose:
                    print(f"-> {result_message['content']}")

        else:
            print(f"Response: {response.choices[0].message.content}")
            content = input("Chat (ENTER to quit): ")
            if content:
                user_prompt = {"role": "user", "content": content}
                messages.append(user_prompt)
                continue
            return
    print("Exceeded maximum iterations without final response.")
    sys.exit(1)

if __name__ == "__main__":
    main()
