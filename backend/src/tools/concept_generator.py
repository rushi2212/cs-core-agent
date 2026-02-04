from ..llm.ollama import ask_ollama
from ..llm.groq_api import ask_groq
import os


def generate_next_concept(subject: str, completed_concepts: list):
    """
    Generate the next concept to learn for a subject using AI.
    Takes into account what the student has already completed.
    """

    completed_str = ", ".join(
        completed_concepts) if completed_concepts else "None"

    prompt = f"""
You are a Computer Science curriculum planner. Generate the next single concept/topic that a student should learn in {subject}.

Subject: {subject}
Already Completed: {completed_str}

Instructions:
- Suggest ONE specific concept/topic to learn next
- Consider the natural learning progression
- Build on previously completed topics
- Choose fundamental concepts before advanced ones
- Return ONLY the concept name, nothing else
- Keep it concise (2-5 words maximum)
- Examples: "Process Scheduling", "SQL Joins", "Inheritance", "TCP Protocol"

Next concept to learn:"""

    try:
        if os.getenv("GROQ_API_KEY"):
            response = ask_groq(prompt, timeout=30)
            if response:
                # Extract just the concept name
                concept = response.strip().strip('"').strip("'")
                # Take only the first line if multiple lines
                concept = concept.split('\n')[0].strip()
                return concept
    except Exception as e:
        print(f"Groq skipped in concept generation: {str(e)[:30]}")

    try:
        response = ask_ollama(prompt, timeout=30)
        if response and response != "No response generated.":
            concept = response.strip().strip('"').strip("'")
            concept = concept.split('\n')[0].strip()
            return concept
    except Exception as e:
        print(f"Ollama error in concept generation: {e}")

    # Fallback: Use predefined curriculum
    curricula = {
        "OOPS": ["Classes and Objects", "Inheritance", "Polymorphism", "Encapsulation", "Abstraction", "Interfaces"],
        "DBMS": ["ER Diagrams", "Normalization", "SQL Queries", "Joins", "Transactions", "Indexing"],
        "OS": ["Process Management", "Threads", "CPU Scheduling", "Deadlocks", "Memory Management", "Virtual Memory"],
        "CN": ["OSI Model", "TCP/IP", "Routing", "IP Addressing", "Network Security", "HTTP/HTTPS"]
    }

    curriculum = curricula.get(subject, [])

    # Find the first uncompleted concept
    for concept in curriculum:
        if concept not in completed_concepts:
            return concept

    # If all completed, return "Revision"
    return "Revision and Advanced Topics"
