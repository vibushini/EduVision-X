from fastapi import APIRouter

from backend.app.services.candidate_evaluation_service import (
    evaluate_candidate
)

router = APIRouter(
    prefix="/candidate-evaluation",
    tags=["Candidate Evaluation"]
)


@router.get("/{candidate_id}")
def candidate_evaluation(
    candidate_id: int
):

    return evaluate_candidate(
        candidate_id
    )