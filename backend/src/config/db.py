import motor.motor_asyncio
from .settings import settings

# MongoDB connection
client = None
database = None


async def connect_to_mongo():
    """Connect to MongoDB"""
    global client, database
    try:
        client = motor.motor_asyncio.AsyncIOMotorClient(settings.MONGO_URI)
        database = client[settings.DATABASE_NAME]
        # Verify connection
        await database.command("ping")
        print("MongoDB connected successfully")
    except Exception as err:
        print(f"MongoDB connection error: {err}")
        raise


async def close_mongo_connection():
    """Close MongoDB connection"""
    global client
    if client is not None:
        client.close()
        print("MongoDB connection closed")


def get_database():
    """Get the database instance"""
    return database
