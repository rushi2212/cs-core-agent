"""Shared memory storage for user progress across subjects"""

# In-memory storage for user memory (in production, use database)
USER_MEMORY = {
    'OOPS': [],
    'DBMS': [],
    'OS': [],
    'CN': []
}


def get_user_memory():
    """Get the current user memory"""
    return USER_MEMORY


def update_user_memory(memory: dict):
    """Update the user memory"""
    global USER_MEMORY
    USER_MEMORY = memory
    return USER_MEMORY
