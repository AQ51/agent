import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI
from typing import Any
from openai.types.chat import ChatCompletionMessageParam

def generate_content(client: OpenAI, messages:  list[ChatCompletionMessageParam]):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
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
        {"role": "user", "content": args.user_prompt},
    ]

    response = generate_content(client, messages)

    usage = response.usage
    if usage is None:
        raise RuntimeError("Response usage property not found. Bad API Request?")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {usage.prompt_tokens}")
        print(f"Response tokens: {usage.completion_tokens}")
    print(f"Response: {response.choices[0].message.content}")


if __name__ == "__main__":
    main()
