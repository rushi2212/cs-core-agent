from datetime import datetime
from typing import Optional


class ProgressModel:
    """Progress model for database operations"""

    def __init__(self, collection):
        self.collection = collection

    async def create(self, progress_data: dict):
        """Create a new progress record"""
        progress_data['date'] = progress_data.get('date', datetime.now())
        result = await self.collection.insert_one(progress_data)
        return str(result.inserted_id)

    async def find_by_user(self, user_id: str):
        """Find all progress records for a user"""
        results = await self.collection.find(
            {"userId": user_id}
        ).sort("date", -1).to_list(length=None)
        return results

    async def find_one(self, query: dict):
        """Find a single progress record"""
        return await self.collection.find_one(query)

    async def get_subject_progress(self, user_id: str, subject: str):
        """Get progress for a specific subject"""
        results = await self.collection.find(
            {"userId": user_id, "subject": subject}
        ).sort("date", -1).to_list(length=None)
        return results

    async def get_completed_concepts(self, user_id: str, subject: str):
        """Get list of completed concepts for a subject"""
        results = await self.collection.find(
            {"userId": user_id, "subject": subject, "solved": True}
        ).to_list(length=None)
        return [r.get('concept') for r in results if r.get('concept')]
