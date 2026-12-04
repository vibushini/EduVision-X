import logging

from fastapi import APIRouter, HTTPException

from backend.app.schemas.resume_chat_schema import ResumeChatRequest
from backend.app.services.resume_chatbot_service import ask_resume_chatbot

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/resume-chatbot",
    tags=["Resume Chatbot"],
)


@router.post(
    "/",
    summary="Resume Chatbot",
    description="Ask AI questions about a candidate's uploaded resume.",
)
def chat_with_resume(
    request: ResumeChatRequest,
) -> dict:
    """
    Query the Resume Chatbot using a candidate's resume context.
    """

    try:
        logger.info(
            "Resume chatbot request received (Candidate ID=%s)",
            request.candidate_id,
        )

        answer = ask_resume_chatbot(
            request.candidate_id,
            request.question,
        )

        logger.info(
            "Resume chatbot response generated successfully."
        )

        return {
            "question": request.question,
            "answer": answer,
        }

    except Exception as e:
        logger.exception(
            "Resume chatbot failed: %s",
            str(e),
        )

        raise HTTPException(
            status_code=500,
            detail="Unable to process resume chatbot request.",
        )