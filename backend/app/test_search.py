import numpy as np

from backend.app.services.pdf_service import extract_text_from_pdf

from backend.app.services.chunking_service import chunk_text

from backend.app.services.embedding_service import generate_embeddings

from backend.app.services.vector_store_service import (
    create_faiss_index,
    search_index
)

pdf_path = "uploads/resumes/Vibushini_Resume.pdf"

text = extract_text_from_pdf(
    pdf_path
)

chunks = chunk_text(text)

embeddings = generate_embeddings(
    chunks
)

index = create_faiss_index(
    embeddings
)

query = "What are Vibushini's technical skills?"

query_embedding = generate_embeddings(
    [query]
)

query_embedding = np.array(
    query_embedding
).astype(
    "float32"
)

distances, indices = search_index(
    index,
    query_embedding
)

print("\nBest Matching Chunks:\n")

for idx in indices[0]:

    print("=" * 50)

    print(chunks[idx][:300])