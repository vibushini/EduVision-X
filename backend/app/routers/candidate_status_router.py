
from fastapi import APIRouter, Query

from backend.app.schemas.candidate_status_schema import (
    CandidateStatusRequest,
    CandidateActionRequest,
)

from backend.app.services.candidate_status_service import (
    get_candidate_status,
    update_candidate_status,
)


router = APIRouter(
    prefix="/candidate",
    tags=["Candidate Status"],
)


@router.get("/status")
def candidate_status(
    candidate_id: int = Query(gt=0),
):

    return get_candidate_status(candidate_id)


@router.post("/shortlist")
def shortlist_candidate(
    request: CandidateActionRequest,
):

    return update_candidate_status(
        request.candidate_id,
        "Shortlisted",
    )


@router.post("/interview")
def interview_candidate(
    request: CandidateActionRequest,
):

    return update_candidate_status(
        request.candidate_id,
        "Interview Scheduled",
    )


@router.post("/hire")
def hire_candidate(
    request: CandidateActionRequest,
):

    return update_candidate_status(
        request.candidate_id,
        "Hired",
    )


@router.post("/reject")
def reject_candidate(
    request: CandidateActionRequest,
):

    return update_candidate_status(
        request.candidate_id,
        "Rejected",
    )


@router.post("/update")
def custom_status(
    request: CandidateStatusRequest,
):

    return update_candidate_status(
        request.candidate_id,
        request.status,
    )
