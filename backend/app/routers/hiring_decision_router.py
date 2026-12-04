from fastapi import APIRouter

from backend.app.services.hiring_decision_service import (
    hiring_decision
)

router = APIRouter(
    prefix="/hiring-decision",
    tags=["Hiring Decision"]
)


@router.get("/{candidate_id}")
def get_decision(
    candidate_id: int
):

    return hiring_decision(
        candidate_id
    )