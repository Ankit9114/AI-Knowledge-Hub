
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


def search_images(query: str, max_results: int = 20) -> list[dict]:
    """
    Search images using the local SearXNG instance.
    """

    if not query or not query.strip():
        raise ValueError("Image search query cannot be empty")

    max_results = max(1, min(max_results, 50))

    try:
        response = httpx.get(
            f"{SEARXNG_URL}/search",
            params={
                "q": query.strip(),
                "categories": "images",
                "format": "json",
                "safesearch": 1,
            },
            timeout=30.0,
        )

        response.raise_for_status()
        data = response.json()

        images = []

        for item in data.get("results", []):
            image_url = item.get("img_src")
            thumbnail_url = item.get("thumbnail_src")
            page_url = item.get("url")

            if not image_url or not page_url:
                continue

            if not image_url.startswith(("http://", "https://")):
                continue

            if not page_url.startswith(("http://", "https://")):
                continue

            images.append({
                "title": item.get("title") or "Untitled image",
                "image_url": image_url,
                "thumbnail_url": thumbnail_url or image_url,
                "source_url": page_url,
                "resolution": item.get("resolution"),
                "engine": item.get("engine"),
            })

            if len(images) >= max_results:
                break

        return images

    except httpx.HTTPError:
        logger.exception("SearXNG image search failed")
        raise RuntimeError("Unable to connect to image search service")

    except ValueError:
        logger.exception("Invalid image search response")
        raise RuntimeError("Invalid response from image search service")
