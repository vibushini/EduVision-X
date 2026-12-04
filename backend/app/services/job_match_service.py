def match_resume_with_jd(
    resume_skills,
    job_description
):

    jd_text = job_description.lower()

    matched_skills = []

    missing_skills = []

    for skill in resume_skills:

        if skill.lower() in jd_text:

            matched_skills.append(
                skill
            )

    common_keywords = [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "NLP",
        "TensorFlow",
        "PyTorch",
        "Docker",
        "AWS",
        "FastAPI",
        "PostgreSQL",
        "SQL",
        "Git"
    ]

    for skill in common_keywords:

        if (
            skill.lower() in jd_text
            and
            skill not in resume_skills
        ):

            missing_skills.append(
                skill
            )

    total_required = (
        len(matched_skills)
        +
        len(missing_skills)
    )

    if total_required == 0:

        match_score = 0

    else:

        match_score = int(
            (
                len(matched_skills)
                /
                total_required
            )
            * 100
        )

    recommendations = []

    for skill in missing_skills:

        recommendations.append(
            f"Learn {skill}"
        )

    return {
        "match_score": match_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "recommendations": recommendations
    }