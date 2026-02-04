from fastapi import APIRouter, HTTPException
from ..schemas.chat import ChatRequest, ChatResponse
from ..services.ai_service import chat_with_tutor_service

router = APIRouter()


@router.post("/", response_model=ChatResponse)
async def chat_tutor(request: ChatRequest):
    """Chat with the tutor"""
    if not request.question or not request.subject:
        raise HTTPException(
            status_code=400, detail="Missing required fields: question, subject")

    response = chat_with_tutor_service(request.subject, request.question)
    return response
