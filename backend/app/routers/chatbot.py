from fastapi import APIRouter
import os
import numpy as np

from backend.app.schemas.chatbot_schema import ChatRequest

from backend.app.services.pdf_service import extract_text_from_pdf

from backend.app.services.chunking_service import chunk_text

from backend.app.services.embedding_service import (
    generate_embeddings,
    generate_query_embedding
)

from backend.app.services.vector_store_service import (
    create_faiss_index,
    search_index
)

from backend.app.services.memory_service import (
    add_message
)
from backend.app.services.ollama_service import (
    generate_answer
)
from backend.app.services.knowledge_graph_service import (
    build_knowledge_graph
)

from backend.app.services.graph_context_service import (
    graph_to_context
)

router = APIRouter(
    prefix="/chatbot",
    tags=["Chatbot"]
)


@router.post("/chat")
def chat_with_resume(
    request: ChatRequest
):

    upload_dir = "uploads/resumes"

    files = os.listdir(upload_dir)

    if len(files) == 0:

        return {
            "error": "No resume uploaded"
        }

    pdf_path = os.path.join(
        upload_dir,
        files[-1]
    )

    text = extract_text_from_pdf(
        pdf_path
    )
    graph = build_knowledge_graph(
        text
    )

    graph_context = graph_to_context(
        graph
    )
    chunks = chunk_text(
        text
    )

    embeddings = generate_embeddings(
        chunks
    )

    index = create_faiss_index(
        embeddings
    )

    question = request.message.lower()

    # Keyword Routing
    if "education" in question:

        results = [chunks[0]]

    elif "skill" in question:

        results = [chunks[1]]

    elif "internship" in question:

        results = [chunks[3], chunks[4]]

    elif "project" in question:

        results = [chunks[2], chunks[3]]

    elif "certification" in question:

        results = [chunks[5], chunks[6]]

    else:

        query_embedding = generate_query_embedding(
            request.message
        )

        query_embedding = np.array(
            query_embedding
        ).astype(
            "float32"
        )

        distances, indices = search_index(
            index,
            query_embedding,
            k=3
        )

        results = []

        for idx in indices[0]:

            results.append(
                chunks[idx]
            )

        print("\nQUESTION:", request.message)

        print("\nTOP CHUNKS:")

        for idx in indices[0]:

            print(f"\nCHUNK {idx}")
            print(chunks[idx][:300])
    add_message(
        "User",
        request.message
        )
    resume_context = "\n\n".join(results)

    context = (
        graph_context
        + "\n\n"
        + resume_context
    )

    answer = generate_answer(
        request.message,
        context
    )
    add_message(
        "Assistant",
        answer
    )
    return {
        "question": request.message,
        "answer": answer
    }