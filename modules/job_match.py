def job_match(skills):

    required_skills = [
        "Python",
        "SQL",
        "Machine Learning",
        "Git",
        "HTML",
        "CSS"
    ]

    matched = 0

    for skill in required_skills:
        if skill in skills:
            matched += 1

    percentage = int((matched / len(required_skills)) * 100)

    return percentage, required_skills

