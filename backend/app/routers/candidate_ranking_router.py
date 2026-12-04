from fastapi import APIRouter

from backend.app.services.candidate_ranking_service import (
    rank_candidates
)

router = APIRouter(
    prefix="/candidate-ranking",
    tags=["Candidate Ranking"]
)


@router.get("/")
def candidate_ranking():

    return {
        "rankings":
            rank_candidates()
    }