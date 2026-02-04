from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class Progress(BaseModel):
    """Progress tracking schema"""
    subject: str
    concept: str
    mcq_score: int
    solved: bool
    userId: Optional[str] = None
    date: Optional[datetime] = None


class ProgressResponse(BaseModel):
    """Response schema for progress"""
    userId: str
    subject: str
    concept: str
    mcq_score: int
    solved: bool
    date: datetime


class SubjectStats(BaseModel):
    """Statistics for a subject"""
    total: int
    completed: int
    avgScore: float
    concepts: list


class ProgressStats(BaseModel):
    """Overall progress statistics"""
    userId: str
    progress: list
    subjectStats: dict
