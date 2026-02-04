import uvicorn
import sys
import os

# Add the backend directory to Python path
base_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, base_dir)

if __name__ == '__main__':
    uvicorn.run(
        'src.main:app',
        host='127.0.0.1',
        port=8000,
        reload=False
    )
