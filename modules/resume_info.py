import re

def extract_email(text):
    match = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
    return match.group() if match else "Not Found"


def extract_phone(text):
    match = re.search(r"(\+91[- ]?)?[6-9]\d{9}", text)
    return match.group() if match else "Not Found"


def extract_name(text):

    lines = text.split("\n")

    for line in lines:
        line = line.strip()

        if len(line.split()) >= 2 and len(line) < 35:
            return line

    return "Not Found"


def extract_education(text):

    keywords = [
        "B.Tech",
        "BTech",
        "Bachelor",
        "M.Tech",
        "MTech",
        "Degree",
        "University",
        "College",
        "Diploma"
    ]

    found = []

    for word in keywords:
        if word.lower() in text.lower():
            found.append(word)

    return list(set(found))


def extract_experience(text):

    keywords = [
        "Intern",
        "Internship",
        "Experience",
        "Software Engineer",
        "Developer",
        "Project"
    ]

    found = []

    for word in keywords:
        if word.lower() in text.lower():
            found.append(word)

    return list(set(found))