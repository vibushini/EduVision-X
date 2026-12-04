
from fastapi import APIRouter

from backend.app.services.candidate_service import (
    get_all_candidates,
    delete_candidate
)

router = APIRouter(
    prefix="/candidates",
    tags=["Candidates"]
)


@router.get("/")
def all_candidates():

    data = []

    for candidate in get_all_candidates():

        skills = [
            skill.strip()
            for skill in (candidate.skills or "").split(",")
            if skill.strip()
        ]

        data.append({
            "id": candidate.id,
            "name": candidate.name,
            "resume_score": candidate.resume_score,
            "ats_score": candidate.ats_score,
            "skills": skills,
            "status": candidate.status
        })

    return {
        "candidates": data
    }


@router.delete("/{candidate_id}")
def remove_candidate(candidate_id: int):

    return delete_candidate(candidate_id)
