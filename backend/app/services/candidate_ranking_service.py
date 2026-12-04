from backend.app.database.candidate_db import (
    candidates
)


def rank_candidates():

    rankings = []

    for candidate in candidates:

        resume_score = candidate.get(
            "resume_score",
            0
        )

        ats_score = candidate.get(
            "ats_score",
            0
        )

        skills_count = len(
            candidate.get(
                "skills",
                []
            )
        )

        final_score = (
            resume_score
            +
            ats_score
            +
            skills_count
        )

        rankings.append({

            "candidate_id":
                candidate["id"],

            "candidate_name":
                candidate["name"],

            "resume_score":
                resume_score,

            "ats_score":
                ats_score,

            "skills_count":
                skills_count,

            "final_score":
                final_score
        })

    rankings.sort(
        key=lambda x: x["final_score"],
        reverse=True
    )

    for index, candidate in enumerate(
        rankings,
        start=1
    ):

        candidate["rank"] = index

    return rankings