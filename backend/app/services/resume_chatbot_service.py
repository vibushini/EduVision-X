import logging

from backend.app.services.rag_service import retrieve_chunks
from backend.app.services.groq_service import generate_answer

logger = logging.getLogger(__name__)


def ask_resume_chatbot(
    candidate_id: int,
    question: str,
) -> str:
    """
    Resume RAG Chatbot using FAISS and GPT-OSS
    through the Groq API.
    """

    try:
        question = question.strip()

        if not question:
            return "Please enter a valid question."

        logger.info(
            "Resume chatbot request for Candidate ID=%s",
            candidate_id,
        )

        # Retrieve relevant resume chunks
        chunks = retrieve_chunks(
            candidate_id=candidate_id,
            question=question,
            top_k=6,
        )

        if not chunks:
            return (
                "No resume information is available "
                "for this candidate."
            )

        # Remove duplicate chunks while preserving order
        chunks = list(dict.fromkeys(chunks))

        # Build resume context
        context = "\n\n".join(chunks)

        logger.info(
            "Retrieved %s resume chunks.",
            len(chunks),
        )

        # Generate AI response
        answer = generate_answer(
            question=question,
            context=context,
        )

        if not answer or not answer.strip():
            return "Unable to generate an answer. Please try again."

        return answer.strip()

    except Exception:
        logger.exception("Resume chatbot failed.")

        return (
            "Sorry, an error occurred while "
            "processing your request."
        )