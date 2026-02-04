from pydantic import BaseModel


class ChatRequest(BaseModel):
    """Chat request schema"""
    subject: str
    question: str


class ChatResponse(BaseModel):
    """Chat response schema"""
    subject: str
    question: str
    answer: str
