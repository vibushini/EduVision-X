import requests

from backend.app.services.memory_service import (
    get_memory
)

OLLAMA_URL = "http://localhost:11434/api/generate"


def generate_answer(
    question,
    context
):

    memory = get_memory()

    history = ""

    for msg in memory:

        history += (
            f"{msg['role']}: "
            f"{msg['content']}\n"
        )

    prompt = f"""
You are EduVision AI.

Answer ONLY from the resume context and
conversation history.

If the answer is not available in the context,
reply:

"I could not find this information in the resume."

Conversation History:
{history}

Resume Context:
{context}

Question:
{question}

Answer:
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()

    return result["response"]