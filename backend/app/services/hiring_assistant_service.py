
import logging
import re

from collections import Counter
from statistics import mean

from backend.app.services.candidate_service import get_all_candidates
from backend.app.services.groq_service import generate_hiring_answer
from backend.app.services.resume_chatbot_service import ask_resume_chatbot

logger = logging.getLogger(__name__)


# Format database responses
def database_response(answer):

    return {
        "answer": answer,
        "mode": "database",
    }


# Safely format Markdown table values
def display_value(value):

    if value is None or value == "":
        return "Not available"

    text = str(value).replace("\n", " ").replace("\r", " ")

    return re.sub(
        r"([\\`*_\[\]<>|])",
        r"\\\1",
        text
    )


# Extract documented skills
def extract_skills(candidate):

    raw_skills = candidate.skills or ""

    skills = {}

    for skill in raw_skills.split(","):

        skill = " ".join(skill.split())

        if skill:
            skills[skill.casefold()] = skill

    return skills


# Calculate average score
def average_score(candidates, field):

    scores = [
        getattr(candidate, field)
        for candidate in candidates
        if getattr(candidate, field) is not None
    ]

    if not scores:
        return "Not available"

    return f"{mean(scores):.2f}"


# Candidate overview
def candidate_overview(candidates):

    if not candidates:
        return "No candidates are available."

    lines = [
        "## Candidate Overview",
        "",
        f"- **Total Candidates:** {len(candidates)}",
        f"- **Average Resume Score:** {average_score(candidates, 'resume_score')}",
        f"- **Average ATS Score:** {average_score(candidates, 'ats_score')}",
        "",
        "| ID | Candidate | Resume Score | ATS Score | Status |",
        "|---|---|---:|---:|---|",
    ]

    for candidate in candidates:

        lines.append(
            f"| {candidate.id} "
            f"| {display_value(candidate.name)} "
            f"| {display_value(candidate.resume_score)} "
            f"| {display_value(candidate.ats_score)} "
            f"| {display_value(candidate.status)} |"
        )

    lines.extend([
        "",
        "### Candidate Status Summary",
        "",
    ])

    statuses = Counter(
        candidate.status or "Unknown"
        for candidate in candidates
    )

    for status, count in sorted(statuses.items()):

        lines.append(
            f"- **{display_value(status)}:** {count}"
        )

    return "\n".join(lines)


# ATS and resume score comparison
def compare_scores(candidates):

    if not candidates:
        return "No candidates are available."

    lines = [
        "## Candidate Score Comparison",
        "",
        "| Candidate | Resume Score | ATS Score |",
        "|---|---:|---:|",
    ]

    for candidate in candidates:

        lines.append(
            f"| {display_value(candidate.name)} "
            f"| {display_value(candidate.resume_score)} "
            f"| {display_value(candidate.ats_score)} |"
        )

    lines.extend([
        "",
        f"**Average Resume Score:** {average_score(candidates, 'resume_score')}",
        "",
        f"**Average ATS Score:** {average_score(candidates, 'ats_score')}",
        "",
        "*Scores are retrieved from stored candidate records.*",
    ])

    return "\n".join(lines)


# Compare documented technical skills
def compare_skills(candidates):

    if not candidates:
        return "No candidates are available."

    lines = [
        "## Technical Skills Comparison",
        "",
        "| Candidate | Documented Skills | Skill Count |",
        "|---|---|---:|",
    ]

    for candidate in candidates:

        skills = extract_skills(candidate)

        skill_text = ", ".join(
            display_value(skills[key])
            for key in sorted(skills)
        )

        lines.append(
            f"| {display_value(candidate.name)} "
            f"| {skill_text or 'Not documented'} "
            f"| {len(skills)} |"
        )

    lines.extend([
        "",
        "*This comparison uses stored skill records. "
        "Undocumented skills do not indicate lack of ability.*",
    ])

    return "\n".join(lines)


# Identify common documented skills
def common_skills(candidates):

    if not candidates:
        return "No candidates are available."

    skill_maps = [
        extract_skills(candidate)
        for candidate in candidates
    ]

    common = set(skill_maps[0])

    for skills in skill_maps[1:]:
        common.intersection_update(skills)

    lines = [
        "## Common Technical Skills",
        "",
        f"**Candidates Compared:** {len(candidates)}",
        "",
        f"**Total Common Skills:** {len(common)}",
        "",
    ]

    if not common:

        lines.append(
            "No shared skills were found in all stored candidate records."
        )

    else:

        for key in sorted(common):

            lines.append(
                f"- {display_value(skill_maps[0][key])}"
            )

    lines.extend([
        "",
        "*Results are calculated directly from documented skills.*",
    ])

    return "\n".join(lines)


# Main Hiring Assistant
def hiring_assistant(
    candidate_id: int,
    question: str,
) -> dict:

    question = question.strip()

    query = " ".join(
        question.lower().rstrip("?.!").split()
    )

    candidates = sorted(
        get_all_candidates(),
        key=lambda candidate: candidate.id
    )

    # Individual candidate mode
    if candidate_id > 0:

        candidate = next(
            (
                c for c in candidates
                if c.id == candidate_id
            ),
            None,
        )

        if candidate is None:

            return {
                "answer": "Candidate not found.",
                "mode": "individual",
            }

        # Retrieve stored scores directly
        if query in (
            "what is this candidate's ats score",
            "what is this candidate's resume score",
            "show candidate scores",
        ):

            return database_response(
                f"**Candidate:** {display_value(candidate.name)}\n\n"
                f"- **Resume Score:** {display_value(candidate.resume_score)}\n"
                f"- **ATS Score:** {display_value(candidate.ats_score)}"
            )

        # Existing resume analysis
        answer = ask_resume_chatbot(
            candidate_id=candidate_id,
            question=question,
        )

        return {
            "answer": answer,
            "mode": "individual",
        }

    # Global candidate count
    if query in (
        "how many candidates are available",
        "how many candidates are currently available in the recruitment system",
        "what is the total number of candidates",
        "total candidates",
    ):

        return database_response(
            f"There are currently **{len(candidates)}** "
            "candidates in the recruitment system."
        )

    # Candidate overview
    if query in (
        "summarize all candidate records, including their scores and statuses",
        "candidate overview",
        "show all candidates",
        "candidate summary",
        "show candidate statuses",
    ):

        return database_response(
            candidate_overview(candidates)
        )

    # Score comparison
    if query in (
        "list all candidates with their resume scores and ats scores",
        "list all candidates with their scores",
        "ats comparison",
        "compare candidate scores",
    ):

        return database_response(
            compare_scores(candidates)
        )

    # Common skills
    if query in (
        "identify the documented technical skills shared by all candidates",
        "common skills",
        "common technical skills",
        "what skills do all candidates share",
    ):

        return database_response(
            common_skills(candidates)
        )

    # Skill comparison
    if query in (
        "compare the documented technical skills of all candidates in a table",
        "skill comparison",
        "compare candidate skills",
        "compare all candidates' skills",
    ):

        return database_response(
            compare_skills(candidates)
        )

    # Average scores
    if query in (
        "what is the average ats score",
        "what is the average resume score",
        "average scores",
        "calculate average candidate scores",
    ):

        return database_response(
            "## Average Candidate Scores\n\n"
            f"- **Average Resume Score:** "
            f"{average_score(candidates, 'resume_score')}\n"
            f"- **Average ATS Score:** "
            f"{average_score(candidates, 'ats_score')}"
        )

    # Unsupported database questions
    candidate_keywords = (
        "candidate",
        "applicant",
        "shortlist",
        "ranking",
        "recruitment system",
        "highest ats",
    )

    if any(word in query for word in candidate_keywords):

        return database_response(
            "For accurate candidate information, "
            "please use one of the following options:\n\n"
            "- Candidate Overview\n"
            "- ATS Comparison\n"
            "- Skill Comparison\n"
            "- Common Skills\n"
            "- Average Scores\n\n"
            "You can also select an individual candidate "
            "for resume-specific analysis."
        )

    # General recruitment and interview questions
    answer = generate_hiring_answer(
        question=question
    )

    return {
        "answer": answer,
        "mode": "general",
    }
