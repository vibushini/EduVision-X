from backend.app.services.ollama_service import (
    generate_answer
)

answer = generate_answer(
    "Who is Vibushini?",
    """
    Vibushini is a pre-final year AI/ML student.
    """
)

print(answer)