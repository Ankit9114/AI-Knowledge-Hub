
import logging
import os

import httpx
from dotenv import load_dotenv

load_dotenv(override=True)

logger = logging.getLogger(__name__)

SEARXNG_URL = os.getenv(
    "SEARXNG_URL",
    "http://localhost:8080"
)


def search_web(query: str, max_results: int = 5) -> list[dict]:
    """
    Search the web using our local SearXNG instance.
    """

    try:
        response = httpx.get(
            f"{SEARXNG_URL}/search",
            params={
                "q": query,
                "format": "json",
                "language": "en",
                "safesearch": 1,
            },
            timeout=20.0,
        )

        response.raise_for_status()

        data = response.json()

        results = []

        for item in data.get("results", [])[:max_results]:
            url = item.get("url")
            title = item.get("title")
            content = item.get("content", "")

            if not url or not title:
                continue

            if not url.startswith(("http://", "https://")):
                continue

            results.append({
                "title": title,
                "url": url,
                "content": content,
            })

        return results

    except httpx.HTTPError:
        logger.exception("SearXNG HTTP request failed")
        return []

    except (ValueError, TypeError):
        logger.exception("Invalid SearXNG response")
        return []
