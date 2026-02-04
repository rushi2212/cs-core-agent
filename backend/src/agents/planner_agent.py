from ..tools.concept_generator import generate_next_concept

SUBJECTS = ["OOPS", "DBMS", "OS", "CN"]


def generate_daily_plan(memory: dict):
    """
    AI Agent that plans 1 concept per subject using AI.
    Generates one concept at a time - when completed, the next one is generated.
    """
    daily_plan = {}

    for subject in SUBJECTS:
        completed = memory.get(subject, [])
        next_concept = generate_next_concept(subject, completed)

        # Generate reason based on progress
        if len(completed) == 0:
            reason = "Starting with fundamentals"
        elif len(completed) < 3:
            reason = f"Building on {len(completed)} completed concept{'s' if len(completed) > 1 else ''}"
        else:
            reason = f"Advanced topic ({len(completed)} concepts mastered)"

        daily_plan[subject] = {
            "concept": next_concept,
            "status": "ready",
            "completed_count": len(completed),
            "reason": reason
        }

    return daily_plan
