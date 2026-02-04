from fastapi import APIRouter, HTTPException, Depends
from datetime import datetime
from typing import Optional
from ..schemas.progress import Progress, ProgressStats
from ..config.db import get_database
from ..models.progress import ProgressModel
from ..agents.memory_agent import update_memory
from ..config.memory import get_user_memory, update_user_memory
from ..agents.planner_agent import generate_daily_plan

router = APIRouter()


async def get_progress_model():
    """Get progress model instance"""
    db = get_database()
    if db is None:
        # Return None to handle gracefully
        return None
    return ProgressModel(db['Progress'])


@router.post("/")
async def submit_progress(progress: Progress, model: Optional[ProgressModel] = Depends(get_progress_model)):
    """Submit progress for a concept"""
    user_id = progress.userId or 'test-user'
    progress_data = {
        'userId': user_id,
        'subject': progress.subject,
        'concept': progress.concept,
        'mcq_score': progress.mcq_score,
        'solved': progress.solved,
        'date': datetime.now()
    }

    # Try to save to database
    if model is not None:
        try:
            await model.create(progress_data)
        except Exception as e:
            print(f"Database error: {e}")

    # Update memory using shared memory
    current_memory = get_user_memory()
    updated_memory = update_memory(current_memory, progress_data)
    update_user_memory(updated_memory)

    # If concept was solved (score >= 70), generate new plan with updated memory
    new_concept = None
    if progress.solved and progress.mcq_score >= 70:
        print(
            f"[INFO] Concept '{progress.concept}' completed! Generating new concept for {progress.subject}...")
        new_plan = generate_daily_plan(updated_memory)
        if progress.subject in new_plan:
            new_concept = new_plan[progress.subject].get('concept')
            print(f"[INFO] New concept for {progress.subject}: {new_concept}")

    return {
        "message": "Progress recorded successfully",
        "progress": progress_data,
        "new_concept": new_concept,
        "completed_count": len(updated_memory.get(progress.subject, []))
    }


@router.get("/", response_model=ProgressStats)
async def get_progress(userId: str = "test-user", model: Optional[ProgressModel] = Depends(get_progress_model)):
    """Get progress for a user"""
    progress_list = []

    # Try to get from database
    if model is not None:
        try:
            progress_list = await model.find_by_user(userId)
        except Exception as e:
            print(f"Database error: {e}")
            progress_list = []

    # Calculate subject stats
    subject_stats = {}
    for item in progress_list:
        subject = item.get('subject')
        if subject not in subject_stats:
            subject_stats[subject] = {
                "total": 0,
                "completed": 0,
                "avgScore": 0,
                "concepts": []
            }

        subject_stats[subject]["total"] += 1
        if item.get('solved'):
            subject_stats[subject]["completed"] += 1

        subject_stats[subject]["concepts"].append({
            "concept": item.get('concept'),
            "score": item.get('mcq_score'),
            "completed": item.get('solved')
        })

    # Calculate average scores
    for subject, stats in subject_stats.items():
        scores = [concept["score"]
                  for concept in stats["concepts"] if concept["score"]]
        if scores:
            stats["avgScore"] = sum(scores) / len(scores)

    return {
        "userId": userId,
        "progress": progress_list,
        "subjectStats": subject_stats
    }
