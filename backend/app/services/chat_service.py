from backend.app.services.rag_service import retrieve_chunks
from backend.app.services.gemini_service import generate_answer


class ChatService:

    def chat(
        self,
        candidate_id: int,
        question: str,
    ):

        # Retrieve relevant resume chunks
        chunks = retrieve_chunks(
            candidate_id,
            question,
        )

        if not chunks:
            return {
                "answer": "No resume information found for this candidate."
            }

        context = "\n\n".join(chunks)

        answer = generate_answer(
            question,
            context,
        )

        return {
            "answer": answer
        }