from fastapi import APIRouter, HTTPException
from schemas.chat_schema import ChatRequest, ChatResponse
from services.llm_service import LLMService
from fastapi.responses import StreamingResponse
router = APIRouter(prefix="/chat",tags=["Chat"])

llm_service = LLMService()


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        response = llm_service.chat(
            request.message,
            history=[msg.model_dump() for msg in request.history],
            model_name=request.model,
            temperature=request.temperature,
            max_tokens=request.max_tokens,
        )
        return ChatResponse(response=response, model=request.model)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/stream")
async def stream_response(request: ChatRequest):
    try:
        generator = llm_service.stream(
            message=request.message,
            history=[msg.model_dump() for msg in request.history],
            model_name=request.model,
            temperature=request.temperature,
            max_tokens=request.max_tokens,
        )
        return StreamingResponse(generator, media_type="text/plain")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
