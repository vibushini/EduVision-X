import logging

from fastapi import APIRouter

from backend.app.schemas.resume_assistant_schema import (
    ResumeAssistantRequest,
)

from backend.app.services.resume_assistant_service import (
    resume_assistant,
)

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/resume-assistant",
    tags=["Resume Assistant"],
)


@router.post("/")
def resume_ai(
    request: ResumeAssistantRequest,
):

    logger.info(
        "Resume Assistant API called."
    )

    answer = resume_assistant(
        candidate_id=request.candidate_id,
        task=request.task,
    )

    return {
        "candidate_id": request.candidate_id,
        "task": request.task,
        "answer": answer,
    }