import logging

from backend.app.services.llm_service import (
    generate_response,
)

from backend.app.services.rag_service import retrieve_chunks

logger = logging.getLogger(__name__)

OLLAMA_MODEL = "llama3"


def ask_rag_chatbot(
    candidate_id: int,
    question: str,
) -> str:
    """
    Answer recruiter questions using Resume RAG.

    Workflow:
    1. Retrieve relevant resume chunks from FAISS.
    2. Build an AI prompt using the retrieved context.
    3. Generate the response using Ollama.
    """

    try:
        logger.info(
            "Searching resume context for Candidate ID=%s",
            candidate_id,
        )

        # Retrieve resume context
        context_chunks = retrieve_chunks(
            candidate_id=candidate_id,
            question=question,
        )

        if not context_chunks:
            logger.warning(
                "No resume context found for Candidate ID=%s",
                candidate_id,
            )
            return "No resume context found for this candidate."

        context_text = "\n\n".join(context_chunks)

        prompt = f"""
You are EduVision-X AI Recruiter Assistant.

Your task is to answer recruiter questions ONLY using the
resume context provided below.

Rules:

1. Never invent or assume information.

2. Answer ONLY from the resume context.

3. If the question is about strengths,
   analyze:
   - Skills
   - Projects
   - Experience
   - Certifications
   - Achievements

4. If the question is about weaknesses,
   identify:
   - Missing skills
   - Missing technologies
   - Learning opportunities
   - Skill gaps

5. If the answer cannot be found,
   reply exactly:

"The resume does not provide enough information."

------------------------------------------------

Resume Context:

{context_text}

------------------------------------------------

Recruiter Question:

{question}

------------------------------------------------

Answer:
"""

        logger.info(
            "Generating response using Ollama..."
        )

        return generate_response(
            prompt=prompt,
            system_prompt=(
                "You are an expert AI Recruiter Assistant. "
                "Answer ONLY using the provided resume context."
            ),
        )

    except Exception:
        logger.exception(
            "RAG chatbot failed."
        )

        return (
            "Sorry, an error occurred while generating the response."
        )