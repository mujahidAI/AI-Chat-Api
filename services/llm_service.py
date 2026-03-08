import os
from typing import Generator

from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

from services.prompt_loader import load_prompt

load_dotenv()


class LLMService:
    def __init__(self):
        self.system_prompt = load_prompt("system_prompt.txt")
        self.format_prompt = load_prompt("format_instruction_prompt.txt")
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")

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
        max_tokens: int = 250,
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

    def get_structured_recommendations(
        self,
        message: str,
        num_recommendations: int = 3,
        model_name: str = "llama-3.3-70b-versatile",
        temperature: float = 0.4,
        max_tokens: int = 250,
    ) -> dict:
        from schemas.chat_schema import MovieRecommendationResponse

        llm = self._build_llm(model_name, temperature, max_tokens)

        parser = PydanticOutputParser(pydantic_object=MovieRecommendationResponse)
        format_instructions = (
            parser.get_format_instructions().replace("{", "{{").replace("}", "}}")
        )
        prompt = PromptTemplate(
            template=self.format_prompt,
            input_variables=["message", "num_recommendations"],
            partial_variables={"format_instructions": format_instructions},
        )
        chain = prompt | llm | parser
        result = chain.invoke(
            {"message": message, "num_recommendations": num_recommendations}
        )
        return result.model_dump()

    def chat_with_memory(
        self,
        message: str,
        session_id: str,
        model_name: str = "llama-3.3-70b-versatile",
        temperature: float = 0.7,
        max_tokens: int = 150,
    ) -> str:
        from memory.chat_memory import get_session_history, save_message

        # load history for session
        history = get_session_history(session_id)
        save_message(session_id, "user", message)
        response = self.chat(
            message=message,
            history=history,
            model_name=model_name,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        save_message(session_id, "assistant", response)
        return response
