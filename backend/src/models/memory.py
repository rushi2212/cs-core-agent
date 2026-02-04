from typing import Optional


class MemoryModel:
    """Memory model for database operations"""

    def __init__(self, collection):
        self.collection = collection

    async def find_by_user(self, user_id: str):
        """Find memory record for a user"""
        return await self.collection.find_one({"userId": user_id})

    async def create(self, user_id: str, memory_data: dict):
        """Create a new memory record"""
        memory_data['userId'] = user_id
        result = await self.collection.insert_one(memory_data)
        return str(result.inserted_id)

    async def update(self, user_id: str, memory_data: dict):
        """Update memory record"""
        await self.collection.update_one(
            {"userId": user_id},
            {"$set": memory_data},
            upsert=True
        )
