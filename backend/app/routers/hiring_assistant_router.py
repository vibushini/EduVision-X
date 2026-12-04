
import logging

from fastapi import APIRouter, Depends, HTTPException

from backend.app.dependencies.auth_dependency import get_current_user

from backend.app.schemas.hiring_assistant_schema import (
    HiringAssistantRequest,
    HiringAssistantResponse,
)

from backend.app.services.hiring_assistant_service import (
    hiring_assistant,
)

logger = logging.getLogger(__name__)


router = APIRouter(
    prefix="/hiring-assistant",
    tags=["Hiring Assistant"],
)


@router.post(
    "/",
    response_model=HiringAssistantResponse,
    summary="AI Hiring Assistant",
)
def ask_hiring_assistant(
    request: HiringAssistantRequest,
    current_user: dict = Depends(get_current_user),
):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty.",
        )

    try:

        logger.info(
            "Hiring Assistant request for Candidate ID=%s",
            request.candidate_id,
        )

        result = hiring_assistant(
            candidate_id=request.candidate_id,
            question=question,
        )

        return HiringAssistantResponse(
            candidate_id=request.candidate_id,
            question=question,
            answer=result["answer"],
            mode=result["mode"],
        )

    except Exception:

        logger.exception(
            "Hiring Assistant request failed."
        )

        raise HTTPException(
            status_code=500,
            detail="Unable to process hiring assistant request.",
        )
