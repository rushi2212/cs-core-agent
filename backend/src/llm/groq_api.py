import os
from groq import Groq
import threading

# Configure Groq API
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")


def ask_groq(prompt: str, timeout: int = 5):
    """
    Use Groq AI for responses
    Fast inference with Llama models
    """
    if not GROQ_API_KEY:
        raise Exception("Groq API key not configured")

    result = {"response": None, "error": None}

    def groq_call():
        try:
            client = Groq(api_key=GROQ_API_KEY, timeout=timeout)
            chat_completion = client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                model="llama-3.3-70b-versatile",
                temperature=0.7,
                max_tokens=2048,
            )
            result["response"] = chat_completion.choices[0].message.content
        except Exception as e:
            result["error"] = str(e)

    thread = threading.Thread(target=groq_call, daemon=True)
    thread.start()
    thread.join(timeout=timeout)

    if thread.is_alive():
        raise Exception(f"Groq request timed out after {timeout} seconds")

    if result["error"]:
        raise Exception(f"Groq error: {result['error']}")

    if result["response"]:
        return result["response"]

    raise Exception("Groq returned empty response")
