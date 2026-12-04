from backend.app.services.candidate_service import (
    add_candidate
)


def build_dashboard_data(
    resume_analysis,
    ats_result,
    graph,
    career_advice,
    interview_questions
):

    resume_score = resume_analysis.get(
        "resume_score",
        0
    )

    ats_score = ats_result.get(
        "ats_score",
        0
    )

    candidate = {


        "name": "Vibushini",

        "resume_score": resume_score,

        "ats_score": ats_score,

        "skills": graph.get(
            "skills",
            []
        ),

        "status": "Pending"
    }

    add_candidate(
        candidate
    )

    return {

        "resume_score": resume_score,

        "ats_score": ats_score,

        "skills": graph.get(
            "skills",
            []
        ),

        "projects": graph.get(
            "projects",
            []
        ),

        "internships": graph.get(
            "internships",
            []
        ),

        "certifications": graph.get(
            "certifications",
            []
        ),

        "education": graph.get(
            "education",
            []
        ),

        "career_advice": career_advice,

        "interview_questions": interview_questions
    }