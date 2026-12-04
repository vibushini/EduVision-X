from backend.app.services.pdf_service import extract_text_from_pdf
from backend.app.services.chunking_service import chunk_text

text = extract_text_from_pdf(
    "uploads/resumes/Vibushini_Resume.pdf"
)

chunks = chunk_text(text)

for i, chunk in enumerate(chunks):
    print(f"\n\n===== CHUNK {i} =====")
    print(chunk)