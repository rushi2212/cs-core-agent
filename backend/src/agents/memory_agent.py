def update_memory(memory: dict, progress: dict):
    """
    Updates user memory after assessment
    """

    subject = progress.get("subject")
    concept = progress.get("concept")
    score = progress.get("mcq_score", 0)
    solved = progress.get("solved", False)

    if subject not in memory:
        memory[subject] = []

    # mastery logic
    if score >= 70 and solved:
        if concept not in memory[subject]:
            memory[subject].append(concept)
    else:
        # concept not mastered, keep it for revision
        pass

    return memory
