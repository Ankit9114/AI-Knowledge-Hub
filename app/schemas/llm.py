
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    prompt: str = Field(
        min_length=1,
        max_length=10000
    )


class Source(BaseModel):
    title: str
    url: str


class ProviderResult(BaseModel):
    provider: str
    status: str
    answer: str | None = None

    citations: list[Source] = Field(default_factory=list)

    search_used: bool = False

    search_queries: list[str] = Field(default_factory=list)

    search_suggestions: str | None = None

    error: str | None = None

    duration_seconds: float = 0


class ChatResponse(BaseModel):
    results: dict[str, ProviderResult]
