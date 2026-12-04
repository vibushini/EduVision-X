def extract_skills(text: str):

    skills_db = [
        "Python",
        "SQL",
        "FastAPI",
        "Flask",
        "Machine Learning",
        "Deep Learning",
        "NLP",
        "PostgreSQL",
        "Git",
        "GitHub",
        "React",
        "JavaScript",
        "HTML",
        "CSS",
        "Power BI",
        "Scikit-learn"
    ]

    found_skills = []

    for skill in skills_db:

        if skill.lower() in text.lower():
            found_skills.append(skill)

    return found_skills