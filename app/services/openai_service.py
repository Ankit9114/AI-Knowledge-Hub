import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("OPENAI_MODEL", "gpt-6-luna")

client = OpenAI(api_key=api_key) if api_key else None


def generate_openai_response(prompt: str) -> str:
    if client is None:
        raise RuntimeError("OPENAI_API_KEY is not configured")

    response = client.responses.create(
        model=model,
        input=prompt
    )

    if not response.output_text:
        raise RuntimeError("OpenAI returned an empty response")

    return response.output_text