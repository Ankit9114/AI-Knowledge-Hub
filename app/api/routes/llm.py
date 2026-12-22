
import logging

from fastapi import APIRouter, HTTPException

from app.schemas.llm import ChatRequest, ChatResponse
from app.services.llm_comparison_service import (
    generate_single_response
)

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/v1/llm",
    tags=["Gemini"]
)


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    prompt = request.prompt.strip()

    if not prompt:
        raise HTTPException(
            status_code=400,
            detail="Prompt cannot be empty"
        )

    try:
        result = generate_single_response(
            provider="gemini",
            prompt=prompt
        )

        return ChatResponse(
            results={"gemini": result}
        )

    except Exception:
        logger.exception("Unexpected Gemini API error")

        raise HTTPException(
            status_code=500,
            detail="Unable to process Gemini request"
        )
