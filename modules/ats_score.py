import re

def calculate_ats_score(text, skills):

    score = 0

    text = text.lower()

    # -----------------------
    # Contact Information
    # -----------------------

    email = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)

    phone = re.search(r"\d{10}", text)

    if email:
        score += 10

    if phone:
        score += 10

    # -----------------------
    # Skills
    # -----------------------

    score += min(len(skills) * 3, 30)

    # -----------------------
    # Education
    # -----------------------

    education_keywords = [
        "b.tech",
        "btech",
        "bachelor",
        "degree",
        "university",
        "college",
        "m.tech",
        "msc"
    ]

    if any(word in text for word in education_keywords):
        score += 15

    # -----------------------
    # Experience
    # -----------------------

    experience_keywords = [
        "experience",
        "intern",
        "project",
        "developer"
    ]

    if any(word in text for word in experience_keywords):
        score += 15

    # -----------------------
    # Resume Length
    # -----------------------

    if len(text) > 1200:
        score += 20

    return min(score, 100)