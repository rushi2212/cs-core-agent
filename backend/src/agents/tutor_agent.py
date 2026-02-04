from ..tools.chat_tool import chat_with_tutor


def tutor_response(subject: str, question: str):
    """
    Agent that decides how to answer a student query
    """

    answer = chat_with_tutor(
        subject=subject,
        question=question
    )

    return {
        "subject": subject,
        "question": question,
        "answer": answer
    }
