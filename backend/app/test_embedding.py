from backend.app.services.pdf_service import extract_text_from_pdf

from backend.app.services.chunking_service import chunk_text

from backend.app.services.embedding_service import generate_embeddings


pdf_path = "uploads/resumes/Vibushini_Resume.pdf"

text = extract_text_from_pdf(
    pdf_path
)

chunks = chunk_text(text)

embeddings = generate_embeddings(
    chunks
)

print(
    "Total Chunks:",
    len(chunks)
)

print(
    "Embedding Shape:",
    embeddings.shape
)

print(
    embeddings[0][:10]
)