from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

from .config.db import connect_to_mongo, close_mongo_connection
from .config.settings import settings
from .routes import chat, plan, progress, learning

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI(
    title='CS Core AI Tutor Backend',
    description='Unified backend for CS Core AI Tutor with integrated AI engine',
    version='1.0.0'
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Event handlers for MongoDB


@app.on_event("startup")
async def startup_db_client():
    """Connect to MongoDB on startup"""
    await connect_to_mongo()


@app.on_event("shutdown")
async def shutdown_db_client():
    """Close MongoDB connection on shutdown"""
    await close_mongo_connection()


# Root endpoint
@app.get("/")
def root():
    return {
        "message": "CS Core AI Tutor Backend",
        "version": "1.0.0",
        "endpoints": {
            "chat": "/api/chat",
            "plan": "/api/plan",
            "progress": "/api/progress"
        }
    }


# Include routers
app.include_router(chat.router, prefix="/api/chat", tags=["Chat"])
app.include_router(plan.router, prefix="/api/plan", tags=["Plan"])
app.include_router(progress.router, prefix="/api/progress", tags=["Progress"])
app.include_router(learning.router, prefix="/api", tags=["Learning"])


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )
