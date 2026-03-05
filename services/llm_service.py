from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from dotenv import load_dotenv
import os
from typing import Generator
load_dotenv()


class LLMService:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(BASE_DIR, "system_prompt.txt"), "r") as f:
            self.system_prompt = f.read()


    def _build_llm(
        self, model_name: str, temperature: float, max_tokens: int
    ) -> ChatGroq:
        """Creates a ChatGroq instance with given params."""
        return ChatGroq(
            api_key=self.api_key,
            model=model_name,
            temperature=temperature,
            max_tokens=max_tokens,
        )

    def _build_messages(
        self, message: str, history: list[dict[str, str]]
    ) -> list[dict[str, str]]:
        """Builds the message history for the LLM."""
        messages = [
            SystemMessage(content=self.system_prompt),
        ]
        for msg in history:
            if msg["role"] == "user":
                messages.append(HumanMessage(content=msg["content"]))
            else:
                messages.append(AIMessage(content=msg["content"]))
        messages.append(HumanMessage(content=message))
        return messages
        
    def stream(
        self,
        message: str,
        history: list[dict[str, str]] = [],
        model_name: str = "llama-3.3-70b-versatile",
        temperature: float = 0.7,
        max_tokens: int = 150,
    ) -> Generator[str, None, None]:
        llm = self._build_llm(model_name, temperature, max_tokens)
        messages = self._build_messages(message, history)
        response = llm.stream(messages)
        for chunk in response:
            yield chunk.content

    def chat(
        self,
        message: str,
        history: list[dict[str, str]] = [],
        model_name: str = "llama-3.3-70b-versatile",
        temperature: float = 0.7,
        max_tokens: int = 150,
    ) -> str:
        llm = self._build_llm(model_name, temperature, max_tokens)
        messages = self._build_messages(message, history)
        response = llm.invoke(messages)
        return response.content
