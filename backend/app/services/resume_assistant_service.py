import logging

from backend.app.services.rag_service import get_full_resume_context
from backend.app.services.groq_service import generate_answer

logger = logging.getLogger(__name__)

TASKS = {

    "professional_summary": """
Generate a concise professional summary using only
documented resume information.

Rules:
- Preserve the candidate's actual education and experience.
- Include only documented technical skills.
- Do not exaggerate proficiency or achievements.
- Do not invent qualifications, roles or certifications.
- Avoid unnecessary personal information.
- Use 4 to 6 concise bullet points.
""",

    "ats_optimization": """
Suggest practical ATS optimization improvements.

Rules:
- Review the available resume structure and content.
- Identify relevant formatting and keyword improvements.
- Do not invent an ATS score.
- Do not claim compatibility with every ATS.
- Do not recommend adding skills the candidate does not possess.
- Distinguish observed issues from general suggestions.
- Use numbered sections and bullet points instead of tables.
""",

    "improve_resume": """
Provide actionable resume improvement recommendations.

Rules:
- Base observations on the supplied resume.
- Clearly separate documented facts from suggestions.
- Do not invent achievements, metrics or responsibilities.
- Recommend quantification only when verified figures exist.
- Do not claim missing sections unless supported by the context.
- Use concise headings and bullet points.
""",

    "rewrite_projects": """
Rewrite the documented project descriptions professionally.

Rules:
- Preserve the original project names.
- Preserve the documented technologies and contributions.
- Keep each project's information separate.
- Do not transfer technologies between projects.
- Do not invent outcomes, metrics or responsibilities.
- If a technology is unclear, state that it is not specified.
- Do not include internships as projects unless explicitly identified.
- Use 2 to 3 bullet points per project.
""",

    "rewrite_experience": """
Rewrite the documented work and internship experience.

Rules:
- Preserve organization names, job titles and dates.
- Keep each internship or employment record separate.
- Do not transfer project contributions to an employer.
- Do not invent responsibilities, achievements or metrics.
- Do not convert academic projects into work experience.
- If information is unclear, state that it is not specified.
- Use concise professional bullet points.
""",

    "missing_skills": """
Identify potentially relevant technical skills that are
not explicitly documented in the supplied resume context.

Rules:
- First identify the documented technical skills.
- Check the available context before suggesting missing skills.
- Never list a documented skill as missing.
- Missing information does not prove lack of ability.
- Distinguish optional learning recommendations from requirements.
- Do not assume a specific job description is available.
- If context is incomplete, acknowledge the limitation.
- Use bullet points rather than tables.
""",

    "strengths": """
Identify professional strengths supported by resume evidence.

Rules:
- Support each strength with a documented skill,
  project, qualification or experience.
- Do not infer personality or behavioral characteristics.
- Do not exaggerate proficiency.
- Do not invent achievements or performance metrics.
- Clearly distinguish evidence from interpretation.
- Focus only on job-relevant professional strengths.
""",

    "weaknesses": """
Identify documented professional development areas.

Rules:
- Do not invent personal weaknesses.
- Do not infer personality, behavior or work habits.
- Do not invent performance statistics.
- Do not write fictional first-person interview answers.
- Do not assume undocumented skills are absent.
- If no weaknesses are explicitly documented, state:
  The supplied resume does not establish personal weaknesses.
- Offer optional professional development suggestions
  separately from documented facts.
- Do not present suggestions as confirmed deficiencies.
""",

    "career_advice": """
Provide career development suggestions based on the resume.

Rules:
- Begin with documented qualifications and skills.
- Suggest potentially relevant career paths.
- Explain how documented experience relates to each path.
- Distinguish current qualifications from learning suggestions.
- Do not guarantee employment or job suitability.
- Do not invent experience, certifications or achievements.
- Provide practical next steps using bullet points.
""",

}



def resume_assistant(
    candidate_id: int,
    task: str,
) -> str:
    """
    AI Resume Assistant using RAG + Groq.
    """

    try:

        logger.info(
            "Resume Assistant request for Candidate ID=%s",
            candidate_id,
        )

        task_prompt = TASKS.get(task)

        if not task_prompt:
            return "Invalid task."

        context = get_full_resume_context(
            candidate_id=candidate_id,
            max_chars=20000,
        )

        if not context.strip():
            return "No resume information is available for this candidate."

        if "[Resume context truncated" in context:
            task_prompt += (
                "\nThe supplied resume context is incomplete. "
                "Acknowledge this limitation and do not make "
                "definitive claims about missing information."
            )

        answer = generate_answer(
            question=task_prompt,
            context=context,
        )

        return answer

    except Exception:

        logger.exception(
            "Resume Assistant failed."
        )

        return (
            "Sorry, an error occurred while generating the response."
        )