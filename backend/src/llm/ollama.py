import requests
from ..config.settings import settings


def ask_ollama(prompt: str, timeout: int = 5):
    """Ask Ollama for a response"""
    payload = {
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(
            settings.OLLAMA_URL, json=payload, timeout=timeout)
        data = response.json()
        answer = data.get("response", "")
        if answer:
            return answer
        raise Exception("No response from Ollama")
    except Exception as e:
        raise Exception(f"Ollama error: {str(e)}")
