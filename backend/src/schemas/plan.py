from pydantic import BaseModel
from typing import List, Dict, Optional


class Memory(BaseModel):
    """User memory schema for tracking completed concepts"""
    OOPS: List[str] = []
    DBMS: List[str] = []
    OS: List[str] = []
    CN: List[str] = []


class DailyPlanConcept(BaseModel):
    """Daily plan for a single concept"""
    concept: str
    status: str
    completed_count: int


class DailyPlan(BaseModel):
    """Daily plan response"""
    daily_plan: Dict[str, DailyPlanConcept]
