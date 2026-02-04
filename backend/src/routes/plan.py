from fastapi import APIRouter
from ..schemas.plan import Memory, DailyPlan
from ..agents.planner_agent import generate_daily_plan
from ..config.memory import get_user_memory

router = APIRouter()


@router.get("/", response_model=DailyPlan)
async def get_daily_plan(memory: Memory = None):
    """Get the daily plan for a user"""
    if memory is None:
        # Use shared memory
        memory_dict = get_user_memory()
    else:
        memory_dict = memory.dict()

    daily_plan = generate_daily_plan(memory_dict)
    return {"daily_plan": daily_plan}
