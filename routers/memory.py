from fastapi import APIRouter, HTTPException

from memory.chat_memory import clear_session, get_all_sessions, get_session_history
from schemas.chat_schema import (
    MemoryChatRequest,
    MemoryChatResponse,
    SessionInfo,
    Message,
)
from services.llm_service import LLMService

router = APIRouter(prefix="/chat/memory", tags=["Memory Chat"])

llm_service = LLMService()


@router.post("/", response_model=MemoryChatResponse)
async def chat_with_memory(request: MemoryChatRequest):
    try:
        response = llm_service.chat_with_memory(
            message=request.message,
            session_id=request.session_id,
            model_name=request.model,
            temperature=request.temperature,
            max_tokens=request.max_tokens,
        )
        return MemoryChatResponse(
            session_id=request.session_id,
            response=response,
            model=request.model,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{session_id}", response_model=SessionInfo)
async def get_session(session_id: str):
    """Returns full history for a session."""
    try:
        history = get_session_history(session_id)
        return SessionInfo(
            session_id=session_id,
            message_count=len(history),
            history=[Message(**msg) for msg in history],
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{session_id}")
async def delete_session(session_id: str):
    """Clears all history for a session."""
    try:
        clear_session(session_id)
        return {"message": f"Session {session_id} cleared successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/")
async def list_sessions():
    """Returns all active session IDs."""
    try:
        sessions = get_all_sessions()
        return {"sessions": sessions, "total": len(sessions)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
