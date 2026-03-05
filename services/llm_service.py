from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()


class LLMService:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")

    def chat(
        self,
        message: str,
        model_name: str = "llama-3.3-70b-versatile",
        temperature: float = 0.7,
        max_tokens: int = 150,
    ) -> str:
        llm = ChatGroq(
            api_key=self.api_key,
            model_name=model_name,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        response = llm.invoke(message)
        return response.content
