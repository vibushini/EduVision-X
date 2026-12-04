from backend.app.services.resume_metadata_service import extract_metadata
from backend.app.services.skill_service import extract_skills

from backend.app.core.constants import (
    EXCELLENT_SCORE,
    GOOD_SCORE,
    AVERAGE_SCORE,
    PASS_SCORE,
)

def analyze_resume(text: str):
    """
    Intelligent Resume Analyzer
    """

    metadata = extract_metadata(text)
    skills = extract_skills(text)

    score = 0

    strengths = []
    weaknesses = []
    suggestions = []

    # -----------------------------------------
    # Skills (30 Marks)
    # -----------------------------------------

    skill_count = len(skills)

    if skill_count >= 10:
        score += 30
        strengths.append("Excellent technical skill set")

    elif skill_count >= 7:
        score += 25
        strengths.append("Strong technical skills")

    elif skill_count >= 5:
        score += 18
        strengths.append("Good technical skills")

    elif skill_count >= 3:
        score += 10
        weaknesses.append("Limited technical skills")

    else:
        score += 5
        weaknesses.append("Very few technical skills")
        suggestions.append("Learn more in-demand technologies")

    # -----------------------------------------
    # Projects (20 Marks)
    # -----------------------------------------

    project_count = len(metadata["projects"])

    if project_count >= 3:
        score += 20
        strengths.append("Multiple projects completed")

    elif project_count == 2:
        score += 15
        strengths.append("Good project experience")

    elif project_count == 1:
        score += 10
        strengths.append("Project experience available")

    else:
        weaknesses.append("No projects found")
        suggestions.append("Include personal or academic projects")

    # -----------------------------------------
    # Experience (15 Marks)
    # -----------------------------------------

    experience_count = len(metadata["experience"])

    if experience_count > 0:
        score += 15
        strengths.append("Professional experience available")

    else:
        weaknesses.append("No professional experience")
        suggestions.append("Gain internship or freelance experience")

    # -----------------------------------------
    # Internship (10 Marks)
    # -----------------------------------------

    internship_count = len(metadata["internships"])

    if internship_count > 0:
        score += 10
        strengths.append("Internship experience present")

    else:
        weaknesses.append("No internship experience")
        suggestions.append("Complete at least one internship")

    # -----------------------------------------
    # Education (10 Marks)
    # -----------------------------------------

    education_count = len(metadata["education"])

    if education_count > 0:
        score += 10
        strengths.append("Education details available")

    else:
        weaknesses.append("Education details missing")

    # -----------------------------------------
    # Certifications (5 Marks)
    # -----------------------------------------

    cert_count = len(metadata["certifications"])

    if cert_count >= 3:
        score += 5
        strengths.append("Multiple certifications")

    elif cert_count >= 1:
        score += 3
        strengths.append("Certification included")

    else:
        suggestions.append("Add professional certifications")

    # -----------------------------------------
    # GitHub (5 Marks)
    # -----------------------------------------

    if "github" in text.lower():
        score += 3
        strengths.append("GitHub profile included")

    else:
        suggestions.append("Add GitHub profile")

    # -----------------------------------------
    # LinkedIn (5 Marks)
    # -----------------------------------------

    if "linkedin" in text.lower():
        score += 2
        strengths.append("LinkedIn profile included")

    else:
        suggestions.append("Add LinkedIn profile")

    # -----------------------------------------
    # Score Limits
    # -----------------------------------------

    score = min(score, 100)
    # -----------------------------------------
    # Intelligent Weakness Detection
    # -----------------------------------------

    lower_text = text.lower()

    if "docker" not in lower_text:
        weaknesses.append("Docker experience not found")

    if "aws" not in lower_text and "azure" not in lower_text and "gcp" not in lower_text:
        weaknesses.append("Cloud technology experience missing")

    if "testing" not in lower_text and "pytest" not in lower_text and "junit" not in lower_text:
        weaknesses.append("Testing framework experience not mentioned")

    if "leadership" not in lower_text:
        weaknesses.append("Leadership experience could be highlighted")

    if "hackathon" not in lower_text:
        weaknesses.append("Hackathon participation not mentioned")

    if score >= 90 and len(weaknesses) == 0:
        weaknesses.extend([
            "Add more quantified achievements",
        "Include advanced cloud technologies",
        "Expand project impact with measurable results",
    ])

    # -----------------------------------------
    # Overall Suggestions
    # -----------------------------------------

    suggestions.extend([
        "Add quantified achievements",
        "Improve project descriptions",
        "Include cloud technologies",
    ])

    suggestions = list(dict.fromkeys(suggestions))

    return {

        "resume_score": score,

        "strengths": strengths,

        "weaknesses": weaknesses,

        "suggestions": suggestions,

        "education": metadata["education"],

        "projects": metadata["projects"],

        "internships": metadata["internships"],

        "certifications": metadata["certifications"],

        "experience": metadata["experience"],

        "skills": skills
    }