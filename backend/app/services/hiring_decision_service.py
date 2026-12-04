import logging

from backend.app.services.candidate_evaluation_service import (
    evaluate_candidate,
)

logger = logging.getLogger(__name__)

# =====================================================
# Hiring Thresholds
# =====================================================

HIRE_THRESHOLD = 85
SHORTLIST_THRESHOLD = 70

HIRE_CONFIDENCE = "95%"
SHORTLIST_CONFIDENCE = "80%"
REJECT_CONFIDENCE = "60%"


def hiring_decision(
    candidate_id: int,
) -> dict:
    """
    Generate the hiring decision for a candidate
    based on the evaluation score.
    """

    try:

        logger.info(
            "Generating hiring decision for Candidate ID=%s",
            candidate_id,
        )

        result = evaluate_candidate(
            candidate_id
        )

        if "error" in result:

            logger.warning(
                "Candidate evaluation failed."
            )

            return result

        score = result["hire_score"]

        if score >= HIRE_THRESHOLD:

            decision = "Hire"

            confidence = HIRE_CONFIDENCE

            reason = (
                "Candidate satisfies the hiring criteria "
                "with excellent resume quality, ATS score, "
                "and technical skills."
            )

        elif score >= SHORTLIST_THRESHOLD:

            decision = "Shortlist"

            confidence = SHORTLIST_CONFIDENCE

            reason = (
                "Candidate meets most requirements but "
                "needs further technical assessment."
            )

        else:

            decision = "Reject"

            confidence = REJECT_CONFIDENCE

            reason = (
                "Candidate does not currently meet the "
                "minimum hiring requirements."
            )

        logger.info(
            "Hiring decision generated successfully."
        )

        return {

            "candidate_id": candidate_id,

            "candidate_name": result["name"],

            "hire_score": score,

            "decision": decision,

            "confidence": confidence,

            "reason": reason,

            "strengths": result["strengths"],

            "weaknesses": result["weaknesses"],
        }

    except Exception:

        logger.exception(
            "Hiring decision generation failed."
        )

        return {
            "error": "Hiring decision generation failed."
        }