
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv(override=True)

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL")

client = genai.Client(api_key=API_KEY) if API_KEY else None


def generate_gemini_response(prompt: str) -> dict:
    if client is None:
        raise RuntimeError("GEMINI_API_KEY is not configured")

    if not MODEL:
        raise RuntimeError("GEMINI_MODEL is not configured")

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        # config=types.GenerateContentConfig(
        #     tools=[
        #         types.Tool(
        #             google_search=types.GoogleSearch()
        #         )
        #     ]
        # )
        config=types.GenerateContentConfig()
    )

    answer = response.text

    if not answer:
        raise RuntimeError("Gemini returned an empty response")

    citations = []
    search_queries = []
    search_suggestions = None

    if response.candidates:
        metadata = response.candidates[0].grounding_metadata

        if metadata:
            search_queries = metadata.web_search_queries or []

            for chunk in metadata.grounding_chunks or []:
                web_source = getattr(chunk, "web", None)

                if web_source and web_source.uri:
                    source = {
                        "title": web_source.title or web_source.uri,
                        "url": web_source.uri
                    }

                    if source not in citations:
                        citations.append(source)

            if metadata.search_entry_point:
                search_suggestions = (
                    metadata.search_entry_point.rendered_content
                )

    return {
        "answer": answer,
        "citations": citations,
        "search_used": bool(search_queries),
        "search_queries": search_queries,
        "search_suggestions": search_suggestions
    }
