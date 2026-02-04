# Backend Migration: Node.js Express → FastAPI

## Overview

The backend has been successfully converted from a Node.js/Express server to a FastAPI Python application. The AI engine has been fully integrated into the backend, eliminating the need for a separate service.

## Key Changes

### Architecture Changes

**Before:**
- `ai-engine/` - Separate Python FastAPI service on port 8000
- `backend/` - Node.js Express server on port 5000
- `frontend/` - React application on port 5173
- Backend communicated with AI engine via HTTP requests

**After:**
- `backend/` - FastAPI application on port 8000 (combines API + AI engine)
- `frontend/` - React application on port 5173
- All AI functionality integrated directly into backend

### Project Structure

```
backend/
├── src/
│   ├── main.py                 # FastAPI app initialization
│   ├── __init__.py
│   ├── config/
│   │   ├── settings.py         # Environment configuration
│   │   ├── db.py              # MongoDB connection
│   │   └── __init__.py
│   ├── schemas/
│   │   ├── progress.py        # Pydantic schemas for progress
│   │   ├── plan.py            # Pydantic schemas for daily plan
│   │   ├── chat.py            # Pydantic schemas for chat
│   │   └── __init__.py
│   ├── models/
│   │   ├── progress.py        # MongoDB model for progress
│   │   ├── memory.py          # MongoDB model for memory
│   │   └── __init__.py
│   ├── routes/
│   │   ├── chat.py            # Chat endpoint routes
│   │   ├── plan.py            # Daily plan endpoint routes
│   │   ├── progress.py        # Progress endpoint routes
│   │   └── __init__.py
│   ├── services/
│   │   ├── ai_service.py      # AI service wrapper
│   │   └── __init__.py
│   ├── agents/
│   │   ├── tutor_agent.py     # Tutor AI agent
│   │   ├── planner_agent.py   # Daily plan generation agent
│   │   ├── memory_agent.py    # Memory/progress update agent
│   │   ├── assessment_agent.py # MCQ generation agent
│   │   └── __init__.py
│   ├── tools/
│   │   ├── chat_tool.py       # LLM-based chat tool
│   │   ├── concept_generator.py # Next concept generation
│   │   ├── mcq_tool.py        # MCQ generation
│   │   ├── theory_tool.py     # Theory generation
│   │   ├── youtube_tool.py    # YouTube video recommendations
│   │   └── __init__.py
│   ├── llm/
│   │   ├── groq_api.py        # Groq API integration
│   │   ├── ollama.py          # Ollama local LLM integration
│   │   └── __init__.py
│   └── routes/
│       ├── __init__.py
│
├── requirements.txt            # Python dependencies
├── run.py                     # Application entry point
└── .env.example              # Environment variables template
```

## API Endpoints

All endpoints remain the same, but now run on **port 8000** instead of separate services:

### Chat Endpoints
- `POST /api/chat/` - Chat with AI tutor
  - Request: `{ subject: string, question: string }`
  - Response: `{ subject: string, question: string, answer: string }`

### Daily Plan Endpoints
- `GET /api/plan/` - Get daily learning plan
  - Query: `memory` (optional Memory object)
  - Response: `{ daily_plan: { [subject]: { concept, status, completed_count } } }`

### Progress Endpoints
- `POST /api/progress/` - Submit progress/assessment result
  - Request: `{ subject: string, concept: string, mcq_score: int, solved: bool, userId?: string }`
  - Response: `{ message: string, progress: Progress }`

- `GET /api/progress/` - Get user progress statistics
  - Query: `userId` (optional, defaults to "test-user")
  - Response: `{ userId: string, progress: [], subjectStats: {} }`

## Running the Application

### Prerequisites
- Python 3.8+
- MongoDB running locally or configured in `.env`
- Node.js (for frontend)

### Installation

1. **Install Backend Dependencies:**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Configure Environment:**
   ```bash
   # Copy .env.example to .env and configure
   cp .env.example .env
   ```

3. **Run Backend:**
   ```bash
   python run.py
   # or
   cd backend && python run.py
   ```

### Using Start Scripts

**Windows (Batch):**
```bash
start-all.bat
```

**Windows (PowerShell):**
```powershell
.\start-all.ps1
```

**Linux/Mac:**
```bash
chmod +x start-all.sh
./start-all.sh
```

## Configuration

### .env Variables

```env
# Server
PORT=8000                           # Backend port
HOST=127.0.0.1                      # Backend host
DEBUG=false                         # Debug mode

# Database
MONGO_URI=mongodb://localhost:27017 # MongoDB connection

# LLM - Groq (recommended)
GROQ_API_KEY=your_api_key          # Get from https://console.groq.com

# LLM - Ollama (local)
OLLAMA_URL=http://localhost:11434/api/generate

# YouTube (optional)
YOUTUBE_API_KEY=your_api_key       # For video recommendations
```

## Dependencies

Key Python packages:
- **FastAPI** - Modern web framework
- **Uvicorn** - ASGI server
- **Motor** - Async MongoDB driver
- **Pydantic** - Data validation
- **Groq** - LLM API client
- **Requests** - HTTP library

See [requirements.txt](requirements.txt) for complete list.

## LLM Integration

The backend supports multiple LLM providers with fallback:

1. **Groq** (Recommended)
   - Fast inference with Llama 3.1
   - Requires API key
   - Set `GROQ_API_KEY` in `.env`

2. **Ollama** (Local)
   - Run models locally
   - No API key needed
   - Requires Ollama installation

3. **Fallback**
   - Predefined knowledge base
   - Works without any external API

## Frontend Configuration

Update the frontend API endpoint in `frontend/src/services/api.js`:

```javascript
const API_BASE_URL = 'http://127.0.0.1:8000/api';
```

## Database

MongoDB collections created automatically:

- **Progress** - User progress and MCQ scores
- **Memory** - Completed concepts per subject

## Migration Notes

- Removed separate `ai-engine` folder
- All AI functionality now in backend
- No breaking changes to API contracts
- In-memory data fallback if MongoDB unavailable
- Single unified service instead of microservices

## Development

### Hot Reload
To enable hot reload during development:

```python
# In backend/run.py, change:
uvicorn.run(..., reload=True)
```

Or run with:
```bash
uvicorn src.main:app --reload
```

### Testing
```bash
# Test API endpoints
python test_endpoints.py
```

## Troubleshooting

### Backend won't start
- Check Python version (3.8+)
- Install dependencies: `pip install -r requirements.txt`
- Check port 8000 is available

### MongoDB connection error
- Ensure MongoDB is running
- Check `MONGO_URI` in `.env`
- Falls back to in-memory if DB unavailable

### LLM not responding
- Check `GROQ_API_KEY` is set correctly
- Or ensure Ollama is running on port 11434
- Will use fallback predefined responses

## Support

For issues or questions, refer to the main project README.md
