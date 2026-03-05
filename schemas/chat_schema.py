from pydantic import BaseModel
from typing import Any, Optional


class ChatRequest(BaseModel):
    message: str
    model: Optional[str] = "llama-3.3-70b-versatile"
    temperature: Optional[float] = 0.7
    max_tokens: Optional[int] = 150


class ChatResponse(BaseModel):
    response: str
