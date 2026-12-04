def analyze_skill_gap(
    text: str,
    target_role: str
):

    role_skills = {

        "AI Engineer": [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "TensorFlow",
            "PyTorch",
            "NLP",
            "Docker",
            "AWS"
        ],

        "Data Analyst": [
            "Python",
            "SQL",
            "Power BI",
            "Excel",
            "Statistics"
        ],

        "Python Developer": [
            "Python",
            "FastAPI",
            "Flask",
            "PostgreSQL",
            "Git"
        ]
    }

    required_skills = role_skills.get(
        target_role,
        []
    )

    current_skills = []

    missing_skills = []

    for skill in required_skills:

        if skill.lower() in text.lower():

            current_skills.append(
                skill
            )

        else:

            missing_skills.append(
                skill
            )

    roadmap = []

    for skill in missing_skills:

        roadmap.append(
            f"Learn {skill}"
        )

    return {
        "target_role": target_role,
        "current_skills": current_skills,
        "missing_skills": missing_skills,
        "learning_roadmap": roadmap
    }