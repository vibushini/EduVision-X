import logging
import json
import os

from backend.app.core.constants import (
    EXCELLENT_SCORE,
    GOOD_SCORE,
    AVERAGE_SCORE,
    PASS_SCORE,
    RECOMMEND_HIGH,
    RECOMMEND_GOOD,
    RECOMMEND_AVERAGE,
    RECOMMEND_LOW,
)

from backend.app.services.ats_service import check_ats
from backend.app.services.candidate_service import add_candidate
from backend.app.services.pdf_service import extract_text_from_pdf
from backend.app.services.rag_service import build_faiss_index
from backend.app.services.resume_analyzer_service import analyze_resume
from backend.app.services.skill_service import extract_skills
from backend.app.services.career_service import recommend_careers
from backend.app.services.skill_gap_service import analyze_skill_gap

logger = logging.getLogger(__name__)


def process_candidate_resume(
    pdf_path: str,
    candidate_name: str,
):
    """
    Complete candidate resume processing pipeline.

    Steps:
    1. Extract resume text
    2. Analyze resume
    3. Calculate ATS score
    4. Extract skills
    5. Save candidate
    6. Generate AI evaluation
    7. Build FAISS index
    """

    try:
        logger.info(
            "Processing resume for candidate: %s",
            candidate_name,
        )

        # --------------------------------------------------
        # Extract Resume
        # --------------------------------------------------

        resume_text = extract_text_from_pdf(pdf_path)

        resume_analysis = analyze_resume(resume_text)

        ats_result = check_ats(resume_text)

        skills = extract_skills(resume_text)

        # --------------------------------------------------
        # Save Candidate
        # --------------------------------------------------

        candidate_data = {
            "name": candidate_name,
            "resume_score": resume_analysis.get("resume_score", 0),
            "ats_score": ats_result.get("ats_score", 0),
            "skills": skills,
            "status": "Pending",
        }

        saved_candidate = add_candidate(candidate_data)

        logger.info(
            "Candidate saved successfully (ID=%s)",
            saved_candidate.id,
        )

        # --------------------------------------------------
        # Career Recommendation
        # --------------------------------------------------

        careers = recommend_careers(skills)

        target_role = "Python Developer"

        if careers:

            for role in careers:

                if role in [
                    "AI Engineer",
                    "Machine Learning Engineer",
                    "Python Developer",
                    "Data Analyst",
                ]:
                    target_role = role
                    break

            else:
                target_role = careers[0]

        gap_analysis = analyze_skill_gap(
            resume_text,
            target_role,
        )

        roadmap = gap_analysis.get(
            "learning_roadmap",
            [],
        )

        # --------------------------------------------------
        # Recommendation
        # --------------------------------------------------

        score = resume_analysis.get(
            "resume_score",
            0,
        )

        if score >= EXCELLENT_SCORE:
            rec_str = RECOMMEND_HIGH
            confidence = 95

        elif score >= GOOD_SCORE:
            rec_str = RECOMMEND_GOOD
            confidence = 88

        elif score >= AVERAGE_SCORE:
            rec_str = RECOMMEND_AVERAGE
            confidence = 80

        elif score >= PASS_SCORE:
            rec_str = RECOMMEND_LOW
            confidence = 72

        else:
            rec_str = RECOMMEND_LOW
            confidence = 60

        # --------------------------------------------------
        # Build Evaluation JSON
        # --------------------------------------------------

        evaluation_data = {
            "candidate_id": saved_candidate.id,
            "name": saved_candidate.name,
            "resume_score": saved_candidate.resume_score,
            "ats_score": saved_candidate.ats_score,
            "skills": skills,
            "strengths": resume_analysis.get("strengths", []),
            "weaknesses": resume_analysis.get("weaknesses", []),
            "education": resume_analysis.get("education", []),
            "projects": resume_analysis.get("projects", []),
            "experience": resume_analysis.get("experience", []),
            "certifications": resume_analysis.get("certifications", []),
            "internships": resume_analysis.get("internships", []),
            "roadmap": roadmap,
            "careers": careers,
            "recommendation": rec_str,
            "confidence": confidence,
        }

        eval_dir = "uploads/evaluations"

        os.makedirs(
            eval_dir,
            exist_ok=True,
        )

        eval_path = os.path.join(
            eval_dir,
            f"{saved_candidate.id}.json",
        )

        with open(
            eval_path,
            "w",
        ) as f:

            json.dump(
                evaluation_data,
                f,
                indent=4,
            )

        logger.info(
            "Candidate AI evaluation saved (ID=%s)",
            saved_candidate.id,
        )

        # --------------------------------------------------
        # Build Vector Index
        # --------------------------------------------------

        build_faiss_index(
            saved_candidate.id,
            resume_text,
        )

        logger.info(
            "FAISS index created for Candidate ID=%s",
            saved_candidate.id,
        )

        # --------------------------------------------------
        # Response
        # --------------------------------------------------

        return {
            "id": saved_candidate.id,
            "name": saved_candidate.name,
            "resume_score": saved_candidate.resume_score,
            "ats_score": saved_candidate.ats_score,
            "skills": skills,
            "status": saved_candidate.status,
            "message": "Candidate uploaded successfully.",
        }

    except Exception:

        logger.exception(
            "Candidate resume processing failed."
        )

        raise