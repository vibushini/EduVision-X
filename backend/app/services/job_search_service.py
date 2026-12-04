def search_jobs(skills):

    jobs = [

        {
            "company": "Zoho",
            "role": "AI Engineer",
            "skills": [
                "Python",
                "Machine Learning",
                "NLP"
            ]
        },

        {
            "company": "Freshworks",
            "role": "ML Engineer",
            "skills": [
                "Python",
                "Machine Learning",
                "TensorFlow"
            ]
        },

        {
            "company": "Cognizant",
            "role": "Data Analyst",
            "skills": [
                "Python",
                "SQL"
            ]
        },

        {
            "company": "Infosys",
            "role": "Backend Developer",
            "skills": [
                "Python",
                "FastAPI",
                "PostgreSQL"
            ]
        }

    ]

    recommendations = []

    for job in jobs:

        matched = len(
            set(skills)
            &
            set(job["skills"])
        )

        score = int(
            matched /
            len(job["skills"])
            * 100
        )

        if score > 0:

            recommendations.append(
                {
                    "company": job["company"],
                    "role": job["role"],
                    "match_score": score
                }
            )

    recommendations.sort(
        key=lambda x: x["match_score"],
        reverse=True
    )

    return recommendations