from typing import Optional

from pydantic import BaseModel, Field


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    message: str
    history: list[Message] = []
    model: Optional[str] = "llama-3.3-70b-versatile"
    temperature: Optional[float] = 0.7
    max_tokens: Optional[int] = 250


class ChatResponse(BaseModel):
    response: str
    model: str


class Movie(BaseModel):
    title: str = Field(description="The title of the movie")
    year: int = Field(description="The year the movie was released")
    genre: str = Field(description="The genre of the movie")
    reason: str = Field(description="why this movie matches user request")
    rating: float = Field(description="IMDb rating out of 10")


class MovieRecommendationResponse(BaseModel):
    recommendations: list[Movie] = Field(description="List of recommended movies")
    total: int = Field(description="Total number of recommended movies")


class MovieRequest(BaseModel):
    message: str
    num_recommendations: int = 3
    model: Optional[str] = "llama-3.3-70b-versatile"
    temperature: Optional[float] = 0.4
    max_tokens: Optional[int] = 250
