import os

from backend.app.services.pdf_service import (
    extract_text_from_pdf
)

from backend.app.services.knowledge_graph_service import (
    build_knowledge_graph
)

upload_dir = "uploads/resumes"

files = os.listdir(upload_dir)

if len(files) == 0:
    print("No resume found")
    exit()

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

print(graph)