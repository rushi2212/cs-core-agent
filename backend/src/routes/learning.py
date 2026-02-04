from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from ..tools.theory_tool import generate_theory
from ..tools.youtube_tool import get_youtube_videos
from ..tools.mcq_tool import generate_mcqs

router = APIRouter()


class LearningRequest(BaseModel):
    subject: str
    concept: str


@router.post("/theory")
async def get_theory(payload: LearningRequest):
    """Generate theory content and recommended videos for a concept"""
    if not payload.subject or not payload.concept:
        raise HTTPException(
            status_code=400, detail="Missing subject or concept")

    theory = generate_theory(payload.subject, payload.concept)
    videos = get_youtube_videos(payload.subject, payload.concept)

    return {"theory": theory, "videos": videos}


@router.post("/mcqs")
async def get_mcqs(payload: LearningRequest):
    """Generate MCQs for a concept"""
    if not payload.subject or not payload.concept:
        raise HTTPException(
            status_code=400, detail="Missing subject or concept")

    return generate_mcqs(payload.subject, payload.concept)
