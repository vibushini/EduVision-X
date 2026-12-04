from backend.app.services.ollama_service import (
    generate_answer
)

def generate_career_advice(graph_data):

    skills = graph_data.get(
        "skills",
        []
    )

    prompt = f"""
You are an AI Career Coach.

Candidate Skills:
{skills}

Give:

1. Career Summary
2. Strengths
3. Missing Skills
4. Learning Roadmap
5. Suggested Job Roles

Keep response professional.
"""

    advice = generate_answer(
        prompt,
        ""
    )

    return advice