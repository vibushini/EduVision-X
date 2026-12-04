import ollama

from backend.app.services.candidate_service import (
    get_all_candidates
)


def recruiter_analysis():

    candidates = get_all_candidates()

    if not candidates:

        return "No candidates found."

    candidate_text = ""

    for candidate in candidates:

        skills = ""

        if candidate.skills:

            skills = candidate.skills

        candidate_text += f"""

Candidate:
Name: {candidate.name}

Resume Score:
{candidate.resume_score}

ATS Score:
{candidate.ats_score}

Skills:
{skills}

Status:
{candidate.status}

"""

    prompt = f"""
You are an expert AI Recruiter.

Analyze all candidates.

Tasks:

1. Compare candidates

2. Identify strengths

3. Identify weaknesses

4. Recommend best candidate

5. Recommend suitable job roles

6. Give final HR recommendation

Candidate Data:

{candidate_text}

Answer professionally.
"""

    response = ollama.chat(

        model="llama3",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response[
        "message"
    ][
        "content"
    ]