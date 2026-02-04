from ..tools.mcq_tool import generate_mcqs


def create_assessment(subject: str, concept: str):
    result = generate_mcqs(subject, concept)
    mcqs = result.get("mcqs", [])

    return {
        "subject": subject,
        "concept": concept,
        "mcqs": mcqs,
        "total_questions": len(mcqs),
        "pass_mark": 70
    }
