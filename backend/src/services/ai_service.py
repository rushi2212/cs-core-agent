from ..agents.tutor_agent import tutor_response


def chat_with_tutor_service(subject: str, question: str):
    """
    Service to handle chat with tutor
    """
    try:
        response = tutor_response(subject, question)
        return response
    except Exception as e:
        # Fallback response
        return {
            "subject": subject,
            "question": question,
            "answer": f"I'm having trouble connecting to the AI service. Please try again."
        }
