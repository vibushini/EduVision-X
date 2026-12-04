from backend.app.services.pdf_service import extract_text_from_pdf

from backend.app.services.chunking_service import chunk_text

from backend.app.services.embedding_service import generate_embeddings

from backend.app.services.vector_store_service import create_faiss_index


pdf_path = "uploads/resumes/Vibushini_Resume.pdf"

text = extract_text_from_pdf(
    pdf_path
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

print(
    "Total Chunks:",
    len(chunks)
)

print(
    "Vectors Stored:",
    index.ntotal
)