import logging

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.app.services.rag_chatbot_service import ask_rag_chatbot

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/rag-chat",
    tags=["RAG Chatbot"],
)


class RAGRequest(BaseModel):
    """
    Request model for the RAG chatbot.
    """

    candidate_id: int
    question: str


@router.post(
    "/",
    summary="RAG Resume Chatbot",
    description="Ask AI questions using a candidate's FAISS vector index.",
)
def rag_chat(
    request: RAGRequest,
) -> dict:
    """
    Query the Retrieval-Augmented Generation (RAG) chatbot.
    """

    try:
        logger.info(
            "RAG request received (Candidate ID=%s)",
            request.candidate_id,
        )

        answer = ask_rag_chatbot(
            request.candidate_id,
            request.question,
        )

        logger.info(
            "RAG response generated successfully."
        )

        return {
            "candidate_id": request.candidate_id,
            "question": request.question,
            "answer": answer,
        }

    except Exception as e:
        logger.exception(
            "RAG chatbot failed: %s",
            str(e),
        )

        raise HTTPException(
            status_code=500,
            detail="Unable to process RAG chatbot request.",
        )