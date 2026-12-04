from backend.app.services.pdf_service import extract_text_from_pdf
from backend.app.services.chunking_service import chunk_text

pdf_path = "uploads/resumes/Vibushini_Resume.pdf"

text = extract_text_from_pdf(pdf_path)

chunks = chunk_text(text)

print("Total Chunks:", len(chunks))

for i, chunk in enumerate(chunks):

    print("\n")
    print(f"Chunk {i+1}")
    print(chunk[:200])